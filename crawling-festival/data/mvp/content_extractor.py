#!/usr/bin/env python3
"""
Extracts title, date, and URL from tables in pages_with_table from table_analysis_results.json
"""

import json
import logging
from typing import Optional, List, Dict
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin
import certifi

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

def extract_content_from_table(table: BeautifulSoup) -> List[Dict[str, str]]:
    """
    Extracts title, date, and URL from a table.

    Assumes table structure: skip thead, in tbody, each tr has tds,
    typically td[0] = number, td[1] = title with <a>, td[2] = date

    Args:
        table (BeautifulSoup): The table element.

    Returns:
        List of dicts with 'title', 'date', 'url'
    """
    rows = []
    tbody = table.find('tbody')
    if tbody is None:
        # Some tables don't have tbody
        tbody = table

    for tr in tbody.find_all('tr'):
        tds = tr.find_all('td')
        if len(tds) < 3:
            continue  # Skip headers or incomplete rows

        # Assume: td[0] = number, td[1] = title link, td[2] = date
        title_td = tds[1]
        date_td = tds[2]

        link = title_td.find('a')
        if link is None:
            continue

        title = link.get_text(strip=True)
        relative_url = link.get('href', '')
        date = date_td.get_text(strip=True)

        if title and date and relative_url:
            rows.append({
                'title': title,
                'date': date,
                'url': relative_url  # Will be made absolute later
            })

    return rows

def extract_from_page(office: str, url: str, selectors: List[str]) -> List[Dict[str, str]]:
    """
    Fetches a page and extracts content from its table using selectors.

    Args:
        office (str): Office name.
        url (str): Page URL.
        selectors (List[str]): List of CSS selectors to try for the table.

    Returns:
        List of extracted entries, each with 'office', 'title', 'date', 'url'
    """
    logger.info(f"Processing {office}: {url}")

    try:
        headers = {'User-Agent': USER_AGENT}
        response = requests.get(url, headers=headers, timeout=15, verify=certifi.where())
        response.raise_for_status()

        soup = BeautifulSoup(response.content, 'lxml')

        table = None
        for selector in selectors:
            element = soup.select_one(selector)
            if element and element.name == 'table':
                table = element
                break

        if table is None:
            logger.warning(f"No table found for {office} using selectors: {selectors}")
            return []

        rows = extract_content_from_table(table)

        # Make URLs absolute
        for row in rows:
            row['url'] = urljoin(url, row['url'])
            row['office'] = office

        logger.info(f"Extracted {len(rows)} items from {office}")
        return rows

    except requests.exceptions.RequestException as e:
        logger.error(f"Error fetching {url}: {e}")
        return []
    except Exception as e:
        logger.error(f"Unexpected error processing {url}: {e}")
        return []

def main():
    input_file = 'table_analysis_results.json'
    output_file = 'extracted_contents.json'

    try:
        with open(input_file, 'r', encoding='utf-8') as f:
            data = json.load(f)

        pages_with_table = data.get('pages_with_table', [])

        all_extracted = []
        for page in pages_with_table:
            office = page['office']
            url = page['url']
            selectors = page['selectors']

            extracted = extract_from_page(office, url, selectors)
            all_extracted.extend(extracted)

        # Save results
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(all_extracted, f, ensure_ascii=False, indent=4)

        print(f"Extraction complete. Extracted {len(all_extracted)} items to {output_file}")

    except FileNotFoundError:
        logger.error(f"File {input_file} not found.")
    except Exception as e:
        logger.error(f"An error occurred: {e}")

if __name__ == "__main__":
    main()
