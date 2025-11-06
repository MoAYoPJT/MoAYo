#!/usr/bin/env python3
"""
Extracts title, date, and URL from tables in pages_with_table from table_analysis_results.json
"""

import json
import os
import sys
import logging
import re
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

def clean_title(title: str) -> str:
    """
    제목에서 불필요한 마커를 제거합니다.
    예: "NEW", "N", "NEW!", "신규" 등
    """
    if not title:
        return title
    
    # 제목 끝에 붙어있는 마커들 제거 (정규식 사용)
    # "NEW", "N", "NEW!", "신규" 등 제거 (대소문자 구분 없음)
    title = re.sub(r'\s*(NEW|N|NEW!|신규)\s*$', '', title, flags=re.IGNORECASE)
    # 양쪽 공백 제거
    title = title.strip()
    
    return title

def extract_content_from_seoul_list(soup: BeautifulSoup) -> List[Dict[str, str]]:
    """
    서울시청 공지사항 리스트 구조에서 추출
    구조: <div class="news-lst"> 안에 <div class="item"> 요소들
    각 item: <a href="..."> <em class="subject">제목</em> <em class="date">날짜</em>
    """
    rows = []
    news_list = soup.select_one('div.news-lst')
    if not news_list:
        return rows
    
    items = news_list.select('div.item')
    for item in items:
        link = item.find('a')
        if not link:
            continue
        
        href = link.get('href', '')
        if not href:
            continue
        
        # 제목 추출
        subject_em = item.select_one('em.subject')
        title = subject_em.get_text(strip=True) if subject_em else ''
        # 제목에서 "NEW" 마커 제거
        title = clean_title(title)
        
        # 날짜 추출
        date_em = item.select_one('em.date')
        if date_em:
            # <i> 태그를 먼저 제거한 후 텍스트 추출
            for i_tag in date_em.find_all('i'):
                i_tag.decompose()  # 태그 제거
            date = date_em.get_text(strip=True)
        else:
            date = ''
        
        if title and href:
            rows.append({
                'title': title,
                'date': date,
                'url': href  # Will be made absolute later
            })
    
    return rows

def extract_content_from_table(table: BeautifulSoup, office: str = '', url: str = '') -> List[Dict[str, str]]:
    """
    Extracts title, date, and URL from a table.

    Assumes table structure: skip thead, in tbody, each tr has tds,
    typically td[0] = number, td[1] = title with <a>, td[2] = date

    Args:
        table (BeautifulSoup): The table element.
        office (str): Office name to determine table structure.
        url (str): Page URL to determine table structure.

    Returns:
        List of dicts with 'title', 'date', 'url'
    """
    rows = []
    tbody = table.find('tbody')
    if tbody is None:
        # Some tables don't have tbody
        tbody = table

    # 성동구청 온라인접수 테이블 구조 확인
    is_seongdong_online = '성동구청' in office and ('bookingOnlineRceptList' in url or 'selectTnOnlineRceptListU' in url)
    # 강남구청 테이블 구조 확인 (번호, 제목, 담당부서, 조회수, 작성일)
    is_gangnam = '강남구청' in office or 'gangnam.go.kr' in url
    
    for tr in tbody.find_all('tr'):
        tds = tr.find_all('td')
        if len(tds) < 3:
            continue  # Skip headers or incomplete rows

        # 강남구청: td[0]=번호, td[1]=제목, td[2]=담당부서, td[3]=조회수, td[4]=작성일(마지막)
        if is_gangnam and len(tds) >= 5:
            title_td = tds[1]
            date_td = tds[-1]  # 마지막 td가 작성일
            
            link = title_td.find('a')
            if link is None:
                continue
            
            title = link.get_text(strip=True)
            title = clean_title(title)
            relative_url = link.get('href', '')
            date = date_td.get_text(strip=True)
            
            if title and date and relative_url:
                rows.append({
                    'title': title,
                    'date': date,
                    'url': relative_url
                })
        # 성동구청 온라인접수: td[0]=번호, td[1]=제목, td[2]=접수인원, td[3]=접수기간
        elif is_seongdong_online and len(tds) >= 4:
            title_td = tds[1]
            period_td = tds[3]  # 접수기간
            
            link = title_td.find('a')
            if link is None:
                continue
            
            title = link.get_text(strip=True)
            title = clean_title(title)
            relative_url = link.get('href', '')
            
            # 접수기간에서 첫 번째 날짜 추출
            period_text = period_td.get_text(separator=' ', strip=True)
            # "2025.11.03 00시 ~ 2025.11.21 00시" 형식에서 첫 번째 날짜 추출
            date_match = re.search(r'(\d{4}\.\d{2}\.\d{2})', period_text)
            if date_match:
                date = date_match.group(1)
            else:
                date = period_text.split('~')[0].strip() if '~' in period_text else period_text
            
            if title and date and relative_url:
                rows.append({
                    'title': title,
                    'date': date,
                    'url': relative_url
                })
        else:
            # 기존 로직: td[0] = number, td[1] = title link, td[2] = date
            title_td = tds[1]
            date_td = tds[2]

            link = title_td.find('a')
            if link is None:
                continue

            title = link.get_text(strip=True)
            # 제목에서 "NEW" 마커 제거
            title = clean_title(title)
            relative_url = link.get('href', '')
            date = date_td.get_text(strip=True)

            if title and date and relative_url:
                rows.append({
                    'title': title,
                    'date': date,
                    'url': relative_url  # Will be made absolute later
                })

    return rows

def extract_from_page(office: str, url: str, selectors: List[str], max_items: int = 10) -> List[Dict[str, str]]:
    """
    Fetches a page and extracts content from its table using selectors.

    Args:
        office (str): Office name.
        url (str): Page URL.
        selectors (List[str]): List of CSS selectors to try for the table.
        max_items (int): Maximum number of items to extract per office (default: 10).

    Returns:
        List of extracted entries, each with 'office', 'title', 'date', 'url'
    """
    logger.info(f"Processing {office}: {url}")

    try:
        headers = {'User-Agent': USER_AGENT}
        response = requests.get(url, headers=headers, timeout=15, verify=certifi.where())
        response.raise_for_status()

        soup = BeautifulSoup(response.content, 'lxml')

        # 서울시청은 리스트 구조이므로 별도 처리
        if '서울특별시청' in office or '서울시청' in office:
            rows = extract_content_from_seoul_list(soup)
        else:
            # 기존 테이블 구조 처리
            table = None
            for selector in selectors:
                element = soup.select_one(selector)
                if element and element.name == 'table':
                    table = element
                    break

            if table is None:
                logger.warning(f"No table found for {office} using selectors: {selectors}")
                return []

            rows = extract_content_from_table(table, office, url)
        total_found = len(rows)

        # Limit the number of items (take first N items, which are usually the most recent)
        if total_found > max_items:
            rows = rows[:max_items]
            logger.info(f"Limited to {max_items} items from {office} (total: {total_found} items found)")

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
    input_file = 'data/table_analysis_results.json'
    output_file = 'data/extracted_contents.json'
    # 각 지자체당 최대 추출 개수 (환경변수로 설정 가능)
    MAX_ITEMS_PER_OFFICE = int(os.environ.get('MAX_ITEMS_PER_OFFICE', '10'))

    try:
        with open(input_file, 'r', encoding='utf-8') as f:
            data = json.load(f)

        pages_with_table = data.get('pages_with_table', [])
        pages_without_table = data.get('pages_without_table', [])

        all_extracted = []
        # 테이블 구조 페이지 처리
        for page in pages_with_table:
            office = page['office']
            url = page['url']
            # selectors가 없으면 기본 선택자 사용
            selectors = page.get('selectors', ['table'])

            extracted = extract_from_page(office, url, selectors, max_items=MAX_ITEMS_PER_OFFICE)
            all_extracted.extend(extracted)
        
        # 테이블이 없는 페이지도 처리 (서울시청 등 리스트 구조)
        for page in pages_without_table:
            office = page['office']
            url = page['url']
            # 서울시청은 리스트 구조이므로 selectors는 무시됨
            selectors = page.get('selectors', [])

            extracted = extract_from_page(office, url, selectors, max_items=MAX_ITEMS_PER_OFFICE)
            all_extracted.extend(extracted)

        # Save results
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(all_extracted, f, ensure_ascii=False, indent=4)

        print(f"Extraction complete. Extracted {len(all_extracted)} items to {output_file}")
        print(f"(Each office limited to {MAX_ITEMS_PER_OFFICE} items)")

    except FileNotFoundError:
        logger.error(f"File {input_file} not found.")
        sys.exit(1)  # 에러 발생 시 종료 코드 1 반환
    except Exception as e:
        logger.error(f"An error occurred: {e}")
        sys.exit(1)  # 에러 발생 시 종료 코드 1 반환

if __name__ == "__main__":
    main()
