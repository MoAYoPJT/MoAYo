#!/usr/bin/env python3
"""
JSON 크롤링 규칙을 사용하여 상세 페이지에서 본문, 첨부파일, 이미지 추출
"""

import json
import os
import sys
import logging
import time
from typing import Optional, List, Dict
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor, as_completed
from tqdm import tqdm
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin
import certifi
import re
from urllib.parse import urlparse, parse_qs, unquote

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
MAX_WORKERS = config_module.MAX_WORKERS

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

# DOWNLOAD_DIR은 main() 함수에서 project_root 기준으로 설정

# 첨부파일 확장자
ATTACHMENT_EXTENSIONS = [
    '.pdf', '.hwp', '.hwpx', '.zip', '.7z', '.rar',
    '.doc', '.docx', '.ppt', '.pptx', '.xls', '.xlsx',
    '.jpg', '.jpeg', '.png', '.gif', '.bmp', '.txt'
]


def sanitize_filename(filename):
    """Remove invalid characters from a filename."""
    return re.sub(r'[\\/*?:"<>|]', "", filename)


def decode_filename_safe(encoded_name: str) -> str:
    """
    파일명 인코딩 문제를 안전하게 해결하는 함수
    여러 인코딩을 시도하고 이중 인코딩 문제도 복구
    
    Args:
        encoded_name: 인코딩된 파일명 문자열
        
    Returns:
        디코딩된 파일명
    """
    if not encoded_name:
        return encoded_name
    
    # 바이트 문자열인 경우 자동 디코딩
    if isinstance(encoded_name, bytes):
        try:
            encoded_name = encoded_name.decode('utf-8')
        except UnicodeDecodeError:
            try:
                encoded_name = encoded_name.decode('euc-kr')
            except UnicodeDecodeError:
                encoded_name = encoded_name.decode('cp949', errors='ignore')
    
    # 바이트 표현이 문자열에 포함된 경우 복구
    if '\\x' in encoded_name or '\\u' in encoded_name:
        try:
            encoded_name = encoded_name.encode('latin-1').decode('unicode_escape')
        except (UnicodeEncodeError, UnicodeDecodeError):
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


def download_attachment(file_url: str, office: str, download_dir: str, overwrite: bool = True) -> Optional[Dict[str, str]]:
    """
    첨부파일 다운로드
    
    Args:
        file_url: 파일 URL
        office: 사이트 이름
        download_dir: 다운로드 디렉토리 경로
        overwrite: True면 기존 파일 덮어쓰기, False면 새 파일명 생성 (기본값: True)
    
    Returns:
        다운로드 정보 딕셔너리 또는 None
    """
    try:
        if file_url.startswith('javascript:'):
            logger.warning(f"Skipping JavaScript link in download: {file_url}")
            return None
        
        logger.info(f"Downloading attachment: {file_url}")
        headers = {'User-Agent': USER_AGENT}
        
        response = requests.get(file_url, headers=headers, timeout=(10, 30), stream=True, verify=certifi.where())
        response.raise_for_status()
        
        # 파일명 추출
        filename = None
        
        # 1. Content-Disposition 헤더에서 추출
        if 'Content-Disposition' in response.headers:
            disposition = response.headers['Content-Disposition']
            fn_matches = re.findall(r'filename\*?=(?:UTF-8\'\')?([^;]+)', disposition, re.IGNORECASE)
            if fn_matches:
                raw_filename = fn_matches[0].strip('"\'')
                filename = decode_filename_safe(raw_filename)
                logger.debug(f"Filename from Content-Disposition: {filename}")
        
        # 2. URL 쿼리 파라미터에서 추출
        if not filename:
            parsed_url = urlparse(file_url)
            query_params = parse_qs(parsed_url.query)
            for key in ['streFileNm', 'filename', 'fileName', 'file']:
                if key in query_params:
                    raw_filename = query_params[key][0]
                    filename = decode_filename_safe(raw_filename)
                    logger.debug(f"Filename from query param '{key}': {filename}")
                    break
        
        # 3. URL 경로에서 추출
        if not filename:
            parsed_url = urlparse(file_url)
            filename_from_path = os.path.basename(parsed_url.path)
            if any(filename_from_path.lower().endswith(ext) for ext in ATTACHMENT_EXTENSIONS):
                filename = decode_filename_safe(filename_from_path)
                logger.debug(f"Filename from URL path: {filename}")
        
        # 4. Fallback
        if not filename:
            filename = f"download_{int(time.time())}"
        
        # HTML 페이지 체크
        is_html = 'text/html' in response.headers.get('Content-Type', '')
        has_valid_extension = any(filename.lower().endswith(ext) for ext in ATTACHMENT_EXTENSIONS)
        
        if is_html and not has_valid_extension:
            logger.warning(f"Skipping download for {file_url} as it appears to be an HTML page.")
            response.close()
            return None
        
        # 파일명 정리
        original_filename = filename
        sanitized_filename_base = sanitize_filename(f"{office}_{original_filename}")
        local_path = os.path.join(download_dir, sanitized_filename_base)
        
        # 덮어쓰기 옵션 처리
        if not overwrite:
            # 파일명 충돌 시 새 파일명 생성
            counter = 1
            base, ext = os.path.splitext(local_path)
            while os.path.exists(local_path):
                local_path = f"{base}_{counter}{ext}"
                counter += 1
        # overwrite=True면 기존 파일이 있어도 그대로 덮어쓰기
        
        # 다운로드 디렉토리 생성
        os.makedirs(download_dir, exist_ok=True)
        
        # 파일 다운로드
        with open(local_path, 'wb') as f:
            for chunk in response.iter_content(chunk_size=8192):
                f.write(chunk)
        
        logger.info(f"Saved attachment to {local_path}")
        
        return {
            "filename": original_filename,
            "file_url": file_url,
            "local_path": local_path
        }
    
    except requests.exceptions.RequestException as e:
        logger.error(f"Failed to download {file_url}: {e}")
        return None
    except Exception as e:
        logger.error(f"Unexpected error in download_attachment for {file_url}: {e}")
        return None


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


def extract_content_with_rule(url: str, office: str, rule_parser: CrawlRuleParser) -> Dict:
    """
    JSON 규칙을 사용하여 상세 페이지에서 콘텐츠 추출
    
    Args:
        url: 상세 페이지 URL
        office: 사이트 이름
        rule_parser: CrawlRuleParser 인스턴스
        
    Returns:
        추출된 콘텐츠 딕셔너리
    """
    try:
        headers = {'User-Agent': USER_AGENT}
        response = requests.get(url, headers=headers, timeout=15, verify=certifi.where())
        response.raise_for_status()
        
        soup = BeautifulSoup(response.content, 'lxml')
        
        # 본문 컨테이너 추출
        content_container = rule_parser.extract_content_container(soup)
        if not content_container:
            logger.warning(f"본문 컨테이너를 찾을 수 없습니다: {url}")
            return {
                'url': url,
                'office': office,
                'title': None,
                'date': None,
                'posted_at': None,
                'text_content': None,
                'content': None,
                'html_content': None,
                'attachments': [],
                'images': [],
                'thumbnail_url': None,
                'summary': None,
                'extraction_status': 'failed'
            }
        
        # 제목 추출
        title = rule_parser.extract_title(soup)
        
        # 작성일 추출
        posted_at = rule_parser.extract_posted_at(soup)
        
        # 본문 추출
        text_content, html_content = rule_parser.extract_content(content_container)
        
        # 첨부파일 추출 (URL만)
        attachment_urls = rule_parser.extract_attachments(soup, url)
        
        # 첨부파일 다운로드 (옵션)
        attachments = []
        # 기본값: True (다운로드 실행)
        download_attachments = os.environ.get('DOWNLOAD_ATTACHMENTS', 'true').lower() == 'true'
        # 기본값: True (덮어쓰기)
        overwrite_attachments = os.environ.get('ATTACHMENT_OVERWRITE', 'true').lower() == 'true'
        
        # 다운로드 디렉토리 설정
        download_dir = str(project_root / 'data' / 'downloads')
        
        for attachment_info in attachment_urls:
            if download_attachments:
                # 다운로드 실행
                download_result = download_attachment(
                    attachment_info['url'], 
                    office,
                    download_dir,
                    overwrite=overwrite_attachments
                )
                if download_result:
                    attachments.append({
                        **attachment_info,
                        **download_result
                    })
                else:
                    # 다운로드 실패해도 URL은 저장
                    attachments.append(attachment_info)
            else:
                # 다운로드하지 않고 URL만 저장
                attachments.append(attachment_info)
        
        # 이미지 추출
        images = rule_parser.extract_images(soup, url)
        
        # 특수 처리: iframe 제거
        detail_rule = rule_parser.get_detail_rule()
        special_handling = detail_rule.get('special_handling', {})
        if special_handling.get('remove_iframes', True) and html_content:
            html_soup = BeautifulSoup(html_content, 'lxml')
            for iframe in html_soup.find_all('iframe'):
                iframe.decompose()
            html_content = str(html_soup)
        
        # iframe src를 절대 URL로 변환
        if special_handling.get('iframe_absolute_url', False) and html_content:
            html_soup = BeautifulSoup(html_content, 'lxml')
            for iframe in html_soup.find_all('iframe'):
                iframe_src = iframe.get('src', '')
                if iframe_src and not iframe_src.startswith('http'):
                    absolute_url = urljoin(url, iframe_src)
                    iframe['src'] = absolute_url
            html_content = str(html_soup)
        
        # thumbnail_url 추출 (html_content에서 첫 번째 img 태그의 src)
        thumbnail_url = None
        if html_content:
            try:
                html_soup = BeautifulSoup(html_content, 'lxml')
                first_img = html_soup.find('img')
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
        
        # summary 생성 (text_content에서 개행 문자 제거하고 200자 제한)
        summary = None
        if text_content:
            # 개행 문자를 모두 공백으로 대체 (\n, \r\n, \r 등)
            summary = re.sub(r'[\r\n]+', ' ', text_content)
            # 연속된 공백을 하나로 정리
            summary = re.sub(r'\s+', ' ', summary).strip()
            # 200자 제한
            if len(summary) > 200:
                summary = summary[:200]
                logger.debug(f"Summary 200자 제한 적용: {len(summary)}자")
        
        # summary가 비어있으면 제목 사용
        if not summary or len(summary.strip()) == 0:
            summary = title or ''
            if summary:
                logger.debug(f"Summary가 비어있어 제목 사용: {summary[:50]}...")
        
        # extraction_status 결정: text_content, html_content, 또는 attachments가 있으면 success
        extraction_status = 'success' if (text_content or html_content or attachments) else 'failed'
        
        return {
            'url': url,
            'office': office,
            'title': title,
            'date': posted_at,  # festival 형태에 맞춰 'date' 필드 사용
            'posted_at': posted_at,
            'text_content': text_content,
            'content': html_content,  # festival 형태에 맞춰 'content' 필드명 사용
            'html_content': html_content,  # 호환성을 위해 유지
            'attachments': attachments,
            'images': images,
            'thumbnail_url': thumbnail_url,
            'summary': summary,
            'extraction_status': extraction_status
        }
    
    except requests.exceptions.RequestException as e:
        logger.error(f"Error fetching {url}: {e}")
        return {
            'url': url,
            'office': office,
            'title': None,
            'date': None,
            'posted_at': None,
            'text_content': None,
            'content': None,
            'html_content': None,
            'attachments': [],
            'images': [],
            'thumbnail_url': None,
            'summary': None,
            'extraction_status': 'failed'
        }
    except Exception as e:
        logger.error(f"Unexpected error processing {url}: {e}")
        return {
            'url': url,
            'office': office,
            'title': None,
            'date': None,
            'posted_at': None,
            'text_content': None,
            'content': None,
            'html_content': None,
            'attachments': [],
            'images': [],
            'thumbnail_url': None,
            'summary': None,
            'extraction_status': 'error'
        }


def process_item(item: Dict, rule_cache: Dict[str, CrawlRuleParser]) -> Dict:
    """단일 항목 처리"""
    office = item.get('office', '')
    url = item.get('url', '')
    
    # 규칙 가져오기
    rule_parser = rule_cache.get(office)
    if not rule_parser:
        # 크롤링 규칙 가져오기 (JSON 파일 우선, use_db=False로 설정하면 JSON만 사용)
        site_info = get_crawl_rule(office, use_db=False)
        if site_info and site_info['crawl_rule_json']:
            rule_parser = CrawlRuleParser(site_info['crawl_rule_json'])
            rule_cache[office] = rule_parser
        else:
            logger.warning(f"크롤링 규칙을 찾을 수 없습니다: {office}")
            return {
                **item,
                'title': None,
                'date': None,
                'posted_at': None,
                'text_content': None,
                'content': None,
                'html_content': None,
                'attachments': [],
                'images': [],
                'thumbnail_url': None,
                'summary': None,
                'extraction_status': 'failed'
            }
    
    # 규칙 적용 여부 확인
    if not rule_parser.should_apply_rule(office, url):
        logger.info(f"규칙 적용 제외: {office} - {url}")
        return {
            **item,
            'title': None,
            'date': None,
            'posted_at': None,
            'text_content': None,
            'content': None,
            'html_content': None,
            'attachments': [],
            'images': [],
            'thumbnail_url': None,
            'summary': None,
            'extraction_status': 'failed'
        }
    
    # 콘텐츠 추출
    result = extract_content_with_rule(url, office, rule_parser)
    
    # 기존 항목 정보 병합
    # item에 'date' 필드가 있으면 result의 'date'보다 우선 (목록 페이지에서 가져온 날짜)
    merged = {**item, **result}
    if item.get('date') and not result.get('date'):
        merged['date'] = item.get('date')
    # 목록 페이지에서 추출한 제목이 있고, 상세 페이지에서 제목을 찾지 못한 경우 목록 페이지 제목 사용
    if item.get('title') and not result.get('title'):
        merged['title'] = item.get('title')
        logger.debug(f"목록 페이지 제목 사용: {item.get('title')}")
    return merged


def main():
    """메인 실행 함수"""
    # project_root를 사용하여 절대 경로로 변환
    input_file = str(project_root / 'data' / 'extracted_contents.json')
    output_file = str(project_root / 'data' / 'extracted_contents_with_content.json')
    
    # 입력 파일 확인
    if not os.path.exists(input_file):
        logger.error(f"입력 파일이 없습니다: {input_file}")
        logger.error("먼저 목록 페이지 크롤링을 실행해주세요.")
        sys.exit(1)
    
    # 입력 파일 읽기
    try:
        with open(input_file, 'r', encoding='utf-8') as f:
            items = json.load(f)
    except Exception as e:
        logger.error(f"입력 파일 읽기 실패: {e}")
        sys.exit(1)
    
    if not items:
        logger.warning("처리할 항목이 없습니다.")
        return
    
    logger.info(f"총 {len(items)}개 항목 처리 시작")
    
    # 규칙 캐시
    rule_cache: Dict[str, CrawlRuleParser] = {}
    
    # 병렬 처리
    results = []
    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as executor:
        # 작업 제출
        future_to_item = {
            executor.submit(process_item, item, rule_cache): item
            for item in items
        }
        
        # 진행 상황 표시
        with tqdm(total=len(items), desc="상세 페이지 크롤링") as pbar:
            for future in as_completed(future_to_item):
                try:
                    result = future.result()
                    results.append(result)
                    pbar.update(1)
                except Exception as e:
                    item = future_to_item[future]
                    logger.error(f"항목 처리 실패 ({item.get('url', 'unknown')}): {e}")
                    results.append({
                        **item,
                        'title': None,
                        'date': None,
                        'posted_at': None,
                        'text_content': None,
                        'content': None,
                        'html_content': None,
                        'attachments': [],
                        'images': [],
                        'thumbnail_url': None,
                        'summary': None,
                        'extraction_status': 'error'
                    })
                    pbar.update(1)
    
    # 결과 저장
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(results, f, ensure_ascii=False, indent=4)
    
    # 통계 출력
    success_count = sum(1 for r in results if r.get('text_content'))
    logger.info(f"처리 완료: {success_count}/{len(results)}개 성공")
    logger.info(f"결과 저장: {output_file}")


if __name__ == "__main__":
    main()

