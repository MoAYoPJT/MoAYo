#!/usr/bin/env python3
"""
JSON 크롤링 규칙을 사용하여 목록 페이지에서 제목, 날짜, URL 추출
"""

import json
import os
import sys
import logging
from typing import Optional, List, Dict
from pathlib import Path
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin
import certifi

# 프로젝트 경로 설정
script_dir = Path(__file__).parent.resolve()
project_root = script_dir.parent.resolve()
src_path = project_root / 'src'
if str(src_path) not in sys.path:
    sys.path.insert(0, str(src_path))

# 같은 폴더의 모듈도 import 가능하도록
crawl_rule_path = str(script_dir)
if crawl_rule_path not in sys.path:
    sys.path.insert(0, crawl_rule_path)

# config 모듈 import (src 폴더에서)
import importlib.util
config_spec = importlib.util.spec_from_file_location("config", src_path / "config.py")
config_module = importlib.util.module_from_spec(config_spec)
config_spec.loader.exec_module(config_module)
MAX_ITEMS_PER_OFFICE = config_module.MAX_ITEMS_PER_OFFICE

from crawl_rule_parser import CrawlRuleParser

# DB에서 크롤링 규칙 가져오기 (확장 가능하도록 유지)
try:
    import psycopg2
    import psycopg2.extras
    from dotenv import load_dotenv
    
    # script_dir와 project_root는 이미 위에서 정의됨
    env_file = project_root / '.env'
    
    if env_file.exists():
        load_dotenv(env_file)
    
    # DB 연결 설정
    raw_host = os.environ.get("POSTGRES_HOST") or os.environ.get("DB_HOST", "localhost")
    db_host = "localhost" if raw_host == "postgres" else raw_host
    
    DB_CONFIG = {
        "host": db_host,
        "port": int(os.environ.get("POSTGRES_PORT") or os.environ.get("DB_PORT", "5432")),
        "user": os.environ.get("POSTGRES_USER") or os.environ.get("DB_USER", "karrot"),
        "password": os.environ.get("POSTGRES_PASSWORD") or os.environ.get("DB_PASSWORD", "karrot"),
        "database": os.environ.get("POSTGRES_NAME") or os.environ.get("POSTGRES_DB") or os.environ.get("DB_NAME", "karrot_app")
    }
    
    DB_AVAILABLE = True
except ImportError:
    DB_AVAILABLE = False
    DB_CONFIG = None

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


def get_crawl_rule_from_db(site_name: str) -> Optional[Dict]:
    """DB에서 크롤링 규칙 가져오기 (확장 가능하도록 유지)"""
    if not DB_AVAILABLE:
        return None
    
    try:
        conn = psycopg2.connect(**DB_CONFIG)
        with conn.cursor(cursor_factory=psycopg2.extras.RealDictCursor) as cursor:
            query = """
                SELECT id, name, base_url, crawl_rule_json, is_active
                FROM source_sites
                WHERE name = %s AND is_active = TRUE
                LIMIT 1
            """
            cursor.execute(query, (site_name,))
            result = cursor.fetchone()
            
            if result and result['crawl_rule_json']:
                return {
                    'id': result['id'],
                    'name': result['name'],
                    'base_url': result['base_url'],
                    'crawl_rule_json': result['crawl_rule_json'],
                    'is_active': result['is_active']
                }
        conn.close()
    except Exception as e:
        logger.error(f"DB에서 크롤링 규칙 조회 실패 ({site_name}): {e}")
    
    return None


def get_crawl_rule_from_json(site_name: str) -> Optional[Dict]:
    """JSON 파일에서 크롤링 규칙 가져오기 (기본 사용)"""
    # script_dir는 이미 모듈 레벨에서 정의됨
    
    # 사이트 이름에 따라 JSON 파일 매핑
    site_to_file = {
        '성동구청': 'crawl_rule_seongdong_example.json',
        '서울시청': 'crawl_rule_seoul_example.json',
        '서울특별시청': 'crawl_rule_seoul_example.json',
        '강남구청': 'crawl_rule_gangnam_example.json',
    }
    
    # 부분 매칭도 시도 (예: "서울특별시청" -> "서울시청" 규칙 사용)
    for key in site_to_file.keys():
        if key in site_name or site_name in key:
            json_file = site_to_file[key]
            json_path = script_dir / json_file
            if json_path.exists():
                try:
                    with open(json_path, 'r', encoding='utf-8') as f:
                        crawl_rule_json = json.load(f)
                    return {
                        'name': site_name,
                        'crawl_rule_json': crawl_rule_json
                    }
                except Exception as e:
                    logger.error(f"JSON 파일 읽기 실패 ({json_path}): {e}")
                    break
    
    # 기본 예시 파일
    json_file = site_to_file.get(site_name, 'crawl_rule_example.json')
    json_path = script_dir / json_file
    
    if not json_path.exists():
        logger.warning(f"JSON 파일을 찾을 수 없습니다: {json_path}")
        return None
    
    try:
        with open(json_path, 'r', encoding='utf-8') as f:
            crawl_rule_json = json.load(f)
        
        return {
            'name': site_name,
            'crawl_rule_json': crawl_rule_json
        }
    except Exception as e:
        logger.error(f"JSON 파일 읽기 실패 ({json_path}): {e}")
        return None


def get_crawl_rule(site_name: str, use_db: bool = False) -> Optional[Dict]:
    """
    크롤링 규칙 가져오기 (JSON 파일 우선, DB는 옵션)
    
    Args:
        site_name: 사이트 이름
        use_db: True면 DB에서 가져오기 시도, False면 JSON 파일만 사용 (기본값: False)
    
    Returns:
        크롤링 규칙 딕셔너리 또는 None
    """
    # DB 사용 옵션이 있고 DB가 사용 가능하면 DB에서 먼저 시도
    if use_db and DB_AVAILABLE:
        rule = get_crawl_rule_from_db(site_name)
        if rule:
            return rule
    
    # JSON 파일에서 가져오기 (기본)
    return get_crawl_rule_from_json(site_name)


def extract_from_page_with_rule(office: str, url: str, rule_parser: CrawlRuleParser, max_items: int = None) -> List[Dict[str, str]]:
    """
    JSON 규칙을 사용하여 페이지에서 항목 추출
    
    Args:
        office: 사이트 이름
        url: 페이지 URL
        rule_parser: CrawlRuleParser 인스턴스
        max_items: 최대 추출 개수
        
    Returns:
        추출된 항목 리스트
    """
    if max_items is None:
        max_items = MAX_ITEMS_PER_OFFICE
    
    logger.info(f"Processing {office}: {url}")
    
    all_rows = []
    current_url = url
    page_num = 1
    list_rule = rule_parser.get_list_rule()
    pagination = list_rule.get('pagination', {})
    max_pages = pagination.get('max_pages', 5) or 5
    
    try:
        while len(all_rows) < max_items and page_num <= max_pages:
            headers = {'User-Agent': USER_AGENT}
            response = requests.get(current_url, headers=headers, timeout=15, verify=certifi.where())
            response.raise_for_status()
            
            soup = BeautifulSoup(response.content, 'lxml')
            
            # 규칙을 사용하여 항목 추출
            rows = rule_parser.extract_list_items(soup, current_url)
            
            if not rows:
                logger.info(f"No more items found on page {page_num} for {office}")
                break
            
            # office 추가 및 URL 절대화
            for row in rows:
                row['office'] = office
                if row['url'] and not row['url'].startswith('http'):
                    row['url'] = urljoin(current_url, row['url'])
            
            # 필요한 만큼만 추가 (max_items를 초과하지 않도록)
            remaining = max_items - len(all_rows)
            if remaining > 0:
                rows_to_add = rows[:remaining]
                all_rows.extend(rows_to_add)
                logger.info(f"Extracted {len(rows_to_add)} items from {office} page {page_num} (total: {len(all_rows)}/{max_items}, page had {len(rows)} items)")
            else:
                logger.info(f"Already have {len(all_rows)} items, skipping page {page_num} for {office}")
            
            # 충분한 아이템을 수집했으면 종료
            if len(all_rows) >= max_items:
                logger.info(f"Reached max_items ({max_items}) for {office}, stopping pagination")
                break
            
            # 다음 페이지 URL 찾기
            next_url = rule_parser.find_next_page_url(soup, current_url, office)
            if not next_url or next_url == current_url:
                logger.info(f"No next page found for {office}")
                break
            
            current_url = next_url
            page_num += 1
        
        logger.info(f"Extracted {len(all_rows)} items from {office} (from {page_num} page(s))")
        return all_rows
    
    except requests.exceptions.RequestException as e:
        logger.error(f"Error fetching {current_url}: {e}")
        return all_rows
    except Exception as e:
        logger.error(f"Unexpected error processing {current_url}: {e}")
        return all_rows


def main():
    """메인 실행 함수"""
    # project_root를 사용하여 절대 경로로 변환
    input_file = str(project_root / 'data' / 'local_sites.csv')
    output_file = str(project_root / 'data' / 'extracted_contents.json')
    
    sites = []
    
    # CSV 파일에서 사이트 목록 읽기
    try:
        import csv
        with open(input_file, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                # CSV 컬럼명: '기관명', '공지사항'
                site_name = row.get('기관명', '').strip() or row.get('office', '').strip()
                site_url = row.get('공지사항', '').strip() or row.get('url', '').strip()
                
                if site_name and site_url:
                    logger.debug(f"사이트 처리 중: {site_name} - {site_url}")
                    # 크롤링 규칙 가져오기 (JSON 파일 우선, use_db=False로 설정하면 JSON만 사용)
                    site_info = get_crawl_rule(site_name, use_db=False)
                    if site_info and site_info['crawl_rule_json']:
                        sites.append({
                            'name': site_name,
                            'base_url': site_url,
                            'crawl_rule_json': site_info['crawl_rule_json']
                        })
                        logger.info(f"크롤링 규칙 로드 성공: {site_name}")
                    else:
                        logger.warning(f"크롤링 규칙을 찾을 수 없습니다: {site_name}")
                else:
                    logger.debug(f"사이트 정보 불완전: name={site_name}, url={site_url}")
    except FileNotFoundError:
        logger.error(f"File {input_file} not found.")
        sys.exit(1)
    
    if not sites:
        logger.error("크롤링할 사이트가 없습니다.")
        sys.exit(1)
    
    logger.info(f"총 {len(sites)}개 사이트 크롤링 시작")
    
    all_extracted = []
    
    # 각 사이트 처리
    for site in sites:
        office = site['name']
        base_url = site['base_url']
        crawl_rule_json = site['crawl_rule_json']
        
        # 목록 페이지 URL 구성 (base_url 사용)
        list_url = base_url
        
        # CrawlRuleParser 생성
        rule_parser = CrawlRuleParser(crawl_rule_json)
        
        # 규칙 적용 여부 확인
        if not rule_parser.should_apply_rule(office, list_url):
            logger.info(f"규칙 적용 제외: {office}")
            continue
        
        # 항목 추출
        extracted = extract_from_page_with_rule(office, list_url, rule_parser, max_items=MAX_ITEMS_PER_OFFICE)
        all_extracted.extend(extracted)
    
    # 결과 저장
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(all_extracted, f, ensure_ascii=False, indent=4)
    
    logger.info(f"Extraction complete. Extracted {len(all_extracted)} items to {output_file}")
    logger.info(f"(Each office limited to {MAX_ITEMS_PER_OFFICE} items)")


if __name__ == "__main__":
    main()

