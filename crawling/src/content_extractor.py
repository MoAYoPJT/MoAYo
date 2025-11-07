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
from urllib.parse import urljoin, urlparse, parse_qs, urlencode, urlunparse
import certifi
from config import MAX_ITEMS_PER_OFFICE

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

def find_next_page_url(soup: BeautifulSoup, current_url: str, office: str) -> Optional[str]:
    """
    페이지네이션에서 다음 페이지 URL을 찾습니다.
    
    Args:
        soup: 현재 페이지의 BeautifulSoup 객체
        current_url: 현재 페이지 URL
        office: 지자체 이름
    
    Returns:
        다음 페이지 URL 또는 None
    """
    # 현재 페이지 번호 찾기 (여러 방법 시도)
    current_page = 1
    
    # 방법 1: active 클래스가 있는 페이지 번호 찾기 (강남구청: paginate_button active)
    active_page = soup.find('li', class_='active')
    if not active_page:
        # 강남구청: paginate_button active 클래스 찾기
        active_page = soup.find('li', class_=lambda x: x and 'active' in str(x))
    
    if active_page:
        active_link = active_page.find('a')
        if active_link:
            # data-page 속성 확인
            data_page = active_link.get('data-page')
            if data_page:
                try:
                    current_page = int(data_page)
                except (ValueError, TypeError):
                    pass
            else:
                # onclick에서 페이지 번호 추출 (강남구청: selectPage_func(1))
                onclick = active_link.get('onclick', '')
                if onclick:
                    match = re.search(r'selectPage_func\((\d+)\)', onclick)
                    if match:
                        try:
                            current_page = int(match.group(1))
                        except (ValueError, TypeError):
                            pass
                # 텍스트에서 페이지 번호 추출
                if current_page == 1:
                    text = active_link.get_text(strip=True)
                    if text.isdigit():
                        try:
                            current_page = int(text)
                        except (ValueError, TypeError):
                            pass
    
    # 방법 2: fetchStart hidden input 찾기 (서울시청 등)
    fetch_start_input = soup.find('input', {'name': 'fetchStart'})
    if fetch_start_input:
        fetch_start_value = fetch_start_input.get('value')
        if fetch_start_value:
            try:
                current_page = int(fetch_start_value)
            except (ValueError, TypeError):
                pass
    
    # 방법 3: URL 파라미터에서 찾기
    parsed = urlparse(current_url)
    query_params = parse_qs(parsed.query)
    page_param_names = ['fetchStart', 'pageIndex', 'page', 'p', 'currentPage']
    for param_name in page_param_names:
        if param_name in query_params:
            try:
                current_page = int(query_params[param_name][0])
                break
            except (ValueError, IndexError):
                pass
    
    next_page = current_page + 1
    
    # 1. "다음" 버튼/링크 찾기 (JavaScript 함수 파싱 포함)
    next_link = None
    
    # 강남구청: fa-angle-right 아이콘을 가진 링크 찾기
    if '강남구청' in office or 'gangnam.go.kr' in current_url:
        # pagination ul 안에서 다음 버튼 찾기
        pagination_ul = soup.find('ul', class_='pagination')
        if pagination_ul:
            # fa-angle-right 아이콘을 가진 링크 찾기
            angle_right_links = pagination_ul.find_all('a', href=True)
            for link in angle_right_links:
                icon = link.find('i', class_=lambda x: x and 'angle-right' in str(x))
                if icon:
                    onclick = link.get('onclick', '')
                    if onclick and 'selectPage_func' in onclick:
                        # selectPage_func(페이지번호) 추출
                        match = re.search(r'selectPage_func\((\d+)\)', onclick)
                        if match:
                            target_page = int(match.group(1))
                            # URL 파라미터에 page 추가
                            new_params = query_params.copy()
                            new_params['page'] = [str(target_page)]
                            new_query = urlencode(new_params, doseq=True)
                            new_url = urlunparse(parsed._replace(query=new_query))
                            return new_url
    
    # 클래스로 찾기 (btn-next 등)
    next_li = soup.find('li', class_=lambda x: x and ('btn-next' in str(x).lower() or 'next' in str(x).lower()))
    if next_li:
        next_link = next_li.find('a')
    
    if not next_link:
        # 텍스트로 찾기
        next_link = soup.find('a', string=re.compile(r'다음|next', re.IGNORECASE))
    
    if not next_link:
        # aria-label으로 찾기
        next_link = soup.find('a', attrs={'aria-label': re.compile(r'다음|next', re.IGNORECASE)})
    
    if next_link:
        href = next_link.get('href', '')
        onclick = next_link.get('onclick', '')
        
        # 강남구청: selectPage_func 파싱
        if onclick and 'selectPage_func' in onclick:
            match = re.search(r'selectPage_func\((\d+)\)', onclick)
            if match:
                target_page = int(match.group(1))
                new_params = query_params.copy()
                new_params['page'] = [str(target_page)]
                new_query = urlencode(new_params, doseq=True)
                new_url = urlunparse(parsed._replace(query=new_query))
                return new_url
        
        # JavaScript 함수 파싱 (예: javascript:fnPagingMove(3); 또는 javascript:fnPreNxtPageMove('next');)
        if href.startswith('javascript:'):
            # fnPagingMove(page_number) 형태
            match = re.search(r'fnPagingMove\((\d+)\)', href)
            if match:
                target_page = int(match.group(1))
                # fetchStart 파라미터로 URL 생성
                new_params = query_params.copy()
                new_params['fetchStart'] = [str(target_page)]
                new_query = urlencode(new_params, doseq=True)
                new_url = urlunparse(parsed._replace(query=new_query))
                return new_url
            
            # fnPreNxtPageMove('next') 형태 - 다음 페이지로
            if 'fnPreNxtPageMove' in href and 'next' in href.lower():
                new_params = query_params.copy()
                new_params['fetchStart'] = [str(next_page)]
                new_query = urlencode(new_params, doseq=True)
                new_url = urlunparse(parsed._replace(query=new_query))
                return new_url
        else:
            # 일반 href인 경우
            if href:
                return urljoin(current_url, href)
    
    # 2. 다음 페이지 번호 링크 찾기 (예: 현재가 2페이지면 3페이지 링크 찾기)
    next_page_link = soup.find('a', string=re.compile(rf'^{next_page}$'))
    if not next_page_link:
        # data-page 속성으로 찾기
        next_page_link = soup.find('a', attrs={'data-page': str(next_page)})
    
    # 강남구청: selectPage_func을 사용하는 페이지 번호 링크 찾기
    if not next_page_link and ('강남구청' in office or 'gangnam.go.kr' in current_url):
        pagination_ul = soup.find('ul', class_='pagination')
        if pagination_ul:
            all_links = pagination_ul.find_all('a', href=True)
            for link in all_links:
                onclick = link.get('onclick', '')
                if onclick and 'selectPage_func' in onclick:
                    match = re.search(r'selectPage_func\((\d+)\)', onclick)
                    if match:
                        link_page = int(match.group(1))
                        if link_page == next_page:
                            next_page_link = link
                            break
    
    if next_page_link:
        href = next_page_link.get('href', '')
        onclick = next_page_link.get('onclick', '')
        
        # 강남구청: selectPage_func 파싱
        if onclick and 'selectPage_func' in onclick:
            match = re.search(r'selectPage_func\((\d+)\)', onclick)
            if match:
                target_page = int(match.group(1))
                new_params = query_params.copy()
                new_params['page'] = [str(target_page)]
                new_query = urlencode(new_params, doseq=True)
                new_url = urlunparse(parsed._replace(query=new_query))
                return new_url
        
        if href.startswith('javascript:'):
            # JavaScript 함수 파싱
            match = re.search(r'fnPagingMove\((\d+)\)', href)
            if match:
                target_page = int(match.group(1))
                new_params = query_params.copy()
                new_params['fetchStart'] = [str(target_page)]
                new_query = urlencode(new_params, doseq=True)
                new_url = urlunparse(parsed._replace(query=new_query))
                return new_url
        elif href:
            return urljoin(current_url, href)
    
    # 3. URL 파라미터 기반 페이지네이션 (fallback)
    # fetchStart가 있으면 다음 페이지로 업데이트
    if 'fetchStart' in query_params or any(p in query_params for p in ['pageIndex', 'page', 'p', 'currentPage']):
        for param_name in page_param_names:
            if param_name in query_params or param_name == 'fetchStart':
                new_params = query_params.copy()
                new_params[param_name] = [str(next_page)]
                new_query = urlencode(new_params, doseq=True)
                new_url = urlunparse(parsed._replace(query=new_query))
                return new_url
    
    return None

def extract_from_page(office: str, url: str, selectors: List[str], max_items: int = None) -> List[Dict[str, str]]:
    """
    Fetches a page and extracts content from its table using selectors.
    페이지네이션을 처리하여 max_items만큼 수집합니다.

    Args:
        office (str): Office name.
        url (str): Page URL.
        selectors (List[str]): List of CSS selectors to try for the table.
        max_items (int): Maximum number of items to extract per office (default: MAX_ITEMS_PER_OFFICE from config).

    Returns:
        List of extracted entries, each with 'office', 'title', 'date', 'url'
    """
    # max_items가 지정되지 않으면 config에서 가져옴
    if max_items is None:
        max_items = MAX_ITEMS_PER_OFFICE
    
    logger.info(f"Processing {office}: {url}")

    all_rows = []
    current_url = url
    page_num = 1
    max_pages = 5  # 최대 5페이지까지 시도 (무한 루프 방지)

    try:
        while len(all_rows) < max_items and page_num <= max_pages:
            headers = {'User-Agent': USER_AGENT}
            response = requests.get(current_url, headers=headers, timeout=15, verify=certifi.where())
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
                    if page_num == 1:
                        logger.warning(f"No table found for {office} using selectors: {selectors}")
                    break  # 첫 페이지가 아니면 루프 종료

                rows = extract_content_from_table(table)
            
            if not rows:
                logger.info(f"No more items found on page {page_num} for {office}")
                break
            
            # Make URLs absolute
            for row in rows:
                row['url'] = urljoin(current_url, row['url'])
                row['office'] = office
            
            all_rows.extend(rows)
            logger.info(f"Extracted {len(rows)} items from {office} page {page_num} (total: {len(all_rows)}/{max_items})")
            
            # 충분한 아이템을 수집했으면 종료
            if len(all_rows) >= max_items:
                break
            
            # 다음 페이지 URL 찾기
            next_url = find_next_page_url(soup, current_url, office)
            if not next_url or next_url == current_url:
                logger.info(f"No next page found for {office}")
                break
            
            current_url = next_url
            page_num += 1
        
        # Limit the number of items (take first N items)
        if len(all_rows) > max_items:
            all_rows = all_rows[:max_items]
            logger.info(f"Limited to {max_items} items from {office} (total: {len(all_rows)} items found across {page_num} pages)")

        logger.info(f"Extracted {len(all_rows)} items from {office} (from {page_num} page(s))")
        return all_rows

    except requests.exceptions.RequestException as e:
        logger.error(f"Error fetching {current_url}: {e}")
        return all_rows  # 지금까지 수집한 것이라도 반환
    except Exception as e:
        logger.error(f"Unexpected error processing {current_url}: {e}")
        return all_rows  # 지금까지 수집한 것이라도 반환

def main():
    input_file = 'data/table_analysis_results.json'
    output_file = 'data/extracted_contents.json'
    # 각 지자체당 최대 추출 개수 (config.py에서 설정)

    try:
        with open(input_file, 'r', encoding='utf-8') as f:
            data = json.load(f)

        # 모든 지자체 처리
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
