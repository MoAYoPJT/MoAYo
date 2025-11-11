#!/usr/bin/env python3
"""
Extracts main content from URLs in extracted_contents.json.
Handles both static and dynamic web pages using requests + BeautifulSoup and Selenium.
Cleans boilerplate text from the extracted content.
"""

import os
import sys
import threading
from concurrent.futures import ThreadPoolExecutor, as_completed
import json
import logging
import time
from typing import Optional, List, Dict
import re
from datetime import datetime
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse, parse_qs, unquote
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
from dotenv import load_dotenv
import boto3
from botocore.config import Config
from config import MAX_WORKERS

# .env 파일 로드
load_dotenv()

# S3 설정
# S3 업로드 활성화 여부 (하드코딩: False로 설정)
S3_ENABLED = False  # S3 업로드를 사용하려면 True로 변경

# 환경변수에서 읽기
S3_BUCKET_NAME = os.getenv("S3_BUCKET_NAME", "")
S3_REGION = os.getenv("AWS_REGION", "ap-northeast-2")
AWS_ACCESS_KEY_ID = os.getenv("AWS_ACCESS_KEY_ID", "")
AWS_SECRET_ACCESS_KEY = os.getenv("AWS_SECRET_ACCESS_KEY", "")

# S3 클라이언트는 필요할 때만 초기화
_s3_client = None

def get_s3_client():
    """S3 클라이언트를 초기화하고 반환합니다."""
    global _s3_client
    if _s3_client is None:
        if not S3_ENABLED:
            return None
        if not S3_BUCKET_NAME or not AWS_ACCESS_KEY_ID or not AWS_SECRET_ACCESS_KEY:
            logger.warning("S3 설정이 완료되지 않았습니다.")
            return None
        # S3 클라이언트에 타임아웃 설정 추가
        config = Config(
            connect_timeout=10,
            read_timeout=60,
            retries={'max_attempts': 2}
        )
        _s3_client = boto3.client(
            's3',
            region_name=S3_REGION,
            aws_access_key_id=AWS_ACCESS_KEY_ID,
            aws_secret_access_key=AWS_SECRET_ACCESS_KEY,
            config=config
        )
    return _s3_client

def get_s3_folder_by_file_type(filename: str) -> str:
    """
    파일 확장자에 따라 적절한 S3 폴더를 반환합니다.
    
    Args:
        filename: 파일명
    
    Returns:
        폴더 경로 (예: 'images', 'attachments')
    """
    ext = os.path.splitext(filename)[1].lower()
    
    # 이미지 파일
    image_extensions = {'.jpg', '.jpeg', '.png', '.gif', '.webp', '.svg', '.bmp', '.ico'}
    if ext in image_extensions:
        return 'images'
    
    # 문서 파일 (PDF, HWP, DOC 등)
    document_extensions = {'.pdf', '.hwp', '.hwpx', '.doc', '.docx', '.xls', '.xlsx', '.ppt', '.pptx', '.txt', '.csv'}
    if ext in document_extensions:
        return 'attachments'
    
    # 기타 파일 (ZIP, 기타)
    return 'attachments'  # 기본값은 attachments로 통일


def upload_to_s3(local_file_path: str, filename: str, office: str) -> Optional[str]:
    """
    로컬 파일을 S3에 업로드하고 S3 키를 반환합니다.
    
    Returns:
        S3 키 (성공 시) 또는 None (실패 시)
    """
    try:
        if not S3_ENABLED or not S3_BUCKET_NAME:
            return None
        
        client = get_s3_client()
        if client is None:
            return None
        
        # 파일 타입에 따라 적절한 폴더 선택
        folder_type = get_s3_folder_by_file_type(filename)
        
        # S3 키 생성: 임시로 크롤링 폴더에 저장 (나중에 announcement_id를 알게 되면 이동)
        # 백엔드 구조: images/announcements/{announcement_id}/attachments/{filename}
        # 또는 attachments/announcements/{announcement_id}/attachments/{filename}
        # 크롤링 중: {folder_type}/crawling/{office}/{filename} (임시)
        sanitized_office = sanitize_filename(office)
        sanitized_filename = sanitize_filename(filename)
        s3_key = f"{folder_type}/crawling/{sanitized_office}/{sanitized_filename}"
        
        # 파일명 충돌 방지 (같은 이름이 있으면 카운터 추가)
        base, ext = os.path.splitext(s3_key)
        counter = 1
        while True:
            try:
                # S3에 파일이 이미 존재하는지 확인 (타임아웃 포함)
                client.head_object(Bucket=S3_BUCKET_NAME, Key=s3_key)
                # 파일이 존재하면 카운터를 증가시켜 새로운 키 생성
                s3_key = f"{base}_{counter}{ext}"
                counter += 1
            except client.exceptions.NoSuchKey:
                # 파일이 없으면 이 키를 사용
                break
            except Exception as e:
                # 다른 에러는 무시하고 계속 진행 (타임아웃 등)
                logger.warning(f"S3 head_object 에러 (무시하고 계속): {e}")
                break
        
        # S3에 업로드 (타임아웃 포함)
        try:
            client.upload_file(local_file_path, S3_BUCKET_NAME, s3_key)
            logger.info(f"Uploaded to S3: {s3_key}")
            return s3_key
        except Exception as upload_error:
            # 업로드 실패해도 계속 진행
            logger.error(f"S3 upload_file 실패 (계속 진행): {upload_error}")
            return None
    except Exception as e:
        logger.error(f"S3 업로드 실패 ({local_file_path}): {e}")
        return None

logger = logging.getLogger(__name__)

# Windows에서 한글 로그 출력을 위한 인코딩 설정
import sys
if sys.platform == 'win32':
    # Windows 콘솔 인코딩을 UTF-8로 설정 시도
    try:
        if sys.stdout.encoding != 'utf-8':
            import codecs
            sys.stdout = codecs.getwriter('utf-8')(sys.stdout.buffer, 'strict')
            sys.stderr = codecs.getwriter('utf-8')(sys.stderr.buffer, 'strict')
    except Exception:
        pass  # 실패해도 계속 진행

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.StreamHandler(sys.stdout)
    ]
)

USER_AGENT = (
    'Mozilla/5.0 (Windows NT 10.0; Win64; x64) '
    'AppleWebKit/537.36 (KHTML, like Gecko) '
    'Chrome/91.0.4472.124 Safari/537.36'
)

# Content selector patterns to try
CONTENT_SELECTORS = [
    '#post_content',  # 서울시청 WordPress 본문
    '#view_ct',  # 서울시청 본문 컨테이너
    '.ntt_cn_container',  # 성동구청 본문 컨테이너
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
    return re.sub(r'[\\/*?:"<>|]', "", filename)

def should_skip_image(img_element):
    """
    불필요한 이미지를 필터링하는 함수.
    "내 손안에 서울" 관련 콘텐츠 링크 이미지 등을 제외합니다.
    
    Args:
        img_element: BeautifulSoup img 요소
    
    Returns:
        bool: True면 이미지를 제외해야 함, False면 포함해야 함
    """
    # alt 텍스트 확인
    alt = img_element.get('alt', '').strip()
    if alt:
        skip_keywords = [
            '내 손안에 서울', '관련 콘텐츠', '보러가기', '관련 컨텐츠',
            'related content', 'view more', 'see more'
        ]
        if any(keyword in alt for keyword in skip_keywords):
            return True
    
    # src 확인 (아이콘 이미지 제외)
    src = img_element.get('src', '').lower()
    if src:
        skip_patterns = [
            'icon-link', 'ico/icon-link', 'link-pc', 'link-mo',
            'arrow', 'button', 'btn', 'icon-'
        ]
        if any(pattern in src for pattern in skip_patterns):
            return True
    
    # 부모 요소의 클래스 확인
    parent = img_element.parent
    if parent:
        parent_class = parent.get('class', [])
        parent_class_str = ' '.join(parent_class).lower() if parent_class else ''
        if 'hwp-link' in parent_class_str or 'link-show' in parent_class_str:
            return True
        
        # 부모의 부모도 확인
        grandparent = parent.parent
        if grandparent:
            grandparent_class = grandparent.get('class', [])
            grandparent_class_str = ' '.join(grandparent_class).lower() if grandparent_class else ''
            if 'hwp-link' in grandparent_class_str or 'link-show' in grandparent_class_str:
                return True
    
    return False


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

    def _decode_filename_safe(self, encoded_name: str) -> str:
        """안전한 파일명 디코딩 헬퍼 함수 (다운로드 외부에서도 사용 가능)"""
        if not encoded_name:
            return encoded_name
        
        # 바이트 문자열인 경우 먼저 디코딩
        if isinstance(encoded_name, bytes):
            for enc in ['utf-8', 'euc-kr', 'cp949']:
                try:
                    encoded_name = encoded_name.decode(enc)
                    break
                except UnicodeDecodeError:
                    continue
            else:
                encoded_name = encoded_name.decode('utf-8', errors='replace')
        
        # 문자열이 아닌 경우 변환
        if not isinstance(encoded_name, str):
            encoded_name = str(encoded_name)
        
        # 바이트 표현(\xXX)이 문자열에 포함된 경우 복구 시도
        if '\\x' in encoded_name and len(encoded_name.encode('utf-8', errors='ignore')) > len(encoded_name):
            # 바이트 표현을 실제 바이트로 변환 시도
            try:
                # repr() 형태로 된 바이트 문자열인 경우
                if encoded_name.startswith('b"') or encoded_name.startswith("b'"):
                    import ast
                    encoded_name = ast.literal_eval(encoded_name).decode('utf-8')
                else:
                    # \xXX 패턴이 있는 경우, 바이트로 변환 후 디코딩 시도
                    import re
                    # \xXX 패턴을 찾아서 바이트로 변환
                    byte_pattern = re.compile(r'\\x([0-9a-fA-F]{2})')
                    matches = byte_pattern.findall(encoded_name)
                    if matches:
                        # 바이트 시퀀스로 재구성
                        byte_seq = bytes(int(m, 16) for m in matches)
                        # UTF-8로 디코딩 시도
                        for enc in ['utf-8', 'euc-kr', 'cp949']:
                            try:
                                decoded = byte_seq.decode(enc)
                                if any('\uac00' <= char <= '\ud7a3' for char in decoded):
                                    return decoded
                            except UnicodeDecodeError:
                                continue
            except Exception:
                pass
        
        # 1단계: 먼저 URL 디코딩 시도 (여러 인코딩으로)
        encodings = ['utf-8', 'euc-kr', 'cp949']
        decoded_candidates = []
        
        for enc in encodings:
            try:
                decoded = unquote(encoded_name, encoding=enc)
                decoded_candidates.append((decoded, enc))
                # 이미 올바른 한글이 포함되어 있으면 바로 반환
                if any('\uac00' <= char <= '\ud7a3' for char in decoded):
                    # mojibake 패턴이 없으면 정상
                    if not any(ord(c) > 127 and 0x80 <= ord(c) <= 0xFF and ord(c) < 0xAC00 for c in decoded):
                        return decoded
            except (UnicodeDecodeError, UnicodeEncodeError):
                continue
        
        # 2단계: 이미 잘못 디코딩된 경우 복구 시도 (이중 인코딩 문제)
        if decoded_candidates:
            for decoded, orig_enc in decoded_candidates:
                try:
                    # Latin-1로 잘못 디코딩된 것으로 가정하고 다시 인코딩 후 UTF-8로 디코딩
                    if orig_enc == 'utf-8':
                        recovered = decoded.encode('latin-1').decode('utf-8')
                        if any('\uac00' <= char <= '\ud7a3' for char in recovered):
                            return recovered
                except (UnicodeEncodeError, UnicodeDecodeError):
                    continue
                
                # CP949/EUC-KR로 잘못 디코딩된 경우 복구
                try:
                    recovered = decoded.encode('cp949').decode('utf-8')
                    if any('\uac00' <= char <= '\ud7a3' for char in recovered):
                        return recovered
                except (UnicodeEncodeError, UnicodeDecodeError):
                    pass
        
        # 3단계: 원본 문자열이 이미 올바른 경우
        if not any(c in encoded_name for c in ['%', '+']):
            for enc in ['utf-8', 'euc-kr', 'cp949']:
                try:
                    test_bytes = encoded_name.encode('latin-1', errors='ignore')
                    test_decoded = test_bytes.decode(enc, errors='ignore')
                    if any('\uac00' <= char <= '\ud7a3' for char in test_decoded):
                        garbled_count = sum(1 for c in test_decoded if 0x80 <= ord(c) <= 0xFF and ord(c) < 0xAC00)
                        korean_count = sum(1 for c in test_decoded if '\uac00' <= c <= '\ud7a3')
                        if korean_count > garbled_count:
                            return test_decoded
                except (UnicodeEncodeError, UnicodeDecodeError):
                    continue
        
        # 4단계: 최선의 후보 반환
        if decoded_candidates:
            best = max(decoded_candidates, 
                      key=lambda x: sum(1 for c in x[0] if '\uac00' <= c <= '\ud7a3'))
            return best[0]
        
        return encoded_name

    def _extract_css_for_element(self, original_html: str, element, base_url: str = None) -> str:
        """
        요소에 사용된 클래스의 CSS 스타일을 추출합니다.
        
        Args:
            original_html: 원본 HTML 문자열
            element: BeautifulSoup 요소 객체
            base_url: 기본 URL (외부 CSS 파일 다운로드용)
        
        Returns:
            추출한 CSS 스타일 (문자열)
        """
        if not element:
            return ""
        
        css_rules = []
        element_classes = []
        
        # 요소의 클래스 수집
        if hasattr(element, 'get'):
            class_attr = element.get('class')
            if class_attr:
                if isinstance(class_attr, list):
                    element_classes = class_attr
                else:
                    element_classes = [class_attr]
        
        if not element_classes:
            return ""
        
        try:
            # 1. <style> 태그에서 CSS 추출
            soup = BeautifulSoup(original_html, 'lxml')
            style_tags = soup.find_all('style')
            
            for style_tag in style_tags:
                css_text = style_tag.string
                if not css_text:
                    continue
                
                # 각 클래스에 대한 CSS 규칙 찾기
                for class_name in element_classes:
                    # 클래스 선택자 패턴: .classname 또는 .classname:something
                    patterns = [
                        rf'\.{re.escape(class_name)}\s*{{[^}}]+}}',  # .classname { ... }
                        rf'\.{re.escape(class_name)}\s*[,\s]{{[^}}]+}}',  # .classname, ... { ... }
                        rf'[^{{]*\.{re.escape(class_name)}[^{{]*{{[^}}]+}}',  # 복합 선택자
                    ]
                    
                    for pattern in patterns:
                        matches = re.findall(pattern, css_text, re.DOTALL | re.IGNORECASE)
                        for match in matches:
                            if match.strip() and match not in css_rules:
                                css_rules.append(match.strip())
            
            # 2. 외부 CSS 파일에서 추출 (선택적, base_url이 있을 때만)
            if base_url and element_classes:
                link_tags = soup.find_all('link', rel='stylesheet')
                for link_tag in link_tags:
                    href = link_tag.get('href')
                    if not href:
                        continue
                    
                    # 상대 URL을 절대 URL로 변환
                    css_url = urljoin(base_url, href)
                    
                    try:
                        css_response = self.session.get(css_url, timeout=5, verify=certifi.where())
                        if css_response.status_code == 200:
                            css_content = css_response.text
                            # 각 클래스에 대한 CSS 규칙 찾기
                            for class_name in element_classes:
                                patterns = [
                                    rf'\.{re.escape(class_name)}\s*{{[^}}]+}}',
                                    rf'\.{re.escape(class_name)}\s*[,\s]{{[^}}]+}}',
                                    rf'[^{{]*\.{re.escape(class_name)}[^{{]*{{[^}}]+}}',
                                ]
                                for pattern in patterns:
                                    matches = re.findall(pattern, css_content, re.DOTALL | re.IGNORECASE)
                                    for match in matches:
                                        if match.strip() and match not in css_rules:
                                            css_rules.append(match.strip())
                    except Exception as e:
                        logger.debug(f"외부 CSS 파일 다운로드 실패 ({css_url}): {e}")
                        continue
            
            return '\n'.join(css_rules) if css_rules else ""
        except Exception as e:
            logger.warning(f"CSS 추출 실패: {e}")
            return ""
    
    def _extract_html_from_original(self, original_html: str, element, include_styles: bool = False, base_url: str = None) -> Optional[str]:
        """
        원본 HTML 문자열에서 특정 요소의 HTML을 추출합니다.
        BeautifulSoup으로 파싱된 요소를 원본 HTML 문자열에서 찾아서 그대로 반환합니다.
        
        Args:
            original_html: 원본 HTML 문자열
            element: BeautifulSoup 요소 객체
            include_styles: True이면 해당 요소의 CSS 스타일도 함께 추출
            base_url: 기본 URL (외부 CSS 파일 다운로드용)
        
        Returns:
            원본 HTML 문자열에서 추출한 HTML (태그 포함)
            include_styles가 True이면 <style> 태그가 포함된 HTML 반환
        """
        if not element:
            return None
        
        try:
            # 요소의 시작 태그 찾기
            element_str = str(element)
            # 원본 HTML에서 해당 문자열 찾기
            idx = original_html.find(element_str)
            if idx != -1:
                extracted_html = element_str
            else:
                # 정확히 일치하지 않으면, 요소의 클래스나 ID로 찾기
                if hasattr(element, 'get'):
                    element_id = element.get('id')
                    element_class = element.get('class')
                
                if element_id:
                    # ID로 찾기
                    pattern = f'<[^>]+id=["\']{re.escape(element_id)}["\'][^>]*>.*?</[^>]+>'
                    match = re.search(pattern, original_html, re.DOTALL | re.IGNORECASE)
                    if match:
                        extracted_html = match.group(0)
                    else:
                        extracted_html = str(element)
                elif element_class:
                    # 클래스로 찾기 (첫 번째 클래스만)
                    class_name = element_class[0] if isinstance(element_class, list) else element_class
                    pattern = f'<[^>]+class=["\'][^"\']*{re.escape(class_name)}[^"\']*["\'][^>]*>.*?</[^>]+>'
                    match = re.search(pattern, original_html, re.DOTALL | re.IGNORECASE)
                    if match:
                        # 닫는 태그까지 찾기
                        start_tag = match.group(0)
                        tag_name = element.name
                        # 해당 태그의 닫는 태그까지 찾기
                        start_pos = match.start()
                        depth = 0
                        for i in range(start_pos, len(original_html)):
                            if original_html[i] == '<':
                                if i + 1 < len(original_html) and original_html[i+1] == '/':
                                    # 닫는 태그
                                    tag_end = original_html.find('>', i)
                                    if tag_end != -1:
                                        tag = original_html[i:tag_end+1]
                                        if tag_name in tag:
                                            depth -= 1
                                            if depth == 0:
                                                    extracted_html = original_html[start_pos:tag_end+1]
                                                    break
                                else:
                                    # 여는 태그
                                    tag_end = original_html.find('>', i)
                                    if tag_end != -1:
                                        tag = original_html[i:tag_end+1]
                                        if tag_name in tag and '/' not in tag:
                                            depth += 1
                            else:
                                extracted_html = str(element)
                        else:
                            extracted_html = str(element)
                    else:
                        extracted_html = str(element)
                else:
                    extracted_html = str(element)
            
            # CSS 스타일 포함 요청 시
            if include_styles:
                css_styles = self._extract_css_for_element(original_html, element, base_url)
                if css_styles:
                    # <style> 태그로 감싸서 반환
                    return f'<style>\n{css_styles}\n</style>\n{extracted_html}'
            
            return extracted_html
        except Exception as e:
            logger.warning(f"원본 HTML 추출 실패, BeautifulSoup 변환 사용: {e}")
            return str(element)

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

    # --- START: MODIFIED FUNCTION ---
    def _download_attachment(self, file_url: str, office: str) -> Optional[Dict[str, str]]:
        """Downloads a file from a URL, intelligently finding the filename."""
        try:
            if file_url.startswith('javascript:'):
                logger.warning(f"Skipping JavaScript link in download: {file_url}")
                return None
                
            logger.info(f"Downloading attachment: {file_url}")
            headers = {'User-Agent': USER_AGENT}
            
            # Use stream=True to get headers first without downloading the whole file
            # 타임아웃을 더 짧게 설정하여 멈춤 방지
            response = self.session.get(file_url, headers=headers, timeout=(10, 30), stream=True, verify=certifi.where())
            response.raise_for_status()

            # --- START NEW FILENAME LOGIC ---
            filename = None
            
            # decode_filename은 _decode_filename_safe 메서드 사용
            decode_filename = self._decode_filename_safe
            
            # 1. Try Content-Disposition (Most reliable)
            if 'Content-Disposition' in response.headers:
                disposition = response.headers['Content-Disposition']
                # Handles 'filename="...".' and 'filename*=UTF-8''...'
                fn_matches = re.findall(r'filename\*?=(?:UTF-8\'\')?([^;]+)', disposition, re.IGNORECASE)
                if fn_matches:
                    raw_filename = fn_matches[0].strip('"\'')
                    filename = decode_filename(raw_filename)
                    logger.debug(f"Filename from Content-Disposition: {filename}")

            # 2. Try URL Query Parameters (Second most reliable)
            parsed_url = urlparse(file_url)
            if not filename:
                # parse_qs는 encoding 파라미터를 지원하지 않으므로 직접 처리
                query_params = parse_qs(parsed_url.query)
                # Check for 'streFileNm' (as in user example) first
                for key in ['streFileNm', 'filename', 'fileName', 'file']:
                    if key in query_params:
                        raw_filename = query_params[key][0]
                        filename = decode_filename(raw_filename)
                        logger.debug(f"Filename from query param '{key}': {filename}")
                        break
            
            # 3. Try URL Path (Least reliable)
            if not filename:
                filename_from_path = os.path.basename(parsed_url.path)
                # Check if it's a *real* filename, not a script (e.g., Download.do)
                if any(filename_from_path.lower().endswith(ext) for ext in ATTACHMENT_EXTENSIONS):
                    filename = filename_from_path
                    logger.debug(f"Filename from URL path: {filename}")
                else:
                    logger.debug(f"Skipping path filename '{filename_from_path}' as it looks like a script.")

            # 4. Fallback (if still no good name)
            if not filename:
                # Use the script name (like "Download.do") but add a unique timestamp
                filename_from_path = os.path.basename(parsed_url.path)
                filename = f"{filename_from_path or 'download'}_{int(time.time())}"
                logger.warning(f"Could not find real filename, using fallback: {filename}")
            # --- END NEW FILENAME LOGIC ---

            # Check for HTML content, *unless* the filename explicitly has a valid extension
            is_html = 'text/html' in response.headers.get('Content-Type', '')
            has_valid_extension = any(filename.lower().endswith(ext) for ext in ATTACHMENT_EXTENSIONS)

            if is_html and not has_valid_extension:
                logger.warning(f"Skipping download for {file_url} as it appears to be an HTML page.")
                response.close() # Close the stream
                return None

            # Sanitize and create a unique local path
            original_filename = filename 
            
            # 파일명이 문자열인지 확인하고 바이트 문자열인 경우 디코딩
            if isinstance(original_filename, bytes):
                try:
                    # 여러 인코딩 시도
                    for enc in ['utf-8', 'euc-kr', 'cp949']:
                        try:
                            original_filename = original_filename.decode(enc)
                            break
                        except UnicodeDecodeError:
                            continue
                    else:
                        # 모든 시도 실패 시 UTF-8로 강제 디코딩 (에러 무시)
                        original_filename = original_filename.decode('utf-8', errors='replace')
                except Exception as e:
                    logger.warning(f"Failed to decode bytes filename: {e}")
                    original_filename = original_filename.decode('utf-8', errors='replace')
            
            # Windows에서 파일명 인코딩 보장 (UTF-8 사용)
            # 파일명이 올바른 문자열인지 확인하고 정규화
            try:
                # 문자열이 아닌 경우 변환 시도
                if not isinstance(original_filename, str):
                    original_filename = str(original_filename)
                
                # UTF-8로 인코딩/디코딩하여 정규화 (이미 문자열이어야 함)
                # 바이트 표현이 문자열에 포함된 경우 제거
                if '\\x' in repr(original_filename) and len(repr(original_filename)) > len(original_filename) + 2:
                    # 바이트 문자열이 문자열로 잘못 변환된 경우 복구 시도
                    try:
                        # repr()로 바이트 표현을 찾아서 실제 바이트로 변환 후 디코딩
                        import ast
                        if original_filename.startswith('b"') or original_filename.startswith("b'"):
                            # 바이트 리터럴인 경우
                            original_filename = ast.literal_eval(original_filename).decode('utf-8')
                        elif '\\x' in original_filename:
                            # 바이트 표현이 문자열에 포함된 경우, 직접 복구 시도
                            # _decode_filename_safe를 사용하여 복구
                            original_filename = self._decode_filename_safe(original_filename)
                    except Exception:
                        pass
                
                # 정규화: UTF-8로 인코딩/디코딩하여 정리
                normalized_filename = original_filename.encode('utf-8', errors='ignore').decode('utf-8', errors='ignore')
                # 파일명에 사용할 수 없는 문자 제거
                sanitized_filename_base = sanitize_filename(f"{office}_{normalized_filename}")
            except Exception as e:
                logger.warning(f"Filename normalization failed: {e}, using original")
                sanitized_filename_base = sanitize_filename(f"{office}_{str(original_filename)}")
            
            local_path = os.path.join(DOWNLOAD_DIR, sanitized_filename_base)

            # Handle potential filename collisions (e.g., two "Download.do")
            # 덮어쓰기 옵션: overwrite=True면 기존 파일 덮어쓰기, False면 새 파일명 생성
            # 기본값: True (덮어쓰기)
            overwrite = os.environ.get('ATTACHMENT_OVERWRITE', 'true').lower() == 'true'
            
            if not overwrite:
                counter = 1
                base, ext = os.path.splitext(local_path)
                while os.path.exists(local_path):
                    local_path = f"{base}_{counter}{ext}"
                    counter += 1
            # overwrite=True면 기존 파일이 있어도 그대로 덮어쓰기
                
            with open(local_path, 'wb') as f:
                for chunk in response.iter_content(chunk_size=8192):
                    f.write(chunk)

            logger.info(f"Saved attachment to {local_path}")
            
            # S3에 업로드 시도 (실패해도 계속 진행)
            s3_key = upload_to_s3(local_path, original_filename, office)
            
            return {
                "filename": original_filename, # Use the good filename we found
                "file_url": file_url,
                "local_path": local_path,
                "s3_key": s3_key  # S3 키 추가 (없으면 None)
            }

        except requests.exceptions.RequestException as e:
            logger.error(f"Failed to download {file_url}: {e}")
            return None
        except Exception as e:
            # Ensure stream is closed if an error happens *after* the request
            if 'response' in locals() and response:
                response.close()
            logger.error(f"Unexpected error in _download_attachment for {file_url}: {e}")
            return None
    # --- END: MODIFIED FUNCTION ---

    def extract_static_content(self, url: str, office: str, include_styles: bool = True) -> (Optional[str], Optional[str], List[Dict], Optional[str]):
        """Extract content using requests + BeautifulSoup."""
        try:
            logger.debug(f"Fetching static content from: {url} for office: {office}")
            headers = {'User-Agent': USER_AGENT}
            response = self.session.get(url, headers=headers, timeout=15, verify=certifi.where())
            response.raise_for_status()

            # 원본 HTML 문자열 저장 (태그 보존을 위해)
            original_html = response.text  # 또는 response.content.decode('utf-8', errors='ignore')
            soup = BeautifulSoup(response.content, 'lxml')
            
            # 날짜/시간 추출 (지자체별)
            extracted_date = None
            
            # 서울시청: WordPress meta 태그에서 날짜/시간 추출
            if '서울특별시청' in office or '서울시청' in office or 'news.seoul.go.kr' in url:
                # og:published_time 또는 article:published_time 메타 태그 확인
                published_time = soup.find('meta', property='og:published_time')
                if not published_time:
                    published_time = soup.find('meta', property='article:published_time')
                if not published_time:
                    published_time = soup.find('meta', attrs={'name': 'published_time'})
                
                if published_time:
                    date_str = published_time.get('content', '').strip()
                    if date_str:
                        try:
                            # ISO 8601 형식 파싱 시도 (예: 2025-11-06T10:22:33+09:00)
                            dt = datetime.fromisoformat(date_str.replace('Z', '+00:00'))
                            extracted_date = dt.strftime('%Y-%m-%d %H:%M:%S')
                            logger.info(f"서울시청 날짜/시간 추출 성공: {extracted_date}")
                        except (ValueError, AttributeError):
                            # 파싱 실패 시 원본 문자열 사용
                            extracted_date = date_str
                            logger.info(f"서울시청 날짜 추출 (파싱 실패, 원본 사용): {extracted_date}")
            
            # 강남구청: 날짜 추출 (post-info > text-right span에서)
            elif '강남구청' in office or 'gangnam.go.kr' in url:
                post_info = soup.select_one('.post-info')
                if post_info:
                    text_right = post_info.select_one('.text-right')
                    if text_right:
                        # 첫 번째 span에서 날짜 추출 (YYYY-MM-DD 형식)
                        first_span = text_right.find('span')
                        if first_span:
                            date_text = first_span.get_text(strip=True)
                            # YYYY-MM-DD 형식인지 확인
                            if re.match(r'^\d{4}-\d{2}-\d{2}$', date_text):
                                extracted_date = date_text
                                logger.info(f"강남구청 날짜 추출 성공: {extracted_date}")
            
            # 성동구청: 상세 페이지에서 날짜/시간 추출 시도
            elif '성동구청' in office or 'sd.go.kr' in url:
                # 성동구청 상세 페이지에서 날짜 정보 찾기
                # 여러 패턴 시도
                date_patterns = [
                    soup.find('meta', property='og:published_time'),
                    soup.find('meta', property='article:published_time'),
                    soup.find('meta', attrs={'name': 'published_time'}),
                ]
                
                for meta_tag in date_patterns:
                    if meta_tag:
                        date_str = meta_tag.get('content', '').strip()
                        if date_str:
                            try:
                                dt = datetime.fromisoformat(date_str.replace('Z', '+00:00'))
                                extracted_date = dt.strftime('%Y-%m-%d %H:%M:%S')
                                logger.info(f"성동구청 날짜/시간 추출 성공: {extracted_date}")
                                break
                            except (ValueError, AttributeError):
                                continue

            # WordPress 본문 주석 기반 추출 시도 (최우선)
            content_element = None
            
            # 원본 HTML 문자열에서 주석 찾기
            start_idx = original_html.find('<!-- wp본문시작 -->')
            end_idx = original_html.find('<!-- wp본문끝 -->')
            
            if start_idx != -1 and end_idx != -1 and end_idx > start_idx:
                # 주석 사이의 HTML 추출 (주석 자체는 제외)
                wp_content_html = original_html[start_idx + len('<!-- wp본문시작 -->'):end_idx].strip()
                if wp_content_html:
                    # html_content를 바로 설정 (주석 사이의 HTML을 그대로 사용)
                    html_content = wp_content_html
                    
                    # 추출된 HTML을 그대로 사용할 수 있도록 div로 감싸기
                    wrapper = soup.new_tag('div')
                    # HTML 문자열을 파싱하여 추가
                    try:
                        wp_content_parsed = BeautifulSoup(wp_content_html, 'lxml')
                        # 모든 최상위 요소를 wrapper에 추가
                        for element in wp_content_parsed.children:
                            if hasattr(element, 'name') and element.name:
                                wrapper.append(element.extract() if hasattr(element, 'extract') else element)
                        content_element = wrapper
                        logger.info("WordPress 본문 주석 기반 추출 성공")
                    except Exception as e:
                        logger.warning(f"WordPress 주석 기반 추출 실패, 다른 방법 시도: {e}")
                        html_content = None
            
            # WordPress 주석 기반 추출 실패 시 선택자 사용
            if not content_element:
                # 성동구청: .p-table__content (이미지 포함) 우선 확인, 없으면 .ntt_cn_container
                if '성동구청' in office or 'sd.go.kr' in url:
                    # 이미지와 텍스트를 모두 포함하는 td.p-table__content 찾기
                    table_content = soup.select_one('td.p-table__content')
                    if table_content:
                        content_element = table_content
                        logger.info("성동구청 .p-table__content 본문 추출 성공 (이미지 포함)")
                    else:
                        # fallback: .ntt_cn_container만
                        ntt_container = soup.select_one('.ntt_cn_container')
                        if ntt_container:
                            content_element = ntt_container
                            logger.info("성동구청 .ntt_cn_container 본문 추출 성공")
                
                # 강남구청: .post-content 우선 확인
                if not content_element and ('강남구청' in office or 'gangnam.go.kr' in url):
                    post_content = soup.select_one('.post-content')
                    if post_content:
                        content_element = post_content
                        logger.info("강남구청 .post-content 본문 추출 성공")
                
                # 선택자 목록에서 찾기
                if not content_element:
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
            html_content = None
            attachments = []
            processed_urls = set() # To avoid downloading the same file multiple times

            # 성동구청: 첨부파일은 테이블 전체에서 찾아야 하므로, 본문 추출 전에 별도로 저장
            attachment_search_element = None

            if content_element:
                # 성동구청: 본문 컨테이너가 선택되었는지 확인하고, 테이블 메타데이터 제거
                if '성동구청' in office or 'sd.go.kr' in url:
                    # 첨부파일 검색용으로 soup 전체 또는 테이블 전체 사용
                    # 테이블이 있는 경우 테이블 전체를, 없으면 soup 전체를 사용
                    table = soup.select_one('table.p-table')
                    if table:
                        attachment_search_element = table
                    else:
                        attachment_search_element = soup
                    
                    # .p-table__content가 이미 선택되었으면 그대로 사용 (이미지 포함)
                    # 그렇지 않으면 .p-table__content를 찾아서 사용
                    if not content_element or content_element.name != 'td' or 'p-table__content' not in str(content_element.get('class', [])):
                        table_content = soup.select_one('td.p-table__content')
                        if table_content:
                            content_element = table_content
                            logger.info("성동구청 .p-table__content 본문 추출 성공 (이미지 포함)")
                        else:
                            # fallback: .ntt_cn_container만
                            ntt_container = soup.select_one('.ntt_cn_container')
                            if ntt_container:
                                content_element = ntt_container
                
                # 강남구청: 첨부파일은 soup 전체에서 찾아야 함
                if '강남구청' in office or 'gangnam.go.kr' in url:
                    # 첨부파일 검색용으로 soup 전체 사용
                    attachment_search_element = soup
                
                # 서울시청: 평가 시스템 및 불필요한 요소 제거 (텍스트 추출 전에 먼저 제거)
                if '서울특별시청' in office or '서울시청' in office or 'news.seoul.go.kr' in url:
                    # 평가 시스템 제거
                    for rating_elem in content_element.find_all(['div', 'form'], class_=lambda x: x and ('rating' in str(x).lower() or 'satisfaction' in str(x).lower())):
                        rating_elem.decompose()
                    # SNS 공유 버튼 제거
                    for sns_elem in content_element.find_all(['div', 'ul'], class_=lambda x: x and ('sns' in str(x).lower() or 'scrap' in str(x).lower())):
                        sns_elem.decompose()
                    # 댓글 영역 제거 - 직접 클래스명으로도 찾기
                    for comment_elem in content_element.find_all(['div', 'section'], class_='comment_eungdapso'):
                        comment_elem.decompose()
                    # 댓글 영역 제거 (class로 찾기)
                    for comment_elem in content_element.find_all(['div', 'section'], class_=lambda x: x and ('comment' in str(x).lower() or 'eungdapso' in str(x).lower())):
                        comment_elem.decompose()
                    # 댓글 영역 제거 (id로 찾기)
                    for comment_elem in content_element.find_all(['div', 'section'], id=lambda x: x and ('comment' in str(x).lower() or 'livere' in str(x).lower())):
                        comment_elem.decompose()
                    # 메일 박스 제거 - 직접 클래스명으로도 찾기
                    for mail_elem in content_element.find_all(['div', 'form'], class_='mail_box'):
                        mail_elem.decompose()
                    for mail_elem in content_element.find_all(['div', 'form'], class_=lambda x: x and ('mail' in str(x).lower())):
                        mail_elem.decompose()
                    # 공공누리 정보 제거 - 직접 id로도 찾기
                    for ccl_elem in content_element.find_all(['div'], id='content_manager_info'):
                        ccl_elem.decompose()
                    for ccl_elem in content_element.find_all(['div'], id=lambda x: x and ('content_manager' in str(x).lower())):
                        ccl_elem.decompose()
                    # 버튼 그룹 (목록 버튼 등) 제거 - 직접 클래스명으로도 찾기
                    for btn_elem in content_element.find_all(['div', 'a'], class_='btn-back-list'):
                        btn_elem.decompose()
                    for btn_elem in content_element.find_all(['div', 'a'], class_=lambda x: x and ('btn' in str(x).lower() and 'back' in str(x).lower())):
                        btn_elem.decompose()
                    # "내 손안에 서울" 관련 콘텐츠 링크 제거
                    for link_elem in content_element.find_all(['p', 'div'], class_=lambda x: x and ('hwp-link' in str(x).lower() or 'link-show' in str(x).lower())):
                        link_elem.decompose()
                
                # Extract HTML content 먼저 (이미지 처리 전에)
                # WordPress 주석 기반 추출이 성공했으면 html_content는 이미 설정됨
                if 'html_content' not in locals() or html_content is None:
                    html_content = None
                    if 'wp본문시작' in original_html:
                        # 주석 사이의 HTML을 원본에서 그대로 추출
                        start_idx = original_html.find('<!-- wp본문시작 -->')
                        end_idx = original_html.find('<!-- wp본문끝 -->')
                        if start_idx != -1 and end_idx != -1 and end_idx > start_idx:
                            html_content_raw = original_html[start_idx + len('<!-- wp본문시작 -->'):end_idx].strip()
                            # WordPress 주석 기반 추출도 필터링 적용
                            try:
                                html_soup_temp = BeautifulSoup(html_content_raw, 'lxml')
                                for link_elem in html_soup_temp.find_all(['p', 'div'], class_=lambda x: x and ('hwp-link' in str(x).lower() or 'link-show' in str(x).lower())):
                                    link_elem.decompose()
                                for img in html_soup_temp.find_all('img'):
                                    if should_skip_image(img):
                                        img.decompose()
                                
                                # 스타일 포함 요청 시 CSS 추출
                                if include_styles and content_element:
                                    css_styles = self._extract_css_for_element(original_html, content_element, base_url=url)
                                    if css_styles:
                                        html_content = f'<style>\n{css_styles}\n</style>\n{str(html_soup_temp)}'
                                    else:
                                        html_content = str(html_soup_temp)
                                else:
                                    html_content = str(html_soup_temp)
                            except Exception as e:
                                logger.warning(f"WordPress HTML 필터링 실패: {e}")
                                html_content = html_content_raw
                        else:
                            # 원본 HTML에서 content_element 부분을 그대로 추출 (스타일 포함)
                            html_content = self._extract_html_from_original(original_html, content_element, include_styles=include_styles, base_url=url) if content_element else None
                    else:
                        # 원본 HTML에서 해당 요소를 찾아서 추출 (태그 완전 보존, 스타일 포함)
                        html_content = self._extract_html_from_original(original_html, content_element, include_styles=include_styles, base_url=url) if content_element else None
                
                # HTML 콘텐츠에서 "내 손안에 서울" 관련 요소 제거 및 iframe 처리 (추출 후 필터링)
                if html_content:
                    try:
                        html_soup = BeautifulSoup(html_content, 'lxml')
                        # "내 손안에 서울" 관련 콘텐츠 링크 제거
                        for link_elem in html_soup.find_all(['p', 'div'], class_=lambda x: x and ('hwp-link' in str(x).lower() or 'link-show' in str(x).lower())):
                            link_elem.decompose()
                        # 불필요한 이미지 제거
                        for img in html_soup.find_all('img'):
                            if should_skip_image(img):
                                img.decompose()
                        
                        # 성동구청: iframe의 src를 절대 URL로 변환
                        if '성동구청' in office or 'sd.go.kr' in url:
                            for iframe in html_soup.find_all('iframe'):
                                iframe_src = iframe.get('src', '')
                                if iframe_src and not iframe_src.startswith('http'):
                                    # 상대 URL을 절대 URL로 변환
                                    absolute_url = urljoin(url, iframe_src)
                                    iframe['src'] = absolute_url
                                    logger.info(f"성동구청 iframe src를 절대 URL로 변환: {iframe_src} -> {absolute_url}")
                        
                        # 모든 이미지의 src를 절대 URL로 변환
                        for img in html_soup.find_all('img'):
                            img_src = img.get('src', '')
                            if img_src and not img_src.startswith('http'):
                                # 상대 URL을 절대 URL로 변환
                                absolute_url = urljoin(url, img_src)
                                img['src'] = absolute_url
                                logger.debug(f"이미지 src를 절대 URL로 변환: {img_src} -> {absolute_url}")
                        
                        # 모든 링크의 href를 절대 URL로 변환
                        for link in html_soup.find_all('a', href=True):
                            link_href = link.get('href', '')
                            if link_href:
                                # javascript:, #, mailto:, tel: 등은 제외
                                if not (link_href.startswith('http') or 
                                        link_href.startswith('javascript:') or 
                                        link_href.startswith('#') or 
                                        link_href.startswith('mailto:') or 
                                        link_href.startswith('tel:')):
                                    # 상대 URL을 절대 URL로 변환
                                    absolute_url = urljoin(url, link_href)
                                    link['href'] = absolute_url
                                    logger.debug(f"링크 href를 절대 URL로 변환: {link_href} -> {absolute_url}")
                        
                        html_content = str(html_soup)
                    except Exception as e:
                        logger.warning(f"HTML 필터링 실패: {e}")
                
                # 이미지만 있는 경우 먼저 확인 (텍스트 추출 전)
                images = content_element.find_all('img')
                if images:
                    # 임시로 텍스트 추출해서 이미지만 있는지 확인
                    temp_content = content_element.get_text(separator='\n', strip=True)
                    
                    # 강남구청: hidden input의 value도 확인
                    if ('강남구청' in office or 'gangnam.go.kr' in url) and len(temp_content.strip()) < 50:
                        hidden_input = soup.select_one('#content_main_text')
                        if hidden_input and hidden_input.get('value'):
                            hidden_text = hidden_input.get('value').strip()
                            if hidden_text and len(hidden_text) > 10:
                                temp_content = hidden_text
                    
                    # 텍스트가 거의 없고 이미지만 있는 경우
                    if len(temp_content.strip()) < 50:
                        image_urls = []
                        image_alts = []
                        for img in images:
                            # 불필요한 이미지 필터링 (내 손안에 서울 관련 콘텐츠 링크 등)
                            if should_skip_image(img):
                                continue
                            
                            src = img.get('src', '')
                            if src:
                                img_url = urljoin(url, src)
                                image_urls.append(img_url)
                            alt = img.get('alt', '').strip()
                            if alt and alt not in ['1', '2', '3', '4', '5', '6', '7', '8', '9', '10']:
                                image_alts.append(alt)
                        
                        if image_urls:
                            # og:description 메타 태그 확인
                            og_desc = soup.find('meta', property='og:description')
                            if og_desc:
                                desc = og_desc.get('content', '').strip()
                                if desc and len(desc) > 10:
                                    text_content = f"[이미지 콘텐츠]\n{desc}\n\n이미지 {len(image_urls)}개 포함"
                                else:
                                    text_content = f"[이미지 콘텐츠]\n이미지 {len(image_urls)}개 포함"
                            else:
                                text_content = f"[이미지 콘텐츠]\n이미지 {len(image_urls)}개 포함"
                            
                            if image_alts:
                                text_content += f"\n\n이미지 설명: {', '.join(image_alts[:5])}"
                            
                            # 이미지만 있는 경우 attachments에 이미지 URL 추가
                            for img_url in image_urls:
                                attachments.append({
                                    "filename": os.path.basename(img_url) or "image",
                                    "file_url": img_url,
                                    "local_path": None
                                })
                            
                            # html_content가 None이면 content_element에서 직접 생성
                            if not html_content and content_element:
                                try:
                                    # content_element의 HTML 추출 (필터링된 이미지 제외)
                                    filtered_element = BeautifulSoup(str(content_element), 'lxml')
                                    for img in filtered_element.find_all('img'):
                                        if should_skip_image(img):
                                            img.decompose()
                                    html_content = str(filtered_element)
                                    
                                    # 스타일 포함 요청 시 CSS 추출
                                    if include_styles:
                                        css_styles = self._extract_css_for_element(original_html, content_element, base_url=url)
                                        if css_styles:
                                            html_content = f'<style>\n{css_styles}\n</style>\n{html_content}'
                                except Exception as e:
                                    logger.warning(f"이미지만 있는 경우 HTML 생성 실패: {e}")
                                    html_content = str(content_element) if content_element else None
                            
                            # extracted_date는 이미 추출되었으므로 그대로 반환
                            return text_content, html_content, attachments, extracted_date
                
                # --- START: MODIFIED ATTACHMENT LOGIC ---
                # 성동구청의 경우 첨부파일은 테이블 전체에서 찾아야 함
                attachment_search_target = attachment_search_element if attachment_search_element else content_element
                for link in attachment_search_target.find_all('a', href=True):
                    href = link.get('href', '')
                    link_text = link.get_text().lower().strip()
                    href_lower = href.lower()

                    # Check if href or link text indicates a file extension
                    is_attachment_link = (
                        any(href_lower.endswith(ext) for ext in ATTACHMENT_EXTENSIONS) or
                        any(link_text.endswith(ext) for ext in ATTACHMENT_EXTENSIONS) or
                        'downloadBbsFile' in href_lower or  # 성동구청 첨부파일 다운로드 링크
                        '/file/' in href_lower and '/download.do' in href_lower  # 강남구청 첨부파일 다운로드 링크
                    )

                    if is_attachment_link:
                        # Skip common "do-nothing" javascript links
                        if href.startswith('javascript:void') or href == '#':
                            continue
                        
                        # Skip image preview/zoom links (이미지 확대보기 링크 제외)
                        link_text_full = link.get_text(strip=True)
                        skip_keywords = ['사진 확대보기', '이미지 확대', '확대보기', '원본보기', '이미지보기', 
                                        '사진보기', '크게보기', 'view image', 'zoom', 'preview']
                        if any(keyword in link_text_full for keyword in skip_keywords):
                            continue
                        
                        # Resolve relative URLs
                        file_url = urljoin(url, href)
                        
                        if file_url not in processed_urls:
                            # 첨부파일 다운로드 활성화
                            attachment_info = self._download_attachment(file_url, office)
                            if attachment_info:
                                attachments.append(attachment_info)
                            else:
                                # 다운로드 실패 시 URL만 저장 (다운로드 없이)
                                filename = None
                                
                                # 성동구청의 경우 링크 안의 마지막 span에서 파일명 추출
                                if '성동구청' in office or 'sd.go.kr' in url:
                                    # 링크 안의 span 요소들 찾기
                                    spans = link.find_all('span')
                                    if spans:
                                        # 마지막 span이 파일명 (첫 번째는 아이콘, 두 번째가 파일명)
                                        for span in reversed(spans):
                                            span_text = span.get_text(strip=True)
                                            # 아이콘 텍스트가 아닌 실제 파일명 찾기
                                            if span_text and not span_text.endswith('파일') and span_text not in ['미리보기', '다운로드']:
                                                filename = span_text
                                                break
                                
                                # 강남구청의 경우 링크 텍스트에서 파일명 추출 (파일 크기 제거)
                                if not filename and ('강남구청' in office or 'gangnam.go.kr' in url):
                                    link_text_full = link.get_text(strip=True)
                                    # 파일 크기 패턴 제거: [숫자 KB] 또는 [숫자 MB] 등
                                    filename_raw = re.sub(r'\s*\[[\d.]+\s*(KB|MB|GB|bytes?)\]\s*$', '', link_text_full, flags=re.IGNORECASE)
                                    # 인코딩 복구 시도
                                    filename = self._decode_filename_safe(filename_raw) if filename_raw else None
                                    # 이미지 alt 속성에도 파일명이 있을 수 있음
                                    if not filename:
                                        img = link.find('img')
                                        if img:
                                            alt_text = img.get('alt', '').strip()
                                            filename = self._decode_filename_safe(alt_text) if alt_text else None
                                
                                # 파일명을 찾지 못한 경우 링크 텍스트에서 추출
                                if not filename:
                                    link_text = link.get_text(strip=True)
                                    filename = self._decode_filename_safe(link_text) if link_text else None
                                    # 불필요한 텍스트 제거
                                    if filename and filename.lower() in ['미리보기', '다운로드', 'download']:
                                        filename = None
                                # 여전히 파일명을 찾지 못한 경우 URL에서 추출
                                if not filename:
                                    filename = os.path.basename(file_url) or "attachment"
                                attachments.append({
                                    "filename": filename,
                                    "file_url": file_url,
                                    "local_path": None,
                                    "s3_key": None  # S3 업로드 실패했으므로 None
                                })
                            processed_urls.add(file_url)
                # --- END: MODIFIED ATTACHMENT LOGIC ---

                # Extract text content (이미지 처리 후)
                text_content = content_element.get_text(separator='\n', strip=True)
                
                # 강남구청: 숨겨진 input 필드에서 텍스트 추출 시도 (더 정확할 수 있음)
                hidden_text = None
                if ('강남구청' in office or 'gangnam.go.kr' in url):
                    hidden_input = soup.select_one('#content_main_text')
                    if hidden_input and hidden_input.get('value'):
                        hidden_text = hidden_input.get('value').strip()
                        # hidden input의 value가 있으면 우선 사용 (텍스트가 없거나 짧을 때)
                        if hidden_text and (not text_content or len(text_content.strip()) < len(hidden_text)):
                            text_content = hidden_text
                            logger.info("강남구청 숨겨진 input 필드에서 텍스트 추출")
                
                # 이미지와 링크가 있는 경우 처리: 이미지 URL, alt 텍스트, 링크 정보 추출
                # text_content가 없거나 짧을 때 이미지/링크 처리
                if (not text_content or len(text_content.strip()) < 50):
                    images = content_element.find_all('img')
                    links = content_element.find_all('a', href=True)
                    
                    if images or links:
                        image_urls = []
                        image_alts = []
                        link_texts = []
                        
                        # 이미지 정보 수집
                        for img in images:
                            # 불필요한 이미지 필터링 (내 손안에 서울 관련 콘텐츠 링크 등)
                            if should_skip_image(img):
                                continue
                            
                            src = img.get('src', '')
                            if src:
                                # 상대 URL을 절대 URL로 변환
                                img_url = urljoin(url, src)
                                image_urls.append(img_url)
                            alt = img.get('alt', '').strip()
                            if alt and alt not in ['1', '2', '3', '4', '5', '6', '7', '8', '9', '10']:  # 단순 숫자 제외
                                image_alts.append(alt)
                        
                        # 링크 정보 수집 (title 속성 또는 텍스트)
                        for link in links:
                            link_title = link.get('title', '').strip()
                            link_text = link.get_text(strip=True)
                            if link_title:
                                link_texts.append(link_title)
                            elif link_text and link_text not in link_texts and len(link_text) > 5:
                                link_texts.append(link_text)
                        
                        # 이미지 또는 링크가 있으면 처리
                        if image_urls or link_texts:
                            # hidden input의 value가 있으면 그것을 우선 사용
                            if hidden_text:
                                text_content = hidden_text
                                if image_alts:
                                    text_content += f"\n\n이미지 설명: {', '.join(image_alts[:5])}"
                                if link_texts:
                                    text_content += f"\n\n관련 링크: {', '.join(link_texts[:3])}"
                            else:
                                # 텍스트 조합 생성
                                text_parts = []
                                if link_texts:
                                    text_parts.append(f"링크: {link_texts[0]}")
                                if image_alts:
                                    text_parts.extend(image_alts[:3])  # 최대 3개 이미지 alt
                                
                                if text_parts:
                                    text_content = '\n'.join(text_parts)
                                    if image_urls:
                                        text_content += f"\n\n이미지 {len(image_urls)}개 포함"
                                else:
                                    # og:description 메타 태그 확인
                                    og_desc = soup.find('meta', property='og:description')
                                    if og_desc:
                                        desc = og_desc.get('content', '').strip()
                                        if desc:
                                            text_content = f"[이미지 콘텐츠]\n{desc}\n\n이미지 {len(image_urls)}개 포함"
                                        else:
                                            text_content = f"[이미지 콘텐츠]\n이미지 {len(image_urls)}개 포함"
                                    elif image_urls:
                                        text_content = f"[이미지 콘텐츠]\n이미지 {len(image_urls)}개 포함"
                
                # html_content는 이미 추출되었으므로 재추출하지 않음

            # If no content yet, do a last resort text extraction
            if not text_content or len(text_content.strip()) < 10:
                # 메타 태그에서 설명 추출 시도
                og_desc = soup.find('meta', property='og:description')
                if og_desc:
                    meta_desc = og_desc.get('content', '').strip()
                    if meta_desc and len(meta_desc) > 10:
                        text_content = meta_desc
                
                if not text_content:
                    for script in soup(["script", "style", "a"]): # remove anchors too
                        script.extract()
                    text_content = soup.body.get_text(separator='\n', strip=True) if soup.body else soup.get_text(separator='\n', strip=True)
                    
                # HTML도 추출 시도
                if not html_content and soup.body:
                    html_content = str(soup.body.decode_contents())

            # html_content가 있으면 텍스트가 짧아도 반환 (이미지/링크만 있는 경우 처리)
            if html_content and (not text_content or len(text_content.strip()) < 10):
                # html_content가 있으면 최소한의 텍스트라도 생성
                if not text_content:
                    # html_content에서 최소한의 텍스트 추출
                    try:
                        html_soup = BeautifulSoup(html_content, 'lxml')
                        minimal_text = html_soup.get_text(separator=' ', strip=True)[:100]
                        if minimal_text and len(minimal_text.strip()) > 5:
                            text_content = minimal_text
                    except:
                        pass
                # 그래도 없으면 기본 메시지
                if not text_content or len(text_content.strip()) < 5:
                    text_content = "[콘텐츠]" if html_content else None
            
            return (text_content if text_content and len(text_content.strip()) > 5 else None, 
                    html_content, 
                    attachments,
                    extracted_date)  # 날짜 반환 추가

        except requests.exceptions.RequestException as e:
            logger.error(f"Error fetching {url}: {e}")
            return None, None, [], None
        except Exception as e:
            logger.error(f"Unexpected error processing static content from {url}: {e}")
            return None, None, [], None

    def extract_selenium_content(self, url: str, office: str, include_styles: bool = True) -> (Optional[str], Optional[str], List[Dict], Optional[str]):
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

            # 원본 HTML 문자열 저장 (태그 보존을 위해)
            original_html = driver.page_source
            soup = BeautifulSoup(driver.page_source, 'lxml')
            
            # 강남구청: 날짜 추출 (post-info > text-right span에서)
            # 날짜/시간 추출 (지자체별) - Selenium 버전
            extracted_date = None
            
            # 서울시청: WordPress meta 태그에서 날짜/시간 추출
            if '서울특별시청' in office or '서울시청' in office or 'news.seoul.go.kr' in url:
                # og:published_time 또는 article:published_time 메타 태그 확인
                published_time = soup.find('meta', property='og:published_time')
                if not published_time:
                    published_time = soup.find('meta', property='article:published_time')
                if not published_time:
                    published_time = soup.find('meta', attrs={'name': 'published_time'})
                
                if published_time:
                    date_str = published_time.get('content', '').strip()
                    if date_str:
                        try:
                            # ISO 8601 형식 파싱 시도 (예: 2025-11-06T10:22:33+09:00)
                            dt = datetime.fromisoformat(date_str.replace('Z', '+00:00'))
                            extracted_date = dt.strftime('%Y-%m-%d %H:%M:%S')
                            logger.info(f"서울시청 날짜/시간 추출 성공 (Selenium): {extracted_date}")
                        except (ValueError, AttributeError):
                            # 파싱 실패 시 원본 문자열 사용
                            extracted_date = date_str
                            logger.info(f"서울시청 날짜 추출 (파싱 실패, 원본 사용, Selenium): {extracted_date}")
            
            # 강남구청: 날짜 추출 (post-info > text-right span에서)
            elif '강남구청' in office or 'gangnam.go.kr' in url:
                post_info = soup.select_one('.post-info')
                if post_info:
                    text_right = post_info.select_one('.text-right')
                    if text_right:
                        # 첫 번째 span에서 날짜 추출 (YYYY-MM-DD 형식)
                        first_span = text_right.find('span')
                        if first_span:
                            date_text = first_span.get_text(strip=True)
                            # YYYY-MM-DD 형식인지 확인
                            if re.match(r'^\d{4}-\d{2}-\d{2}$', date_text):
                                extracted_date = date_text
                                logger.info(f"강남구청 날짜 추출 성공 (Selenium): {extracted_date}")
            
            # 성동구청: 상세 페이지에서 날짜/시간 추출 시도
            elif '성동구청' in office or 'sd.go.kr' in url:
                # 성동구청 상세 페이지에서 날짜 정보 찾기
                # 여러 패턴 시도
                date_patterns = [
                    soup.find('meta', property='og:published_time'),
                    soup.find('meta', property='article:published_time'),
                    soup.find('meta', attrs={'name': 'published_time'}),
                ]
                
                for meta_tag in date_patterns:
                    if meta_tag:
                        date_str = meta_tag.get('content', '').strip()
                        if date_str:
                            try:
                                dt = datetime.fromisoformat(date_str.replace('Z', '+00:00'))
                                extracted_date = dt.strftime('%Y-%m-%d %H:%M:%S')
                                logger.info(f"성동구청 날짜/시간 추출 성공 (Selenium): {extracted_date}")
                                break
                            except (ValueError, AttributeError):
                                continue

            # WordPress 본문 주석 기반 추출 시도 (최우선)
            content_element = None
            
            # 원본 HTML 문자열에서 주석 찾기
            start_idx = original_html.find('<!-- wp본문시작 -->')
            end_idx = original_html.find('<!-- wp본문끝 -->')
            
            if start_idx != -1 and end_idx != -1 and end_idx > start_idx:
                # 주석 사이의 HTML 추출 (주석 자체는 제외)
                wp_content_html = original_html[start_idx + len('<!-- wp본문시작 -->'):end_idx].strip()
                if wp_content_html:
                    # html_content를 바로 설정 (주석 사이의 HTML을 그대로 사용)
                    html_content = wp_content_html
                    
                    # 추출된 HTML을 그대로 사용할 수 있도록 div로 감싸기
                    wrapper = soup.new_tag('div')
                    # HTML 문자열을 파싱하여 추가
                    try:
                        wp_content_parsed = BeautifulSoup(wp_content_html, 'lxml')
                        # 모든 최상위 요소를 wrapper에 추가
                        for element in wp_content_parsed.children:
                            if hasattr(element, 'name') and element.name:
                                wrapper.append(element.extract() if hasattr(element, 'extract') else element)
                        content_element = wrapper
                        logger.info("WordPress 본문 주석 기반 추출 성공 (Selenium)")
                    except Exception as e:
                        logger.warning(f"WordPress 주석 기반 추출 실패 (Selenium), 다른 방법 시도: {e}")
                        html_content = None
            
            # WordPress 주석 기반 추출 실패 시 선택자 사용
            if not content_element:
                # 성동구청: .p-table__content (이미지 포함) 우선 확인, 없으면 .ntt_cn_container
                if '성동구청' in office or 'sd.go.kr' in url:
                    # 이미지와 텍스트를 모두 포함하는 td.p-table__content 찾기
                    table_content = soup.select_one('td.p-table__content')
                    if table_content:
                        content_element = table_content
                        logger.info("성동구청 .p-table__content 본문 추출 성공 (이미지 포함, Selenium)")
                    else:
                        # fallback: .ntt_cn_container만
                        ntt_container = soup.select_one('.ntt_cn_container')
                        if ntt_container:
                            content_element = ntt_container
                            logger.info("성동구청 .ntt_cn_container 본문 추출 성공 (Selenium)")
                
                # 강남구청: .post-content 우선 확인
                if not content_element and ('강남구청' in office or 'gangnam.go.kr' in url):
                    post_content = soup.select_one('.post-content')
                    if post_content:
                        content_element = post_content
                        logger.info("강남구청 .post-content 본문 추출 성공 (Selenium)")
                
                # 선택자 목록에서 찾기
                if not content_element:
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
            html_content = None
            attachments = []
            processed_urls = set() # To avoid downloading the same file multiple times

            # 성동구청: 첨부파일은 테이블 전체에서 찾아야 하므로, 본문 추출 전에 별도로 저장
            attachment_search_element = None

            if content_element:
                # 성동구청: 본문 컨테이너가 선택되었는지 확인하고, 테이블 메타데이터 제거
                if '성동구청' in office or 'sd.go.kr' in url:
                    # 첨부파일 검색용으로 soup 전체 또는 테이블 전체 사용
                    # 테이블이 있는 경우 테이블 전체를, 없으면 soup 전체를 사용
                    table = soup.select_one('table.p-table')
                    if table:
                        attachment_search_element = table
                    else:
                        attachment_search_element = soup
                    
                    # .p-table__content가 이미 선택되었으면 그대로 사용 (이미지 포함)
                    # 그렇지 않으면 .p-table__content를 찾아서 사용
                    if not content_element or content_element.name != 'td' or 'p-table__content' not in str(content_element.get('class', [])):
                        table_content = soup.select_one('td.p-table__content')
                        if table_content:
                            content_element = table_content
                            logger.info("성동구청 .p-table__content 본문 추출 성공 (이미지 포함, Selenium)")
                        else:
                            # fallback: .ntt_cn_container만
                            ntt_container = soup.select_one('.ntt_cn_container')
                            if ntt_container:
                                content_element = ntt_container
                
                # 강남구청: 첨부파일은 soup 전체에서 찾아야 함
                if '강남구청' in office or 'gangnam.go.kr' in url:
                    # 첨부파일 검색용으로 soup 전체 사용
                    attachment_search_element = soup
                
                # 서울시청: 평가 시스템 및 불필요한 요소 제거
                if '서울특별시청' in office or '서울시청' in office or 'news.seoul.go.kr' in url:
                    # 평가 시스템 제거
                    for rating_elem in content_element.find_all(['div', 'form'], class_=lambda x: x and ('rating' in x.lower() or 'satisfaction' in x.lower())):
                        rating_elem.decompose()
                    # SNS 공유 버튼 제거
                    for sns_elem in content_element.find_all(['div', 'ul'], class_=lambda x: x and ('sns' in x.lower() or 'scrap' in x.lower())):
                        sns_elem.decompose()
                    # 댓글 영역 제거 (comment_eungdapso 클래스 포함)
                    # class로 찾기
                    for comment_elem in content_element.find_all(['div', 'section'], class_=lambda x: x and ('comment' in str(x).lower() or 'eungdapso' in str(x).lower())):
                        comment_elem.decompose()
                    # id로 찾기
                    for comment_elem in content_element.find_all(['div', 'section'], id=lambda x: x and ('comment' in str(x).lower() or 'livere' in str(x).lower())):
                        comment_elem.decompose()
                    # 메일 박스 제거
                    for mail_elem in content_element.find_all(['div', 'form'], class_=lambda x: x and ('mail' in str(x).lower())):
                        mail_elem.decompose()
                    # 공공누리 정보 제거
                    for ccl_elem in content_element.find_all(['div'], id=lambda x: x and ('content_manager' in str(x).lower())):
                        ccl_elem.decompose()
                    # 버튼 그룹 (목록 버튼 등) 제거
                    for btn_elem in content_element.find_all(['div', 'a'], class_=lambda x: x and ('btn' in str(x).lower() and 'back' in str(x).lower())):
                        btn_elem.decompose()
                    # "내 손안에 서울" 관련 콘텐츠 링크 제거
                    for link_elem in content_element.find_all(['p', 'div'], class_=lambda x: x and ('hwp-link' in str(x).lower() or 'link-show' in str(x).lower())):
                        link_elem.decompose()
                
                # --- START: MODIFIED ATTACHMENT LOGIC ---
                # 성동구청의 경우 첨부파일은 테이블 전체에서 찾아야 함
                attachment_search_target = attachment_search_element if attachment_search_element else content_element
                for link in attachment_search_target.find_all('a', href=True):
                    href = link.get('href', '')
                    link_text = link.get_text().lower().strip()
                    href_lower = href.lower()

                    # Check if href or link text indicates a file extension
                    is_attachment_link = (
                        any(href_lower.endswith(ext) for ext in ATTACHMENT_EXTENSIONS) or
                        any(link_text.endswith(ext) for ext in ATTACHMENT_EXTENSIONS) or
                        'downloadBbsFile' in href_lower or  # 성동구청 첨부파일 다운로드 링크
                        '/file/' in href_lower and '/download.do' in href_lower  # 강남구청 첨부파일 다운로드 링크
                    )

                    if is_attachment_link:
                        # Skip common "do-nothing" javascript links
                        if href.startswith('javascript:void') or href == '#':
                            continue
                        
                        # Skip image preview/zoom links (이미지 확대보기 링크 제외)
                        link_text_full = link.get_text(strip=True)
                        skip_keywords = ['사진 확대보기', '이미지 확대', '확대보기', '원본보기', '이미지보기', 
                                        '사진보기', '크게보기', 'view image', 'zoom', 'preview']
                        if any(keyword in link_text_full for keyword in skip_keywords):
                            continue
                        
                        # Resolve relative URLs
                        file_url = urljoin(url, href)
                        
                        if file_url not in processed_urls:
                            # 첨부파일 다운로드 활성화
                            attachment_info = self._download_attachment(file_url, office)
                            if attachment_info:
                                attachments.append(attachment_info)
                            else:
                                # 다운로드 실패 시 URL만 저장 (다운로드 없이)
                                filename = None
                                
                                # 성동구청의 경우 링크 안의 마지막 span에서 파일명 추출
                                if '성동구청' in office or 'sd.go.kr' in url:
                                    # 링크 안의 span 요소들 찾기
                                    spans = link.find_all('span')
                                    if spans:
                                        # 마지막 span이 파일명 (첫 번째는 아이콘, 두 번째가 파일명)
                                        for span in reversed(spans):
                                            span_text = span.get_text(strip=True)
                                            # 아이콘 텍스트가 아닌 실제 파일명 찾기
                                            if span_text and not span_text.endswith('파일') and span_text not in ['미리보기', '다운로드']:
                                                filename = span_text
                                                break
                                
                                # 강남구청의 경우 링크 텍스트에서 파일명 추출 (파일 크기 제거)
                                if not filename and ('강남구청' in office or 'gangnam.go.kr' in url):
                                    link_text_full = link.get_text(strip=True)
                                    # 파일 크기 패턴 제거: [숫자 KB] 또는 [숫자 MB] 등
                                    filename_raw = re.sub(r'\s*\[[\d.]+\s*(KB|MB|GB|bytes?)\]\s*$', '', link_text_full, flags=re.IGNORECASE)
                                    # 인코딩 복구 시도
                                    filename = self._decode_filename_safe(filename_raw) if filename_raw else None
                                    # 이미지 alt 속성에도 파일명이 있을 수 있음
                                    if not filename:
                                        img = link.find('img')
                                        if img:
                                            alt_text = img.get('alt', '').strip()
                                            filename = self._decode_filename_safe(alt_text) if alt_text else None
                                
                                # 파일명을 찾지 못한 경우 링크 텍스트에서 추출
                                if not filename:
                                    link_text = link.get_text(strip=True)
                                    filename = self._decode_filename_safe(link_text) if link_text else None
                                    # 불필요한 텍스트 제거
                                    if filename and filename.lower() in ['미리보기', '다운로드', 'download']:
                                        filename = None
                                # 여전히 파일명을 찾지 못한 경우 URL에서 추출
                                if not filename:
                                    filename = os.path.basename(file_url) or "attachment"
                                attachments.append({
                                    "filename": filename,
                                    "file_url": file_url,
                                    "local_path": None,
                                    "s3_key": None  # S3 업로드 실패했으므로 None
                                })
                            processed_urls.add(file_url)
                # --- END: MODIFIED ATTACHMENT LOGIC ---

                # Extract HTML content 먼저 (이미지 처리 전에)
                # WordPress 주석 기반 추출이 성공했으면 html_content는 이미 설정됨
                if 'html_content' not in locals() or html_content is None:
                    html_content = None
                    if 'wp본문시작' in original_html:
                        # 주석 사이의 HTML을 원본에서 그대로 추출
                        start_idx = original_html.find('<!-- wp본문시작 -->')
                        end_idx = original_html.find('<!-- wp본문끝 -->')
                        if start_idx != -1 and end_idx != -1 and end_idx > start_idx:
                            html_content_raw = original_html[start_idx + len('<!-- wp본문시작 -->'):end_idx].strip()
                            # WordPress 주석 기반 추출도 필터링 적용
                            try:
                                html_soup_temp = BeautifulSoup(html_content_raw, 'lxml')
                                for link_elem in html_soup_temp.find_all(['p', 'div'], class_=lambda x: x and ('hwp-link' in str(x).lower() or 'link-show' in str(x).lower())):
                                    link_elem.decompose()
                                for img in html_soup_temp.find_all('img'):
                                    if should_skip_image(img):
                                        img.decompose()
                                
                                # 스타일 포함 요청 시 CSS 추출
                                if include_styles and content_element:
                                    css_styles = self._extract_css_for_element(original_html, content_element, base_url=url)
                                    if css_styles:
                                        html_content = f'<style>\n{css_styles}\n</style>\n{str(html_soup_temp)}'
                                    else:
                                        html_content = str(html_soup_temp)
                                else:
                                    html_content = str(html_soup_temp)
                            except Exception as e:
                                logger.warning(f"WordPress HTML 필터링 실패: {e}")
                                html_content = html_content_raw
                        else:
                            # 원본 HTML에서 content_element 부분을 그대로 추출 (스타일 포함)
                            html_content = self._extract_html_from_original(original_html, content_element, include_styles=include_styles, base_url=url) if content_element else None
                    else:
                        # 원본 HTML에서 해당 요소를 찾아서 추출 (태그 완전 보존, 스타일 포함)
                        html_content = self._extract_html_from_original(original_html, content_element, include_styles=include_styles, base_url=url) if content_element else None
                
                # HTML 콘텐츠에서 "내 손안에 서울" 관련 요소 제거 및 iframe 처리 (추출 후 필터링)
                if html_content:
                    try:
                        html_soup = BeautifulSoup(html_content, 'lxml')
                        # "내 손안에 서울" 관련 콘텐츠 링크 제거
                        for link_elem in html_soup.find_all(['p', 'div'], class_=lambda x: x and ('hwp-link' in str(x).lower() or 'link-show' in str(x).lower())):
                            link_elem.decompose()
                        # 불필요한 이미지 제거
                        for img in html_soup.find_all('img'):
                            if should_skip_image(img):
                                img.decompose()
                        
                        # 성동구청: iframe의 src를 절대 URL로 변환
                        if '성동구청' in office or 'sd.go.kr' in url:
                            for iframe in html_soup.find_all('iframe'):
                                iframe_src = iframe.get('src', '')
                                if iframe_src and not iframe_src.startswith('http'):
                                    # 상대 URL을 절대 URL로 변환
                                    absolute_url = urljoin(url, iframe_src)
                                    iframe['src'] = absolute_url
                                    logger.info(f"성동구청 iframe src를 절대 URL로 변환 (Selenium): {iframe_src} -> {absolute_url}")
                        
                        # 모든 이미지의 src를 절대 URL로 변환
                        for img in html_soup.find_all('img'):
                            img_src = img.get('src', '')
                            if img_src and not img_src.startswith('http'):
                                # 상대 URL을 절대 URL로 변환
                                absolute_url = urljoin(url, img_src)
                                img['src'] = absolute_url
                                logger.debug(f"이미지 src를 절대 URL로 변환 (Selenium): {img_src} -> {absolute_url}")
                        
                        # 모든 링크의 href를 절대 URL로 변환
                        for link in html_soup.find_all('a', href=True):
                            link_href = link.get('href', '')
                            if link_href:
                                # javascript:, #, mailto:, tel: 등은 제외
                                if not (link_href.startswith('http') or 
                                        link_href.startswith('javascript:') or 
                                        link_href.startswith('#') or 
                                        link_href.startswith('mailto:') or 
                                        link_href.startswith('tel:')):
                                    # 상대 URL을 절대 URL로 변환
                                    absolute_url = urljoin(url, link_href)
                                    link['href'] = absolute_url
                                    logger.debug(f"링크 href를 절대 URL로 변환 (Selenium): {link_href} -> {absolute_url}")
                        
                        html_content = str(html_soup)
                    except Exception as e:
                        logger.warning(f"HTML 필터링 실패: {e}")
                
                # Extract text content
                text_content = content_element.get_text(separator='\n', strip=True)
                
                # 강남구청: 숨겨진 input 필드에서 텍스트 추출 시도 (더 정확할 수 있음)
                hidden_text = None
                if ('강남구청' in office or 'gangnam.go.kr' in url):
                    hidden_input = soup.select_one('#content_main_text')
                    if hidden_input and hidden_input.get('value'):
                        hidden_text = hidden_input.get('value').strip()
                        # hidden input의 value가 있으면 우선 사용 (텍스트가 없거나 짧을 때)
                        if hidden_text and (not text_content or len(text_content.strip()) < len(hidden_text)):
                            text_content = hidden_text
                            logger.info("강남구청 숨겨진 input 필드에서 텍스트 추출 (Selenium)")
                
                # 이미지와 링크가 있는 경우 처리: 이미지 URL, alt 텍스트, 링크 정보 추출
                # text_content가 없거나 짧을 때 이미지/링크 처리
                if (not text_content or len(text_content.strip()) < 50):
                    images = content_element.find_all('img')
                    links = content_element.find_all('a', href=True)
                    
                    if images or links:
                        image_urls = []
                        image_alts = []
                        link_texts = []
                        
                        # 이미지 정보 수집
                        for img in images:
                            # 불필요한 이미지 필터링 (내 손안에 서울 관련 콘텐츠 링크 등)
                            if should_skip_image(img):
                                continue
                            
                            src = img.get('src', '')
                            if src:
                                # 상대 URL을 절대 URL로 변환
                                img_url = urljoin(url, src)
                                image_urls.append(img_url)
                            alt = img.get('alt', '').strip()
                            if alt and alt not in ['1', '2', '3', '4', '5', '6', '7', '8', '9', '10']:  # 단순 숫자 제외
                                image_alts.append(alt)
                        
                        # 링크 정보 수집 (title 속성 또는 텍스트)
                        for link in links:
                            link_title = link.get('title', '').strip()
                            link_text = link.get_text(strip=True)
                            if link_title:
                                link_texts.append(link_title)
                            elif link_text and link_text not in link_texts and len(link_text) > 5:
                                link_texts.append(link_text)
                        
                        # 이미지 또는 링크가 있으면 처리
                        if image_urls or link_texts:
                            # hidden input의 value가 있으면 그것을 우선 사용
                            if hidden_text:
                                text_content = hidden_text
                                if image_alts:
                                    text_content += f"\n\n이미지 설명: {', '.join(image_alts[:5])}"
                                if link_texts:
                                    text_content += f"\n\n관련 링크: {', '.join(link_texts[:3])}"
                            else:
                                # 텍스트 조합 생성
                                text_parts = []
                                if link_texts:
                                    text_parts.append(f"링크: {link_texts[0]}")
                                if image_alts:
                                    text_parts.extend(image_alts[:3])  # 최대 3개 이미지 alt
                                
                                if text_parts:
                                    text_content = '\n'.join(text_parts)
                                    if image_urls:
                                        text_content += f"\n\n이미지 {len(image_urls)}개 포함"
                                else:
                                    # og:description 메타 태그 확인
                                    og_desc = soup.find('meta', property='og:description')
                                    if og_desc:
                                        desc = og_desc.get('content', '').strip()
                                        if desc:
                                            text_content = f"[이미지 콘텐츠]\n{desc}\n\n이미지 {len(image_urls)}개 포함"
                                        else:
                                            text_content = f"[이미지 콘텐츠]\n이미지 {len(image_urls)}개 포함"
                                    elif image_urls:
                                        text_content = f"[이미지 콘텐츠]\n이미지 {len(image_urls)}개 포함"

            if not text_content or len(text_content.strip()) < 10:
                # 메타 태그에서 설명 추출 시도
                og_desc = soup.find('meta', property='og:description')
                if og_desc:
                    meta_desc = og_desc.get('content', '').strip()
                    if meta_desc and len(meta_desc) > 10:
                        text_content = meta_desc
                
                if not text_content:
                    for script in soup(["script", "style", "a"]):
                        script.extract()
                    text_content = soup.body.get_text(separator='\n', strip=True) if soup.body else soup.get_text(separator='\n', strip=True)
                    
                # HTML도 추출 시도
                if not html_content and soup.body:
                    html_content = str(soup.body.decode_contents())

            # html_content가 있으면 텍스트가 짧아도 반환 (이미지/링크만 있는 경우 처리)
            if html_content and (not text_content or len(text_content.strip()) < 10):
                # html_content가 있으면 최소한의 텍스트라도 생성
                if not text_content:
                    # html_content에서 최소한의 텍스트 추출
                    try:
                        html_soup = BeautifulSoup(html_content, 'lxml')
                        minimal_text = html_soup.get_text(separator=' ', strip=True)[:100]
                        if minimal_text and len(minimal_text.strip()) > 5:
                            text_content = minimal_text
                    except:
                        pass
                # 그래도 없으면 기본 메시지
                if not text_content or len(text_content.strip()) < 5:
                    text_content = "[콘텐츠]" if html_content else None
            
            return (text_content if text_content and len(text_content.strip()) > 5 else None,
                    html_content,
                    attachments,
                    extracted_date)  # 날짜 반환 추가

        except (TimeoutException, WebDriverException) as e:
            logger.error(f"Selenium error for {url}: {e}")
            return None, None, [], None
        except Exception as e:
            logger.error(f"Unexpected error processing Selenium content from {url}: {e}")
            return None, None, [], None

    def extract_content(self, url: str, office: str) -> (Optional[str], Optional[str], List[Dict], Optional[str]):
        """
        Extract content from URL, trying static first, then Selenium if needed.
        Returns: (text_content, html_content, attachments, extracted_date)
        """
        logger.info(f"Extracting content from {office}: {url}")

        content, html_content, attachments, extracted_date = self.extract_static_content(url, office)
        if content or attachments:
            logger.info(f"Static extraction successful. Content: {len(content) if content else 0} chars, HTML: {len(html_content) if html_content else 0} chars, Attachments: {len(attachments)}")
            return content, html_content, attachments, extracted_date

        logger.info("Static extraction yielded no results, trying Selenium...")
        content, html_content, attachments, extracted_date = self.extract_selenium_content(url, office)
        if content or attachments:
            logger.info(f"Selenium extraction successful. Content: {len(content) if content else 0} chars, HTML: {len(html_content) if html_content else 0} chars, Attachments: {len(attachments)}")
            return content, html_content, attachments, extracted_date

        logger.warning(f"Failed to extract anything from {url}")
        return None, None, [], None

def clean_scraped_content(text: Optional[str]) -> Optional[str]:
    """
    Cleans raw scraped text by removing common boilerplate.
    Uses regex to remove headers, footers, metadata, etc.
    """
    if not text:
        return None

    cleaned_text = text

    # Define a list of regex patterns to remove
    # re.DOTALL makes '.' match newlines
    # re.MULTILINE makes '^' match the start of lines
    patterns_to_remove = [
        # --- [기존] 페이지 설명 (가장 일반적인 형태) ---
        r'^\s*.*? 내용 상세보기로 .*? 첨부파일을 보여줍니다\s*\.\n',

        # --- [신규] 다양한 "상세보기/정보제공" 페이지 설명 (금천, 구로, 노원, 동구 등) ---
        # 예: "... 상세보기 - ... 정보 제공", "게시물 상세 정보를 ... 정보 제공", "...로 구성"
        r'^\s*.*?(?:상세보기|정보 제공|정보를 제공합니다|로 구성)\s*[-:–].*?\n',

        # --- [기존] 영등포구 헤더 ---
        r'^\s*우리구소식\n홈\n.*?\n공공누리의 정보를 제공합니다\s*\.\n',

        # --- [기존] 강동구 헤더 ---
        r'^\s*강동소식 상세보기\s-.*?(?:\n\s*이전글\n|\n\s*다음글\n)', # 강동구

        # --- [신규] 송파구 헤더 ---
        # 예: "본문\n공지사항 상세보기 - \t\t\t\t\n\t\t\t\t\t제목"
        r'^\s*본문\n공지사항 상세보기\s-.*?\n\s*제목\n',

        # --- [기D] 헤더/경로 (가장 일반적인 형태) ---
        r'^\s*새소식\nHOME\n.*?\n새소식\n',
        
        # --- [신규] 기타 헤더/경로 (중구, 금천, 서초, 은평, 동구 등) ---
        # 예: "공지사항\n홈\n중구소개...", "금천소식\n홈\n우리금천...", "홈\n열린구청..."
        r'^\s*(?:공지사항|금천소식|홈|HOME)\n.*?(?:공지사항|금천소식|새소식|알림사항)\s*\n',

        # --- [신규] 접근성/공유 버튼 블록 (금천, 은평, 전남 등) ---
        # 예: "점자뷰어보기\n...인쇄", "인쇄하기\nSNS퍼가기..."
        r'^\s*(?:점자뷰어보기|인쇄하기|SNS공유 열림버튼)\n.*?(?:인쇄|닫기|본문 시작)\s*\n',
        
        # --- [기존] SNS/인쇄 버튼 (일반) ---
        r'SNS 공유하기 레이어 열기\nSNS 공유하기 레이어 닫기\n프린트하기\n',
        
        # --- [기존] 메타데이터 블록 (가장 일반적인 형태) ---
        r'담당부서\n.*?\n조회수\n\s*\d+\s*\n',

        # --- [신규] 다양한 메타데이터 블록 (중구, 노원, 부산진, 수영, 기장, 마포 등) ---
        # 예: "분류\n...\n담당부서\n...\n작성일...", "부서/팀\n...\n전화번호...", "작성자\n...\n문의전화...", "작성일 : ...\n조회수 : ..."
        r'^\s*(?:분류|부서/팀|작성자|작성일|등록일)\s*[:\n].*?(?:조회수|조회|연락처|전화번호)\s*[:\n].*?\n',
        
        # --- [신규] 간단한 메타데이터 블록 (순창, 영덕, 의령 등) ---
        # 예: "조회수 : ...\n등록일 : ...\n작성부서 : ..."
        r'^\s*조회수\s*:.*?\n\s*등록일\s*:.*?\n\s*작성부서\s*:.*?\n',

        # --- [기존] 첨부파일 블록 (일반) ---
        r'첨부파일\n.*?(?=(?:본 공공저작물은|콘텐츠 만족도|이 페이지에서 제공하는|목록\n|본 저작물은))',

        # --- [기존] 저작권/라이선스 (가장 일반적인 형태) ---
        r'본 (?:공공)?저작물은.*?\n',
        
        # --- [신규] 저작권/라이선스 (유형 표시 형태) (중구, 동구, 남원, 창원, 나주 등) ---
        # 예: "제1유형:출처표시\n조건에 따라 이용 할 수 있습니다."
        r'^\s*(?:제\d유형|출처표시)[\s\S]*?조건에 따라 (?:이용|사용) ?할 수 있습니다\s*\.?\n',

        # --- [기존] 하단 네비게이션 (일반) ---
        r'목록\n(?:이전글\n.*?\n)?(?:다음글\n.*)?',

        # --- [신규] 하단 네비게이션 (이전/다음글만 있는 경우) (중구, 목포 등) ---
        # "목록" 키워드 없이 이전글/다음글만 있는 경우
        r'^\s*(?:이전글|다음글)\n.*?(?:\n\n|\Z)',

        # --- [기존] 만족도 조사 (일반) ---
        r'콘텐츠 만족도\n.*?\n맨 위로\n',
        r'이 페이지에서 제공하는 정보에 대하여.*?모달창 닫기',
        
        # --- [신규] 만족도 조사 (다른 형태) (중구, 수영, 기장 등) ---
        # 예: "해당 메뉴에 대한 만족도를 알려주세요...", "만족도 영역\n페이지의 내용이나..."
        r'^\s*(?:해당 메뉴|만족도 영역|페이지의 내용)[\s\S]*?(?:확인|매우 불만족|모달창 닫기)\s*$',

        # --- [신규] 하단 담당자 정보 (부산진, 동구, 남원 등) ---
        # 예: "담당부서 :\n연락처 :\n최종수정일 : ..."
        r'^\s*담당부서\s*:[\s\S]*?(?:연락처|최종수정일)\s*:[\s\S]*$',

        # --- [기존] 기타 푸터 (일반) ---
        r'관련사이트\n.*?\n이 누리집은.*?\n',
        r'게시물 저장 중입니다\.',
        r'최종업데이트\n\d{4}\.\d{2}\.\d{2}', 
    ]

    for pattern in patterns_to_remove:
        cleaned_text = re.sub(
            pattern,
            '',
            cleaned_text,
            flags=re.DOTALL | re.MULTILINE
        )

    # Final cleanup: strip leading/trailing whitespace
    cleaned_text = cleaned_text.strip()

    # Optional: Consolidate excessive blank lines
    cleaned_text = re.sub(r'\n{3,}', '\n\n', cleaned_text)

    # If cleaning removed everything, return None
    return cleaned_text if cleaned_text else None

def process_notice(notice: Dict, extractor: ContentExtractor) -> Dict:
    """Worker function to process a single notice."""
    try:
        url = extractor.normalize_url(notice.get('url'), notice.get('office'))
        if not url:
            logger.warning(f"Skipping '{notice['title']}' - invalid or unresolvable URL")
            return {**notice, 'summary': None, 'content': None, 'attachments': [], 'extraction_status': 'invalid_url'}

        office_name = notice.get('office', 'Unknown')

        # 1. Get the raw content
        raw_content, html_content, attachments, extracted_date = extractor.extract_content(url, office_name)

        # 2. Clean the raw content
        cleaned_content = clean_scraped_content(raw_content)
        
        # 3. Clean the raw content AGAIN (some sites have nested footers)
        # This second pass helps clean up remainders
        if cleaned_content:
             cleaned_content = clean_scraped_content(cleaned_content)

        # 4. 날짜 업데이트 (강남구청의 경우 추출된 날짜로 교체)
        final_date = notice.get('date')
        if extracted_date:
            final_date = extracted_date
            logger.info(f"날짜 업데이트: {notice.get('date')} -> {extracted_date}")

        # 5. thumbnail_url 추출 (content에서 첫 번째 img 태그의 src, 필터링된 이미지 제외)
        thumbnail_url = None
        if html_content:
            try:
                html_soup = BeautifulSoup(html_content, 'lxml')
                # 모든 이미지를 찾되, 필터링된 이미지는 제외
                all_images = html_soup.find_all('img')
                first_img = None
                for img in all_images:
                    if not should_skip_image(img):
                        first_img = img
                        break
                
                if first_img and first_img.get('src'):
                    img_src = first_img.get('src')
                    # 상대 경로인 경우 절대 경로로 변환
                    if img_src and not img_src.startswith('http'):
                        thumbnail_url = urljoin(url, img_src)
                    else:
                        thumbnail_url = img_src
                    logger.debug(f"Thumbnail URL 추출: {thumbnail_url}")
            except Exception as e:
                logger.warning(f"Thumbnail URL 추출 실패: {e}")

        # 6. summary 생성 (개행 문자를 공백으로 대체하고 200자 제한)
        summary = None
        if cleaned_content:
            # 개행 문자를 모두 공백으로 대체 (\n, \r\n, \r 등)
            summary = re.sub(r'[\r\n]+', ' ', cleaned_content)
            # 연속된 공백을 하나로 정리
            summary = re.sub(r'\s+', ' ', summary).strip()
            # 200자 제한
            if len(summary) > 200:
                summary = summary[:200]
                logger.debug(f"Summary 200자 제한 적용: {len(summary)}자")

        # 7. Return the result with the cleaned content
        # extraction_status 결정: cleaned_content, html_content, 또는 attachments가 있으면 success
        extraction_status = 'success' if (cleaned_content or html_content or attachments) else 'failed'
        
        return {
            **notice,
            'date': final_date,  # 날짜 업데이트
            'thumbnail_url': thumbnail_url,  # 썸네일 URL
            'attachments': attachments,
            'summary': summary,  # 요약 (개행 문자 제거, 200자 제한)
            'content': html_content,  # HTML 태그 포함 본문
            'extraction_status': extraction_status
        }
    except Exception as e:
        logger.error(f"Error processing '{notice['title']}': {e}")
        return {**notice, 'summary': None, 'content': None, 'attachments': [], 'extraction_status': 'error'}

def main():
    input_file = 'data/extracted_contents.json'
    output_file = 'data/extracted_contents_with_content.json'
    # MAX_WORKERS는 config.py에서 가져옴

    extractor = ContentExtractor()

    try:
        with open(input_file, 'r', encoding='utf-8') as f:
            all_notices = json.load(f)

        # 모든 공지사항 처리
        notices = all_notices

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
                    results[idx] = {**original_notice, 'summary': None, 'attachments': [], 'extraction_status': 'exception'}

        # Save results
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump([r for r in results if r is not None], f, ensure_ascii=False, indent=4)

        success_count = sum(1 for r in results if r and r['extraction_status'] == 'success')
        logger.info(f"Extraction complete. {success_count}/{len(results)} successful extractions saved to {output_file}")

    except FileNotFoundError:
        logger.error(f"Input file {input_file} not found")
        sys.exit(1)  # 에러 발생 시 종료 코드 1 반환
    except Exception as e:
        logger.error(f"An error occurred: {e}")
        sys.exit(1)  # 에러 발생 시 종료 코드 1 반환
    finally:
        extractor.close_driver() # Ensure main thread's driver is closed if it was created

if __name__ == "__main__":
    main()