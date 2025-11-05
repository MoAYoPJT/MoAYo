#!/usr/bin/env python3
"""
Analyzes notice board URLs to determine if they use HTML <table> elements for listings,
using Selenium to handle JavaScript-loaded content.
Runs sequentially in a single thread using a persistent browser session.
"""
import logging
from typing import Optional
import requests  # Keep for requests.exceptions.RequestException
from bs4 import BeautifulSoup
import json, csv
import lxml

# --- Selenium Imports ---
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, WebDriverException
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.chrome.options import Options

logger = logging.getLogger(__name__)
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

USER_AGENT = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/5.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/5.36'

# --- MODIFIED FUNCTION ---
def check_url_for_table(driver: webdriver.Chrome, url: str) -> (Optional[str], Optional[str]):
    """
    Fetches a single URL using an *existing* Selenium driver and checks
    if it contains a <table> element.

    Args:
        driver (webdriver.Chrome): The active Selenium driver instance.
        url (str): The URL to check.

    Returns:
        A tuple of (pattern_name, error_message).
    """
    logger.debug(f"Checking for <table> in URL: {url}")
    
    try:
        # Set a reasonable page load timeout for each navigation
        driver.set_page_load_timeout(15)
        driver.get(url)

        # Wait up to 10 seconds for at least one <table> element to be present
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.TAG_NAME, "table"))
        )
        
        # If the wait succeeds, a table was found
        logger.info(f"[+] SUCCESS: Found <table> element in {url}")
        return '<table>', None

    except TimeoutException:
        # This means the 10-second wait expired, and no <table> was found
        logger.debug(f"[-] No <table> element found in {url} (Wait timed out)")
        return None, None
    except WebDriverException as err:
        # Catches page load errors, crashes, etc.
        error_message = str(err).splitlines()[0] if str(err).splitlines() else str(err)
        logger.error(f"[!] WebDriver error checking {url}: {error_message}")
        return None, error_message
    except Exception as err:
        # Catches other unexpected errors
        logger.error(f"[!] An unexpected error occurred while checking {url}: {err}")
        return None, str(err)
    # --- NO driver.quit() here ---

def load_urls_from_csv(file_path: str) -> list[tuple[str, str]]:
    """
    Loads office names and URLs from a CSV file.
    """
    urls_to_check = []
    with open(file_path, mode='r', encoding='utf-8') as infile:
        reader = csv.DictReader(infile)
        for row in reader:
            if '기관명' in row and '공지사항' in row:
                urls_to_check.append((row['기관명'], row['공지사항']))
    return urls_to_check

if __name__ == "__main__":
    input_file_path = 'data/local_sites.csv'
    driver = None  # Define driver in the outer scope
    
    try:
        logger.info("Script started. Loading URLs...")
        urls_to_check = load_urls_from_csv(input_file_path)
        logger.info(f"Loaded {len(urls_to_check)} URLs from CSV.")

        if not urls_to_check:
            logger.warning("No URLs found to check. Please check CSV file and column names ('기관명', '공지사항'). Exiting.")
            exit()
        
        # --- Initialize Driver ONCE before the loop ---
        logger.info("Initializing Selenium WebDriver...")
        chrome_options = Options()
        chrome_options.add_argument("--headless")
        chrome_options.add_argument("--disable-gpu")
        chrome_options.add_argument(f"user-agent={USER_AGENT}")
        chrome_options.add_argument("--log-level=3")
        chrome_options.add_experimental_option('excludeSwitches', ['enable-logging'])
        
        # This will now only run ONCE
        service = ChromeService(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service, options=chrome_options)
        logger.info("WebDriver initialized. Starting sequential check...")
        # --- End of Driver Init ---

        pages_with_table = []
        pages_without_table = []
        error_pages = []
        
        for office, url in urls_to_check:
            # Pass the *same* driver instance into the function
            pattern, error = check_url_for_table(driver, url)
            
            if error:
                error_pages.append({'office': office, 'url': url, 'error': error})
            elif pattern:
                pages_with_table.append({'office': office, 'url': url})
            else:
                pages_without_table.append({'office': office, 'url': url})
        
        print("\n--- Table Analysis Complete ---")
        print(f"Total URLs checked: {len(urls_to_check)}")
        print(f"Pages with <table>: {len(pages_with_table)}")
        print(f"Pages without <table>: {len(pages_without_table)}")
        print(f"Pages with errors: {len(error_pages)}")

        # Save results to a JSON file
        results = {
            'pages_with_table': pages_with_table,
            'pages_without_table': pages_without_table,
            'error_pages': error_pages
        }

        output_path = "data/table_analysis_results.json"
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(results, f, ensure_ascii=False, indent=4)

        print(f"\nResults saved to {output_path}")

    except FileNotFoundError:
        logger.error(f"The file '{input_file_path}' was not found. Please ensure it exists.")
    except Exception as e:
        logger.error(f"An unexpected error occurred: {e}")
    finally:
        # --- Quit Driver ONCE after the loop is done ---
        if driver:
            logger.info("All checks complete. Shutting down WebDriver...")
            driver.quit()