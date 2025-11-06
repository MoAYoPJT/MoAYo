#!/usr/bin/env python3
"""
Analyzes notice board URLs to determine if they use HTML <table> elements 
for listings.
"""

import csv
import json
import logging
from concurrent.futures import ThreadPoolExecutor, as_completed
from typing import Optional, Tuple

import requests
from bs4 import BeautifulSoup


logger = logging.getLogger(__name__)
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

MAX_WORKERS = 20


def check_url_for_table(url: str) -> Tuple[Optional[str], Optional[str], list[str]]:
    """
    Fetches a single URL and checks if it contains a <table> element.

    Args:
        url (str): The URL to check.

    Returns:
        A tuple of (pattern_name, error_message, selectors).
        - ('<table>', None, selectors) if a <table> is found, with selectors list.
        - (None, None, []) if no <table> is found but the page was accessed successfully.
        - (None, error_message, []) if an exception occurred during the request.
    """
    logger.debug(f"Checking for <table> in URL: {url}")
    
    try:
        headers = {
            'User-Agent': (
                'Mozilla/5.0 (Windows NT 10.0; Win64; x64) '
                'AppleWebKit/537.36 (KHTML, like Gecko) '
                'Chrome/91.0.4472.124 Safari/537.36'
            )
        }
        response = requests.get(url, headers=headers, timeout=10, verify=False)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, 'lxml')

        tables = soup.find_all('table')
        if tables:
            selectors = set()
            for table in tables:
                selectors.add('table')
                if 'id' in table.attrs:
                    selectors.add(f"#{table['id']}")
                if 'class' in table.attrs:
                    for cls in table['class']:
                        selectors.add(f".{cls}")
            logger.info(f"[+] SUCCESS: Found <table> element in {url}")
            return '<table>', None, list(selectors)

        logger.debug(f"[-] No <table> element found in {url}")
        return None, None, []

    except requests.exceptions.RequestException as err:
        logger.error(
            f"[!] An error occurred while checking {url} for table: {err}"
        )
        return None, str(err), []


def worker(office_name: str, url: str) -> Tuple[str, str, Optional[str], Optional[str], list[str]]:
    """
    Worker function for the thread pool to check for a table.

    Args:
        office_name (str): Name of the office.
        url (str): URL to check.

    Returns:
        A tuple containing (office_name, url, pattern, error, selectors).
    """
    pattern, error, selectors = check_url_for_table(url)
    return office_name, url, pattern, error, selectors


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
            if '기관명' in row and '공지사항' in row:
                urls_to_check.append((row['기관명'], row['공지사항']))
                
    return urls_to_check


def main() -> None:
    """Main function to run the table analysis."""
    input_file_path = 'data/local_sites.csv'

    try:
        urls_to_check = load_urls_from_csv(input_file_path)

        pages_with_table = []
        pages_without_table = []
        error_pages = []

        with ThreadPoolExecutor(max_workers=MAX_WORKERS) as executor:
            future_to_url = {
                executor.submit(worker, office, url): url 
                for office, url in urls_to_check
            }

            for future in as_completed(future_to_url):
                office, url, pattern, error, selectors = future.result()

                if error:
                    error_pages.append({
                        'office': office,
                        'url': url,
                        'error': error
                    })
                elif pattern:
                    pages_with_table.append({
                        'office': office,
                        'url': url,
                        'selectors': selectors
                    })
                else:
                    pages_without_table.append({
                        'office': office,
                        'url': url
                    })

        # Print summary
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


if __name__ == "__main__":
    main()
