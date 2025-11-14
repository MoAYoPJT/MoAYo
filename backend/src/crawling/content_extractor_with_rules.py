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

# 백엔드 내부 경로 설정
script_dir = Path(__file__).parent.resolve()  # backend/src/crawling
backend_root = script_dir.parent.parent.resolve()  # backend
project_root = backend_root.parent.resolve()  # 프로젝트 루트 (백엔드 외부)

# config 모듈 import (같은 폴더에서)
from .config import MAX_ITEMS_PER_OFFICE

# crawl_rule_parser import (같은 폴더에서)
from .crawl_rule_parser import CrawlRuleParser

# DB에서 크롤링 규칙 가져오기 (독립 스크립트용)
# FastAPI에서는 service.py의 run_crawling_test()에서 CrawlingSite를 직접 조회
try:
    import asyncio
    from sqlalchemy import select
    from sqlalchemy.ext.asyncio import AsyncSession
    from src.database import get_db
    from src.admin.models import SourceSite

    DB_AVAILABLE = True
except ImportError:
    DB_AVAILABLE = False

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


async def _get_crawl_rule_from_db_standalone(site_name: str) -> Optional[Dict]:
    """
    DB에서 크롤링 규칙 가져오기 (독립 스크립트용)
    FastAPI에서는 service.py의 run_crawling_test()에서 CrawlingSite를 직접 조회합니다.
    """
    if not DB_AVAILABLE:
        return None

    try:
        # get_db()를 제너레이터로 사용
        async for session in get_db():
            # SourceSite와 CrawlingSite에서 크롤링 규칙 조회
            stmt = select(SourceSite).where(
                SourceSite.name == site_name
            ).limit(1)

            result = await session.execute(stmt)
            source_site = result.scalar_one_or_none()

            if source_site:
                # crawl_rule_json이 SourceSite에 직접 있는지 확인
                # 없으면 CrawlingSite에서 가져오기
                crawl_rule_json = None
                is_active = True

                # SourceSite에 crawl_rule_json 속성이 있는지 확인
                if hasattr(source_site, 'crawl_rule_json'):
                    crawl_rule_json = source_site.crawl_rule_json
                    is_active = getattr(source_site, 'is_active', True)
                else:
                    # CrawlingSite에서 가져오기
                    from src.admin.models import CrawlingSite
                    stmt_crawl = select(CrawlingSite).where(
                        CrawlingSite.site_id == source_site.id,
                        CrawlingSite.is_active == True
                    ).limit(1)
                    result_crawl = await session.execute(stmt_crawl)
                    crawling_site = result_crawl.scalar_one_or_none()
                    if crawling_site:
                        crawl_rule_json = crawling_site.crawl_rule_json
                        is_active = crawling_site.is_active

                if crawl_rule_json:
                    return {
                        'id': source_site.id,
                        'name': source_site.name,
                        'base_url': source_site.base_url,
                        'crawl_rule_json': crawl_rule_json,
                        'is_active': is_active
                    }
            break  # 제너레이터에서 하나의 세션만 사용
    except Exception as e:
        logger.error(f"DB에서 크롤링 규칙 조회 실패 ({site_name}): {e}")

    return None


def get_crawl_rule_from_json(site_name: str) -> Optional[Dict]:
    """JSON 파일에서 크롤링 규칙 가져오기 (기본 사용)"""
    # rules 폴더 경로 (backend/src/crawling/rules)
    rules_dir = script_dir / 'rules'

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
            json_path = rules_dir / json_file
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
    json_path = rules_dir / json_file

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
        try:
            # 비동기 함수를 동기적으로 실행 (독립 스크립트용)
            rule = asyncio.run(_get_crawl_rule_from_db_standalone(site_name))
            if rule:
                return rule
        except Exception as e:
            logger.warning(f"DB에서 크롤링 규칙 조회 실패, JSON 파일로 대체: {e}")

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
        seen_urls = set()  # 중복 URL 체크용
        total_duplicates = 0  # 전체 중복 개수
        pagination_issues = []  # 페이지네이션 이슈 기록

        while len(all_rows) < max_items and page_num <= max_pages:
            headers = {'User-Agent': USER_AGENT}
            logger.info(f"[{office}] 페이지 {page_num} 크롤링 시작: {current_url}")
            response = requests.get(current_url, headers=headers, timeout=15, verify=certifi.where())
            response.raise_for_status()

            # 실제 응답 URL 확인 (리다이렉트된 경우)
            actual_url = response.url
            if actual_url != current_url:
                logger.warning(f"[{office}] ⚠️ URL 리다이렉트 발생: {current_url} -> {actual_url}")
                current_url = actual_url  # 리다이렉트된 URL로 업데이트

            soup = BeautifulSoup(response.content, 'lxml')

            # 규칙을 사용하여 항목 추출
            rows = rule_parser.extract_list_items(soup, current_url)

            if not rows:
                logger.info(f"[{office}] 페이지 {page_num}에서 항목을 찾을 수 없습니다")
                break

            # 추출된 항목의 URL 목록 로깅 (처음 3개만)
            if page_num <= 2:
                sample_urls = [row.get('url', '')[:60] for row in rows[:3]]
                logger.info(f"[{office}] 페이지 {page_num}에서 추출된 항목 URL 샘플: {sample_urls}")

            # office 추가 및 URL 절대화, 중복 제거
            unique_rows = []
            page_duplicates = 0
            for row in rows:
                row['office'] = office
                if row['url'] and not row['url'].startswith('http'):
                    row['url'] = urljoin(current_url, row['url'])

                # URL 중복 체크
                url_key = row.get('url', '')
                if url_key and url_key not in seen_urls:
                    seen_urls.add(url_key)
                    unique_rows.append(row)
                elif url_key:
                    page_duplicates += 1
                    total_duplicates += 1
                    if page_duplicates <= 3:  # 처음 3개 중복만 로깅
                        logger.warning(f"[{office}] ⚠️ 중복 URL 발견 (페이지 {page_num}): {url_key[:80]}...")

            if not unique_rows:
                logger.warning(f"[{office}] 페이지 {page_num}의 모든 항목이 중복입니다 (중복: {page_duplicates}개). 페이지네이션 중단")
                pagination_issues.append(f"페이지 {page_num}: 모든 항목 중복 ({page_duplicates}개)")
                break

            # 필요한 만큼만 추가 (max_items를 초과하지 않도록)
            remaining = max_items - len(all_rows)
            if remaining > 0:
                rows_to_add = unique_rows[:remaining]
                all_rows.extend(rows_to_add)
                logger.info(f"[{office}] 페이지 {page_num}: {len(rows_to_add)}개 고유 항목 추출 (전체: {len(all_rows)}/{max_items}, 페이지 항목: {len(rows)}개, 중복: {page_duplicates}개)")
            else:
                logger.info(f"[{office}] 이미 {len(all_rows)}개 항목을 수집했으므로 페이지 {page_num} 건너뜀")

            # 충분한 아이템을 수집했으면 종료
            if len(all_rows) >= max_items:
                logger.info(f"[{office}] 최대 항목 수({max_items})에 도달하여 페이지네이션 중단")
                break

            # 다음 페이지 URL 찾기
            next_url = rule_parser.find_next_page_url(soup, current_url, office)
            if not next_url:
                logger.warning(f"[{office}] 페이지 {page_num}에서 다음 페이지를 찾을 수 없습니다 (URL: {current_url[:80]}...)")
                pagination_issues.append(f"페이지 {page_num}: 다음 페이지를 찾을 수 없음")
                break

            if next_url == current_url:
                logger.warning(f"[{office}] ⚠️ 페이지네이션 이슈: 다음 페이지 URL이 현재 페이지와 동일합니다 (페이지 {page_num}, URL: {current_url[:80]}...)")
                pagination_issues.append(f"페이지 {page_num}: 다음 페이지 URL이 현재와 동일 (페이지네이션 실패)")
                break

            logger.info(f"[{office}] 다음 페이지로 이동: {page_num} -> {page_num + 1}")
            logger.info(f"[{office}] 현재 URL: {current_url}")
            logger.info(f"[{office}] 다음 URL: {next_url}")
            current_url = next_url
            page_num += 1

        # 최종 요약 로그
        if total_duplicates > 0:
            logger.warning(f"[{office}] ⚠️ 중복 URL 발견: 총 {total_duplicates}개 중복 (고유 URL: {len(seen_urls)}개, 추출 항목: {len(all_rows)}개)")

        if pagination_issues:
            logger.warning(f"[{office}] ⚠️ 페이지네이션 이슈 발생: {', '.join(pagination_issues)}")

        logger.info(f"[{office}] 크롤링 완료: {len(all_rows)}개 항목 추출 (페이지 {page_num}개, 고유 URL {len(seen_urls)}개, 중복 {total_duplicates}개)")
        return all_rows

    except requests.exceptions.RequestException as e:
        logger.error(f"Error fetching {current_url}: {e}")
        return all_rows
    except Exception as e:
        logger.error(f"Unexpected error processing {current_url}: {e}")
        return all_rows


def main():
    """메인 실행 함수"""
    # data 폴더 경로
    data_dir = script_dir / 'data'
    input_file = str(data_dir / 'local_sites.csv')
    output_file = str(data_dir / 'extracted_contents.json')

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

