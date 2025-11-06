import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin
from pprint import pprint
import csv
from typing import Tuple
import re

# New imports for Selenium
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.chrome.options import Options as ChromeOptions
from webdriver_manager.chrome import ChromeDriverManager
# New imports for advanced waiting and interaction
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, ElementClickInterceptedException, NoSuchElementException

def find_rss_feeds_selenium(urls_list):
    """
    Analyzes a list of URLs to discover their RSS/Atom feeds by
    using a full Selenium-controlled browser to render JavaScript,
    close cookie banners, and spider potential feed pages.
    
    Strategies:
    1. Auto-Discovery: Checks <link> tags in <head>.
    2. Heuristics: Checks <a> tags for direct feed links.
    3. Keyword Spidering: Finds <a> links with "rss" and visits them.
    4. Brute-Force Spidering: If 1-3 fail, visits *all* internal
       links from the homepage (up to a limit) and runs 1-2 on them.

    Args:
        urls_list (list): A list of website URLs as strings.

    Returns:
        dict: A dictionary where keys are the original URLs and
              values are a list of found feed URLs.
    """
    
    # --- Setup Feed Finding Constants ---
    FEED_TYPES = [
        'application/rss+xml',
        'application/atom+xml',
        'application/xml',
        'text/xml',
        'application/rdf+xml',
    ]
    
    results = {}
    
    # --- Setup Selenium Webdriver ---
    print("Setting up Selenium Chrome driver (this may download chromedriver)...")
    chrome_options = ChromeOptions()
    chrome_options.add_argument("--headless")
    chrome_options.add_argument("--log-level=3")
    chrome_options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36")
    chrome_options.add_experimental_option('excludeSwitches', ['enable-logging'])
    # Handle Korean (and other) language pages
    chrome_options.add_argument("--lang=en-US,ko-KR")
    chrome_options.add_experimental_option('prefs', {'intl.accept_languages': 'en-US,en,ko-KR,ko'})

    
    service = ChromeService(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=chrome_options)
    print("Selenium driver is ready.")

    for base_url in urls_list:
        found_feeds = set()
        pages_to_spider = set() # From Strategy 3
        all_internal_links = set() # For Strategy 4
        visited_urls = set([base_url])
        
        try:
            # --- Primary Page Load ---
            html_content = get_rendered_html(driver, base_url)
            if not html_content:
                print(f"Skipping {base_url}, page load failed.")
                continue

            base_domain = urlparse(base_url).netloc
            soup = BeautifulSoup(html_content, 'html.parser')

            # --- Run Strategies 1, 2 & 3 (Discovery) on Main Page ---
            print(f"\n--- Checking: {base_url} ---")
            print("Running Strategies 1, 2 & 3 on main page...")
            run_discovery_strategies(base_url, base_domain, soup, found_feeds, pages_to_spider, visited_urls, all_internal_links)

            # --- STRATEGY 4: Brute-Force Spidering (NEW) ---
            if not found_feeds:
                print(f"\nRunning Strategy 4: Brute-force spidering internal links...")
                
                # Prioritize pages we *think* are about RSS (from Strategy 3)
                prioritized_links = list(pages_to_spider) + list(all_internal_links - pages_to_spider)
                
                # Limit the crawl to the first 20 links to avoid full-site crawl
                # This is the "brute-force" part
                links_to_check = prioritized_links[:20] 
                print(f"Will check up to {len(links_to_check)} internal pages.")

                for i, page_url in enumerate(links_to_check):
                    if found_feeds:
                        print("Found feeds during spidering, stopping search.")
                        break
                        
                    print(f"--- Spidering link {i+1}/{len(links_to_check)}: {page_url} ---")
                    spidered_html = get_rendered_html(driver, page_url)
                    if not spidered_html:
                        continue
                    
                    spidered_soup = BeautifulSoup(spidered_html, 'html.parser')
                    
                    # Run Strategies 1 & 2 on the *spidered* page
                    # We pass new empty sets to prevent recursive spidering
                    run_discovery_strategies(page_url, base_domain, spidered_soup, found_feeds, set(), visited_urls, set())
            
            if not found_feeds:
                print(f"No feeds found for {base_url} after all strategies.")

        except Exception as e:
            print(f"An unexpected error occurred while processing {base_url}: {e}")
        
        results[base_url] = list(found_feeds)

    # Clean up the browser instance
    print("\nShutting down Selenium driver.")
    driver.quit()
    return results

def get_rendered_html(driver, url):
    """
    Uses Selenium to load a URL, wait for content,
    and try to click cookie banners.
    Returns the final page source HTML.
    """
    try:
        print(f"Loading page: {url}")
        driver.get(url)
        
        # ** NEW: Explicit wait **
        # Wait up to 10 seconds for the <body> tag to be present
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.TAG_NAME, "body"))
        )
        print("Page body is loaded.")
        
        # ** NEW: Try to close cookie banners **
        try_close_cookie_banner(driver)
        
        # Give a final second for any JS post-click
        time.sleep(1) 
        
        return driver.page_source
        
    except TimeoutException:
        print(f"Page timed out loading: {url}")
        return None
    except Exception as e:
        print(f"Error loading page {url} with Selenium: {e}")
        return None

def try_close_cookie_banner(driver):
    """
    Tries to find and click common cookie consent buttons.
    """
    COOKIE_KEYWORDS = ['Accept', 'Agree', 'Consent', 'OK', 'Got it', 'Allow all', '모두 허용'] # Added Korean
    
    # This is a complex XPath that looks for buttons/links
    # containing any of the keywords.
    xpath_parts = [f"contains(text(), '{key}')" for key in COOKIE_KEYWORDS] + \
                  [f"contains(@aria-label, '{key}')" for key in COOKIE_KEYWORDS] + \
                  [f"contains(., '{key}')" for key in COOKIE_KEYWORDS] # More general check
    
    xpath = f"(//button | //a | //div[@role='button'])[{' or '.join(xpath_parts)}]"
    
    try:
        # Wait max 2 seconds for a banner to appear
        WebDriverWait(driver, 2).until(
            EC.element_to_be_clickable((By.XPATH, xpath))
        )
        
        # Find all matching elements
        buttons = driver.find_elements(By.XPATH, xpath)
        for button in buttons:
            if button.is_displayed() and button.is_enabled():
                print(f"Clicking cookie banner: '{button.text[:30]}...'")
                # Try JS click first, as it's more robust
                driver.execute_script("arguments[0].click();", button)
                print("Cookie banner clicked.")
                return # Click the first one we find and exit
                
    except (TimeoutException, NoSuchElementException):
        print("No obvious cookie banner found or it's not clickable.")
    except ElementClickInterceptedException:
        print("Cookie banner was found but something else blocked the click.")
    except Exception as e:
        print(f"Error trying to click cookie banner: {e}")


def run_discovery_strategies(page_url, base_domain, soup, found_feeds, pages_to_spider, visited_urls, all_internal_links):
    """
    Helper function to run Strategy 1 (link tags) and 
    Strategy 2/3 (anchor tags) on a given BeautifulSoup soup object.
    
    Modifies found_feeds, pages_to_spider, visited_urls, 
    and all_internal_links in-place.
    """
    
    # --- STRATEGY 1: Auto-Discovery ---
    print("Running Strategy 1 (Auto-Discovery)...")
    links = soup.find_all('link', type=lambda t: t in [
        'application/rss+xml', 'application/atom+xml', 'application/xml',
        'text/xml', 'application/rdf+xml'
    ])
    
    for link in links:
        href = link.get('href')
        if href:
            full_url = urljoin(page_url, href)
            if full_url not in found_feeds:
                print(f"Found feed via <link> tag: {full_url}")
                found_feeds.add(full_url)
                visited_urls.add(full_url)
    
    if not links:
        print("No <link> tags found.")

    # --- STRATEGY 2, 3 & 4 (Data Gathering) ---
    print("Running Strategy 2/3/4 (Analyzing <a> links)...")
    
    anchor_links = soup.find_all('a', href=True)
    FEED_EXTENSIONS = re.compile(r'.*\.(xml|atom|rss)$', re.IGNORECASE)
    # Added Korean keywords
    FEED_KEYWORDS = ['rss', 'feed', 'atom'] 
    
    for link in anchor_links:
        href_original = link.get('href')
        if not href_original:
            continue
            
        href_lower = href_original.lower()
        text = link.get_text().lower()
        
        full_url = urljoin(page_url, href_original)
        
        # Skip external, JS, mail, or anchors
        try:
            is_external = urlparse(full_url).netloc != base_domain
        except Exception:
            is_external = True # Malformed URL, skip it
            
        if is_external or href_lower.startswith(('javascript:', 'mailto:', '#', 'tel:')):
            continue
            
        if full_url in visited_urls:
            continue
            
        visited_urls.add(full_url) # Mark as visited *before* processing

        # STRATEGY 2: Check if it's a direct feed link
        if FEED_EXTENSIONS.search(href_lower) or 'feedburner.com' in href_lower:
            print(f"Found direct feed (Strategy 2) via <a> tag: {full_url}")
            found_feeds.add(full_url)
        
        # STRATEGY 3: Check if it's a link to a page *about* RSS
        elif any(keyword in href_lower for keyword in FEED_KEYWORDS) or \
             any(keyword in text for keyword in FEED_KEYWORDS):
            
            print(f"Found potential RSS *page* (Strategy 3) to spider: {full_url}")
            pages_to_spider.add(full_url) # Add to prioritized spider list
        
        # STRATEGY 4: Add to the "brute-force" list
        else:
            all_internal_links.add(full_url)

def load_urls_from_csv(file_path: str) -> list[Tuple[str, str]]:
    """
    Loads office names and URLs from a CSV file.

    Args:
        file_path (str): The path to the CSV file.

    Returns:
        A list of tuples, where each tuple contains (office_name, url).
    """
    urls_to_check = []
    
    with open(file_path, mode='r', encoding='utf-8') as infile:
        reader = csv.DictReader(infile)
        for row in reader:
            if '기관명' in row and '홈페이지' in row:
                urls_to_check.append((row['기관명'], row['홈페이지']))
                
    return urls_to_check


# --- Example Usage ---
if __name__ == "__main__":
    input_file_path = 'data/local_sites.csv'

    urls_to_check = load_urls_from_csv(input_file_path)
    
    
    # Run the finder
    feeds = find_rss_feeds_selenium(urls_to_check)
    
    print("\n--- Final Results ---")
    # pprint makes the dictionary output easier to read
    pprint(feeds)
