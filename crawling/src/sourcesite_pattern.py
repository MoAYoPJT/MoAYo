
import logging
from typing import Optional
from bs4 import BeautifulSoup
import json, csv

# --- Selenium Imports ---
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, WebDriverException
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.chrome.options import Options
import lxml

logger = logging.getLogger(__name__)
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

MAX_WORKERS = 20

# CSS classes to search for
CLASSES_TO_SEARCH = ['news-lst', 'bd-list', 'bdList', 'lst1', 'boardList', 'bloglist-wrap', 'tstyle_list', 'board-list', 'boardWrap', 'boardList tac']

def check_url_for_class(driver: webdriver.Chrome, url: str, class_names: list) -> (dict, Optional[str]):
    """
    Fetches a single URL using Selenium and checks if it contains specific CSS class names.

    Args:
        driver (webdriver.Chrome): The active Selenium driver instance.
        url (str): The URL to check.
        class_names (list): List of class names to search for.

    Returns:
        A tuple of (found_classes, error_message).
    """
    logger.debug(f"Checking for classes {class_names} in URL: {url}")
    found_classes = {cls: False for cls in class_names}
    
    try:
        driver.set_page_load_timeout(20)
        driver.get(url)

        # Wait up to 10 seconds for at least one of the potential elements to be present.
        # This is crucial for pages that load content with JavaScript.
        selectors = [f".{cls}" for cls in class_names]
        wait_condition = EC.presence_of_element_located((By.CSS_SELECTOR, ", ".join(selectors)))
        WebDriverWait(driver, 10).until(wait_condition)

        # Once we know at least one element is present, get the page source
        soup = BeautifulSoup(driver.page_source, 'lxml')
        
        for class_name in class_names:
            if soup.select_one(f".{class_name}"):
                found_classes[class_name] = True
                logger.info(f"[+] SUCCESS: Found class '{class_name}' in {url}")
        
        return found_classes, None

    except TimeoutException:
        logger.info(f"[-] No target classes found in {url} (wait timed out)")
        return found_classes, None # Return dict of False values, no error
    except WebDriverException as err:
        error_message = str(err).splitlines()[0] if str(err).splitlines() else str(err)
        logger.error(f"[!] WebDriver error checking {url}: {error_message}")
        return {}, error_message


def load_urls_from_json(file_path: str) -> list[tuple[str, str]]:
    """
    Loads office names and URLs from a JSON file containing pages_without_table.

    Args:
        file_path (str): The path to the JSON file.

    Returns:
        A list of tuples, where each tuple contains (office_name, url).
    """
    urls_to_check = []
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
            pages_without_table = data.get('pages_without_table', [])
            for page in pages_without_table:
                urls_to_check.append((page['office'], page['url']))
        logger.info(f"Loaded {len(urls_to_check)} pages from {file_path}")
        return urls_to_check
    except FileNotFoundError:
        logger.error(f"The file '{file_path}' was not found. Please ensure it exists.")
        return []
    except json.JSONDecodeError as e:
        logger.error(f"Error decoding JSON from {file_path}: {e}")
        return []

def save_results(results_by_class, offices_with_any_class, offices_without_any_class, error_pages, output_path):
    """Save analysis results organized by class to JSON file."""
    results = {
        'offices_with_any_class': offices_with_any_class,
        'offices_without_any_class': offices_without_any_class,
        'class_results': results_by_class,
        'error_pages': error_pages,
        'total_classes_searched': len(results_by_class),
        'total_offices_with_class': len(offices_with_any_class),
        'total_offices_without_class': len(offices_without_any_class),
        'total_offices_checked': len(offices_with_any_class) + len(offices_without_any_class) + len(error_pages)
    }

    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(results, f, ensure_ascii=False, indent=4)

    print(f"Results saved to {output_path}")

if __name__ == "__main__":
    # Read pages_without_table from previous analysis results
    json_input_path = 'data/table_analysis_results.json'
    output_path = 'data/class_analysis_results.json'
    driver = None
    
    try:
        logger.info("Script started. Loading URLs...")
        urls_to_check = load_urls_from_json(json_input_path)
        
        if not urls_to_check:
            logger.warning(f"No URLs found in {json_input_path}. Exiting.")
            exit(1)
        
        logger.info(f"Loaded {len(urls_to_check)} pages to check for classes: {CLASSES_TO_SEARCH}")

        # --- Initialize Selenium WebDriver ---
        logger.info("Initializing Selenium WebDriver...")
        chrome_options = Options()
        chrome_options.add_argument("--headless")
        chrome_options.add_argument("--disable-gpu")
        chrome_options.add_argument(f"user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/5.36")
        chrome_options.add_argument("--log-level=3")
        chrome_options.add_experimental_option('excludeSwitches', ['enable-logging'])
        
        service = ChromeService(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service, options=chrome_options)
        logger.info("WebDriver initialized. Starting sequential check...")

        # --- Initialize result containers ---
        results_by_class = {cls: [] for cls in CLASSES_TO_SEARCH}
        offices_with_any_class = []
        offices_without_any_class = []
        pages_with_errors = []

        # --- Process URLs sequentially ---
        for office, url in urls_to_check:
            found_classes, error = check_url_for_class(driver, url, CLASSES_TO_SEARCH)
            
            if error:
                pages_with_errors.append({'office': office, 'url': url, 'error': error})
            else:
                office_found_any_class = False
                for class_name, found in found_classes.items():
                    if found:
                        results_by_class[class_name].append(office)
                        office_found_any_class = True
                
                if office_found_any_class:
                    offices_with_any_class.append({'office': office, 'url': url})
                else:
                    offices_without_any_class.append({'office': office, 'url': url})

        print("\n--- Class Analysis Complete ---")
        print(f"Total URLs checked: {len(urls_to_check)}")
        print(f"Total offices with at least one class: {len(offices_with_any_class)}")
        print(f"Total offices with no classes found: {len(offices_without_any_class)}")
        print(f"Pages with errors: {len(error_pages)}")
        
        print("\n--- Results by Class ---")
        for class_name, offices in results_by_class.items():
            if len(offices) > 0:
                print(f"- {class_name}: {len(offices)} offices")

        # Save results
        save_results(results_by_class, offices_with_any_class, offices_without_any_class, error_pages, output_path)
        
        print(f"\nAnalysis complete. Results saved to {output_path}")
        
    except Exception as e:
        logger.error(f"An unexpected error occurred in the main script: {e}", exc_info=True)
    finally:
        if driver:
            logger.info("All checks complete. Shutting down WebDriver...")
            driver.quit()
