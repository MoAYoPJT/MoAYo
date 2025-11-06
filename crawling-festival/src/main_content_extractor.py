#!/usr/bin/env python3
"""
Extracts main content from URLs in extracted_contents.json.
Handles both static and dynamic web pages using requests + BeautifulSoup and Selenium.
"""

import os
import threading
from concurrent.futures import ThreadPoolExecutor, as_completed
import json
import logging
import time
from typing import Optional, List, Dict
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse
import certifi
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, WebDriverException
from tqdm import tqdm
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.chrome.options import Options
from requests.adapters import HTTPAdapter, Retry

logger = logging.getLogger(__name__)
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

USER_AGENT = (
    'Mozilla/5.0 (Windows NT 10.0; Win64; x64) '
    'AppleWebKit/537.36 (KHTML, like Gecko) '
    'Chrome/91.0.4472.124 Safari/537.36'
)

# Content selector patterns to try
CONTENT_SELECTORS = [
    'article',
    'main',
    '.content',
    '.article-content',
    '.post-content',
    '.news-content',
    '.board-content',
    '.view-content',
    '.detail-content',
    '#content',
    '.txt-content',
    '.content-txt',
    '.detail',
    '.view-txt',
    '.article',
    '.contents'
]

# File extensions for downloadable attachments
ATTACHMENT_EXTENSIONS = [
    '.pdf', '.hwp', '.hwpx', '.zip', '.7z', '.rar',
    '.doc', '.docx', '.ppt', '.pptx', '.xls', '.xlsx',
    '.jpg', '.jpeg', '.png', '.gif', '.bmp', '.txt'
]

DOWNLOAD_DIR = 'data/downloads'

def sanitize_filename(filename):
    """Remove invalid characters from a filename."""
    import re
    return re.sub(r'[\\/*?:"<>|]', "", filename)


class ContentExtractor:
    def __init__(self):
        self.session = requests.Session()
        retries = Retry(total=3, backoff_factor=1, status_forcelist=[429, 500, 502, 503, 504])
        self.session.mount('http://', HTTPAdapter(max_retries=retries))
        self.session.mount('https://', HTTPAdapter(max_retries=retries))

        self.thread_local = threading.local()
        self.office_base_urls = self._load_office_base_urls()

        # Create download directory
        if not os.path.exists(DOWNLOAD_DIR):
            os.makedirs(DOWNLOAD_DIR)

    def _load_office_base_urls(self):
        """Load office names to base URLs mapping from local_sites.csv."""
        office_map = {}
        try:
            with open('data/local_sites.csv', 'r', encoding='utf-8') as f:
                from csv import DictReader
                reader = DictReader(f, delimiter=';')
                for row in reader:
                    # Clean office name (remove '청' suffix for matching)
                    office_name = row.get('지자체명', '').strip() + '청'
                    base_url = row.get('홈페이지', '').strip()
                    if office_name and base_url:
                        office_map[office_name] = base_url
        except Exception as e:
            logger.warning(f"Could not load office base URLs: {e}")

        # Add any missing mappings based on data patterns
        additions = {
            '서대문구청': 'http://www.sdm.go.kr',
            '중구청': 'http://www.junggu.seoul.kr',
            '종로구청': 'http://www.jongno.go.kr',
            '용산구청': 'http://www.yongsan.go.kr',
            '성동구청': 'http://www.sd.go.kr',
            '강남구청': 'http://www.gangnam.go.kr',
            '송파구청': 'http://www.songpa.go.kr',
            '부산진구청': 'http://www.busanjin.go.kr',
            '북구청': 'http://www.bukgu.ulsan.kr',
            '기장군청': 'http://www.gijang.go.kr',
            '동구청': 'http://www.bsdonggu.go.kr',
            '남구청': 'http://www.bsnamgu.go.kr',
            '수영구청': 'http://www.suyeong.go.kr'
        }
        office_map.update(additions)

        return office_map

    def __del__(self):
        self.close_driver()

    def close_driver(self):
        """Close the WebDriver for the current thread."""
        driver = getattr(self.thread_local, 'driver', None)
        if driver:
            try:
                driver.quit()
                self.thread_local.driver = None
                logger.info("Selenium WebDriver for thread closed.")
            except Exception as e:
                logger.error(f"Error closing WebDriver: {e}")

    def get_driver(self):
        """Get or initialize a WebDriver instance for the current thread."""
        driver = getattr(self.thread_local, 'driver', None)
        if driver is None:
            chrome_options = Options()
            chrome_options.add_argument("--headless")
            chrome_options.add_argument("--disable-gpu")
            chrome_options.add_argument("--no-sandbox")
            chrome_options.add_argument("--disable-dev-shm-usage")
            chrome_options.add_argument(f"user-agent={USER_AGENT}")
            chrome_options.add_argument("--log-level=3")
            chrome_options.add_experimental_option('excludeSwitches', ['enable-logging'])

            service = ChromeService(ChromeDriverManager().install())
            driver = webdriver.Chrome(service=service, options=chrome_options)
            self.thread_local.driver = driver
            logger.info("New Selenium WebDriver initialized for thread.")
        return driver

    def normalize_url(self, url: str, office: str) -> Optional[str]:
        """
        Convert relative URLs or JavaScript URLs to full URLs.
        Returns None if URL cannot be normalized.
        """
        if not url or url.strip() == '':
            return None

        url = url.strip()

        if url.startswith('http://') or url.startswith('https://'):
            return url

        # Handle JavaScript URLs
        if url.startswith('javascript:'):
            base_url = self.office_base_urls.get(office)
            if not base_url:
                logger.warning(f"JavaScript URL detected but no base URL for {office}: {url}")
                return None

            # Try to extract parameters from JavaScript calls
            # Common patterns: goView('param'), viewMove('param'), goDetail('param'), etc.
            import re
            js_matches = re.findall(r"goView\(['\"]([^\"']+)['\"]*\)|viewMove\(['\"]([^\"']+)['\"]*\)|goDetail\(['\"]([^\"']+)['\"]*\)", url)

            if js_matches:
                param = js_matches[0][0] or js_matches[0][1] or js_matches[0][2]

                # Try different URL patterns based on office
                possible_patterns = []

                # Common news/board detail patterns
                if 'sdm' in base_url:  # 서대문구청
                    possible_patterns = [
                        f"{base_url.rstrip('/')}/news/news/newsDetail.do?newsId={param}",
                        f"{base_url.rstrip('/')}/portal/bbs/selectBbsNttView.do?key=293&id=&bbsNo=4&nttNo={param}",
                    ]
                elif 'yjung' in base_url.lower() or 'junggu' in base_url.lower():  # 중구청 (서울)
                    possible_patterns = [
                        f"{base_url.rstrip('/')}/content.do?cmsid=14231&mode=view&cid={param}",
                        f"{base_url.rstrip('/')}/portal/bbs/selectBbsNttView.do?bbsNo=41&nttNo={param}",
                    ]
                elif 'jongno' in base_url.lower():  # 종로구청
                    possible_patterns = [
                        f"{base_url.rstrip('/')}/portal/bbs/B0000041/view.do?nttId={param}",
                    ]
                else:
                    # Generic patterns for other offices
                    possible_patterns = [
                        f"{base_url.rstrip('/')}/portal/bbs/B0000041/view.do?nttId={param}",
                        f"{base_url.rstrip('/')}/www/selectBbsNttView.do?key=283&bbsNo=42&nttNo={param}",
                        f"{base_url.rstrip('/')}/news/news/newsDetail.do?newsId={param}",
                    ]

                # For now, return the first pattern and let extraction handle failures
                resolved_url = possible_patterns[0]
                logger.info(f"Resolved JavaScript URL {url} to {resolved_url}")
                return resolved_url

            else:
                logger.warning(f"Could not parse JavaScript URL: {url}")
                return None

        # Try relative URLs with base URL
        base_url = self.office_base_urls.get(office)
        if base_url:
            full_url = urljoin(base_url, url)
            logger.info(f"Resolved relative URL {url} to {full_url}")
            return full_url
        else:
            logger.warning(f"Relative URL {url} but no base URL for office {office}")
            return None

    def _download_attachment(self, file_url: str, office: str) -> Optional[Dict[str, str]]:
        """Downloads a file from a URL."""
        try:
            logger.info(f"Downloading attachment: {file_url}")
            headers = {'User-Agent': USER_AGENT}
            response = self.session.get(file_url, headers=headers, timeout=30, stream=True, verify=certifi.where())
            response.raise_for_status()

            # Try to get filename from URL path first
            parsed_url = urlparse(file_url)
            filename = os.path.basename(parsed_url.path)

            # Skip if the content is HTML
            if 'text/html' in response.headers.get('Content-Type', '') and not any(filename.lower().endswith(ext) for ext in ATTACHMENT_EXTENSIONS):
                logger.warning(f"Skipping download for {file_url} as it appears to be an HTML page.")
                return None

            # If filename from path is generic, try other methods
            if not filename or filename.count('.') == 0:
                # Try to get filename from Content-Disposition header
                if 'Content-Disposition' in response.headers:
                    import re
                    disposition = response.headers['Content-Disposition']
                    fn_matches = re.findall(r'filename\*?=(?:UTF-8\'\')?([^;]+)', disposition, re.IGNORECASE)
                    if fn_matches:
                        from urllib.parse import unquote
                        filename = unquote(fn_matches[0].strip('"'))

                # If still no filename, parse from URL query parameters
                query_params = parse_qs(parsed_url.query)
                for key in ['filename', 'fileName', 'streFileNm', 'file']:
                    if key in query_params:
                        filename = query_params[key][0]
                        break

            if not filename:
                filename = f"download_{int(time.time())}"

            # Sanitize and create a unique local path
            sanitized_filename = sanitize_filename(f"{office}_{filename}")
            local_path = os.path.join(DOWNLOAD_DIR, sanitized_filename)

            with open(local_path, 'wb') as f:
                for chunk in response.iter_content(chunk_size=8192):
                    f.write(chunk)

            logger.info(f"Saved attachment to {local_path}")
            return {
                "filename": filename,
                "original_url": file_url,
                "local_path": local_path
            }

        except requests.exceptions.RequestException as e:
            logger.error(f"Failed to download {file_url}: {e}")
            return None

    def extract_static_content(self, url: str, office: str) -> (Optional[str], List[Dict]):
        """Extract content using requests + BeautifulSoup."""
        try:
            logger.debug(f"Fetching static content from: {url} for office: {office}")
            headers = {'User-Agent': USER_AGENT}
            response = self.session.get(url, headers=headers, timeout=15, verify=certifi.where())
            response.raise_for_status()

            soup = BeautifulSoup(response.content, 'lxml')

            # Try different selectors
            content_element = None
            for selector in CONTENT_SELECTORS:
                element = soup.select_one(selector)
                if element:
                    content_element = element
                    break

            if not content_element:
                # Fallback: find largest text block
                text_elements = soup.find_all('div', class_=lambda x: x and ('content' in x or 'article' in x))
                if text_elements:
                    text_elements.sort(key=lambda x: len(x.get_text()), reverse=True)
                    content_element = text_elements[0]

            text_content = None
            attachments = []

            if content_element:
                # Extract attachments
                for link in content_element.find_all('a', href=True):
                    href = link['href']
                    if any(href.lower().endswith(ext) for ext in ATTACHMENT_EXTENSIONS):
                        file_url = urljoin(url, href)
                        # attachment_info = self._download_attachment(file_url, office)
                        # if attachment_info:
                        #     attachments.append(attachment_info)

                # Extract text content
                text_content = content_element.get_text(separator='\n', strip=True)

            # If no content yet, do a last resort text extraction
            if not text_content:
                for script in soup(["script", "style", "a"]): # remove anchors too
                    script.extract()
                text_content = soup.body.get_text(separator='\n', strip=True) if soup.body else soup.get_text(separator='\n', strip=True)

            return text_content if text_content and len(text_content) > 50 else None, attachments

        except requests.exceptions.RequestException as e:
            logger.error(f"Error fetching {url}: {e}")
            return None, []
        except Exception as e:
            logger.error(f"Unexpected error processing static content from {url}: {e}")
            return None, []

    def extract_selenium_content(self, url: str, office: str) -> (Optional[str], List[Dict]):
        """Extract content using Selenium."""
        driver = self.get_driver()

        try:
            logger.debug(f"Fetching dynamic content from: {url} for office: {office}")
            driver.set_page_load_timeout(30)
            driver.get(url)

            # Wait for page to load
            WebDriverWait(driver, 10).until(
                EC.presence_of_element_located((By.TAG_NAME, 'body'))
            )

            # Give extra time for dynamic content
            time.sleep(2)

            soup = BeautifulSoup(driver.page_source, 'lxml')

            # Try selectors
            content_element = None
            for selector in CONTENT_SELECTORS:
                element = soup.select_one(selector)
                if element:
                    content_element = element
                    break

            if not content_element:
                # Fallback: largest text block
                text_elements = soup.find_all('div', class_=lambda x: x and ('content' in x or 'article' in x))
                if text_elements:
                    text_elements.sort(key=lambda x: len(x.get_text()), reverse=True)
                    content_element = text_elements[0]

            text_content = None
            attachments = []

            if content_element:
                # Extract attachments
                for link in content_element.find_all('a', href=True):
                    href = link['href']
                    if any(href.lower().endswith(ext) for ext in ATTACHMENT_EXTENSIONS):
                        file_url = urljoin(url, href)
                        # attachment_info = self._download_attachment(file_url, office)
                        # if attachment_info:
                        #     attachments.append(attachment_info)

                # Extract text content
                text_content = content_element.get_text(separator='\n', strip=True)

            if not text_content:
                for script in soup(["script", "style", "a"]):
                    script.extract()
                text_content = soup.body.get_text(separator='\n', strip=True) if soup.body else soup.get_text(separator='\n', strip=True)

            return text_content if text_content and len(text_content) > 50 else None, attachments

        except (TimeoutException, WebDriverException) as e:
            logger.error(f"Selenium error for {url}: {e}")
            return None, []
        except Exception as e:
            logger.error(f"Unexpected error processing Selenium content from {url}: {e}")
            return None, []

    def extract_content(self, url: str, office: str) -> (Optional[str], List[Dict]):
        """
        Extract content from URL, trying static first, then Selenium if needed.
        """
        logger.info(f"Extracting content from {office}: {url}")

        content, attachments = self.extract_static_content(url, office)
        if content or attachments:
            logger.info(f"Static extraction successful. Content: {len(content) if content else 0} chars, Attachments: {len(attachments)}")
            return content, attachments

        logger.info("Static extraction yielded no results, trying Selenium...")
        content, attachments = self.extract_selenium_content(url, office)
        if content or attachments:
            logger.info(f"Selenium extraction successful. Content: {len(content) if content else 0} chars, Attachments: {len(attachments)}")
            return content, attachments

        logger.warning(f"Failed to extract anything from {url}")
        return None, []

def process_notice(notice: Dict, extractor: ContentExtractor) -> Dict:
    """Worker function to process a single notice."""
    try:
        url = extractor.normalize_url(notice.get('url'), notice.get('office'))
        if not url:
            logger.warning(f"Skipping '{notice['title']}' - invalid or unresolvable URL")
            return {**notice, 'content': None, 'attachments': [], 'extraction_status': 'invalid_url'}

        office_name = notice.get('office', 'Unknown')
        content, attachments = extractor.extract_content(url, office_name)

        return {
            **notice,
            'attachments': attachments,
            'content': content,
            'extraction_status': 'success' if content or attachments else 'failed'
        }
    except Exception as e:
        logger.error(f"Error processing '{notice['title']}': {e}")
        return {**notice, 'content': None, 'attachments': [], 'extraction_status': 'error'}

def main():
    input_file = 'data/extracted_contents.json'
    output_file = 'data/extracted_contents_with_content_compare.json'
    MAX_WORKERS = 5

    extractor = ContentExtractor()

    try:
        with open(input_file, 'r', encoding='utf-8') as f:
            notices = json.load(f)

        results = [None] * len(notices)
        notice_map = {id(notice): i for i, notice in enumerate(notices)}

        with ThreadPoolExecutor(max_workers=MAX_WORKERS) as executor:
            future_to_notice = {executor.submit(process_notice, notice, extractor): notice for notice in notices}

            for future in tqdm(as_completed(future_to_notice), total=len(notices), desc="Extracting Content"):
                original_notice = future_to_notice[future]
                try:
                    result = future.result()
                    idx = notice_map[id(original_notice)]
                    results[idx] = result
                except Exception as exc:
                    logger.error(f"'{original_notice['title']}' generated an exception: {exc}")
                    idx = notice_map[id(original_notice)]
                    results[idx] = {**original_notice, 'content': None, 'attachments': [], 'extraction_status': 'exception'}

        # Save results
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump([r for r in results if r is not None], f, ensure_ascii=False, indent=4)

        success_count = sum(1 for r in results if r and r['extraction_status'] == 'success')
        logger.info(f"Extraction complete. {success_count}/{len(results)} successful extractions saved to {output_file}")

    except FileNotFoundError:
        logger.error(f"Input file {input_file} not found")
    except Exception as e:
        logger.error(f"An error occurred: {e}")
        raise
    finally:
        extractor.close_driver() # Ensure main thread's driver is closed if it was created

if __name__ == "__main__":
    main()
