#!/usr/bin/env python3
"""
JSON 크롤링 규칙을 사용하여 상세 페이지에서 본문, 첨부파일, 이미지 추출
"""

import json
import os
import sys
import logging
import time
import asyncio
import hashlib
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
from io import BytesIO

# 백엔드 내부 경로 설정
script_dir = Path(__file__).parent.resolve()  # backend/src/crawling
backend_root = script_dir.parent.parent.resolve()  # backend
project_root = backend_root.parent.resolve()  # 프로젝트 루트 (백엔드 외부)

# config 모듈 import (같은 폴더에서)
from .config import MAX_WORKERS

# crawl_rule_parser import (같은 폴더에서)
from .crawl_rule_parser import CrawlRuleParser

# content_extractor_with_rules에서 get_crawl_rule 가져오기
from .content_extractor_with_rules import get_crawl_rule

# DB에서 크롤링 규칙 가져오기 (확장 가능하도록 유지)
try:
    import psycopg2
    import psycopg2.extras
    from dotenv import load_dotenv

    # .env 파일 경로 (프로젝트 루트 또는 backend 폴더)
    env_file = project_root / '.env'
    if not env_file.exists():
        env_file = backend_root / '.env'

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

# S3 업로드 함수 import (백엔드 모듈)
try:
    import sys
    backend_src_path = script_dir.parent.resolve()  # backend/src
    if str(backend_src_path) not in sys.path:
        sys.path.insert(0, str(backend_src_path))

    from aws.s3_service import file_exists
    from aws.s3_client import get_s3_client_async
    from aws.config import config as aws_config
    S3_AVAILABLE = aws_config.validate()
    if not S3_AVAILABLE:
        missing = aws_config.get_missing_fields()
        logger.warning(f"S3 설정이 완료되지 않았습니다. 누락된 필드: {missing}")
        S3_AVAILABLE = False
except ImportError as e:
    logger.warning(f"S3 모듈을 import할 수 없습니다: {e}")
    S3_AVAILABLE = False
except Exception as e:
    logger.warning(f"S3 초기화 중 오류 발생: {e}")
    S3_AVAILABLE = False

USER_AGENT = (
    'Mozilla/5.0 (Windows NT 10.0; Win64; x64) '
    'AppleWebKit/537.36 (KHTML, like Gecko) '
    'Chrome/91.0.4472.124 Safari/537.36'
)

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


def upload_attachment_to_s3(file_url: str, office: str, skip_if_exists: bool = True) -> Optional[Dict[str, str]]:
    """
    첨부파일을 다운로드하여 S3에 바로 업로드

    Args:
        file_url: 파일 URL
        office: 사이트 이름
        skip_if_exists: True면 S3에 이미 존재하는 파일은 건너뛰기 (기본값: True)

    Returns:
        업로드 정보 딕셔너리 (s3_url, s3_key, filename 등) 또는 None
    """
    try:
        if file_url.startswith('javascript:'):
            logger.warning(f"Skipping JavaScript link: {file_url}")
            return None

        # S3가 사용 불가능하면 None 반환
        if not S3_AVAILABLE:
            logger.warning(f"S3를 사용할 수 없어 첨부파일 업로드를 건너뜁니다: {file_url}")
            return None

        logger.info(f"Uploading attachment to S3: {file_url}")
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
            logger.warning(f"Skipping upload for {file_url} as it appears to be an HTML page.")
            response.close()
            return None

        # 파일명 정리
        original_filename = filename
        sanitized_filename = sanitize_filename(original_filename)

        # S3 키 생성 (크롤링 중이므로 임시 경로 사용)
        # 경로: attachments/crawling/{office}/{filename}
        sanitized_office = sanitize_filename(office)
        s3_key = f"attachments/crawling/{sanitized_office}/{sanitized_filename}"

        # 중복 체크 (skip_if_exists=True인 경우)
        if skip_if_exists:
            try:
                # 비동기 함수를 동기적으로 실행
                exists = asyncio.run(file_exists(s3_key))
                if exists:
                    logger.info(f"File already exists in S3, skipping: {s3_key}")
                    # 기존 파일의 URL 반환
                    base_url = aws_config.get_s3_base_url()
                    s3_url = urljoin(base_url, s3_key)
                    return {
                        "filename": original_filename,
                        "file_url": file_url,
                        "s3_url": s3_url,
                        "s3_key": s3_key,
                        "skipped": True
                    }
            except Exception as e:
                logger.warning(f"Error checking S3 file existence: {e}, proceeding with upload")

        # 파일을 메모리에 다운로드
        file_content = BytesIO()
        for chunk in response.iter_content(chunk_size=8192):
            file_content.write(chunk)
        file_content.seek(0)

        # Content-Type 추출
        content_type = response.headers.get('Content-Type', 'application/octet-stream')

        # S3에 업로드 (비동기 함수를 동기적으로 실행)
        try:
            async def _upload_to_s3():
                async with get_s3_client_async() as s3_client:
                    # 업로드 파라미터
                    upload_kwargs = {
                        'Bucket': aws_config.BUCKET_NAME,
                        'Key': s3_key,
                    }

                    # ContentType이 지정되면 ExtraArgs로 추가
                    if content_type:
                        upload_kwargs['ExtraArgs'] = {'ContentType': content_type}

                    # 파일 업로드
                    await s3_client.upload_fileobj(file_content, **upload_kwargs)

                    # 공개 URL 생성
                    base_url = aws_config.get_s3_base_url()
                    s3_url = urljoin(base_url, s3_key)
                    return s3_url

            s3_url = asyncio.run(_upload_to_s3())

            logger.info(f"Uploaded attachment to S3: {s3_key} -> {s3_url}")

            return {
                "filename": original_filename,
                "file_url": file_url,
                "s3_url": s3_url,
                "s3_key": s3_key,
                "skipped": False
            }
        except Exception as e:
            logger.error(f"Failed to upload to S3: {e}")
            return None

    except requests.exceptions.RequestException as e:
        logger.error(f"Failed to download {file_url}: {e}")
        return None
    except Exception as e:
        logger.error(f"Unexpected error in upload_attachment_to_s3 for {file_url}: {e}")
        return None


def extract_content_with_rule(url: str, office: str, rule_parser: CrawlRuleParser, source_base_url: str = None) -> Dict:
    """
    JSON 규칙을 사용하여 상세 페이지에서 콘텐츠 추출

    Args:
        url: 상세 페이지 URL
        office: 사이트 이름
        rule_parser: CrawlRuleParser 인스턴스
        source_base_url: source_sites 테이블의 base_url (상대경로를 절대경로로 변환할 때 사용)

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

        # 본문 추출 (source_base_url 전달하여 상대경로를 절대경로로 변환)
        # source_base_url이 없으면 상세 페이지 URL 사용 (fallback)
        base_url_for_content = source_base_url if source_base_url else url
        text_content, html_content = rule_parser.extract_content(content_container, base_url=base_url_for_content)

        # 첨부파일 추출 (URL만)
        attachment_urls = rule_parser.extract_attachments(soup, url)

        # 첨부파일 S3 업로드 (옵션)
        attachments = []
        # 기본값: True (S3 업로드 실행)
        upload_attachments = os.environ.get('UPLOAD_ATTACHMENTS_TO_S3', 'true').lower() == 'true'
        # 기본값: True (중복 파일 건너뛰기)
        skip_if_exists = os.environ.get('SKIP_EXISTING_S3_FILES', 'true').lower() == 'true'

        for attachment_info in attachment_urls:
            if upload_attachments and S3_AVAILABLE:
                # S3에 바로 업로드
                upload_result = upload_attachment_to_s3(
                    attachment_info['url'],
                    office,
                    skip_if_exists=skip_if_exists
                )
                if upload_result:
                    attachments.append({
                        **attachment_info,
                        **upload_result
                    })
                else:
                    # 업로드 실패해도 URL은 저장
                    attachments.append(attachment_info)
            else:
                # 업로드하지 않고 URL만 저장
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


def process_item(item: Dict, rule_cache: Dict[str, CrawlRuleParser], source_base_url: str = None) -> Dict:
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

    # 콘텐츠 추출 (source_base_url 전달)
    result = extract_content_with_rule(url, office, rule_parser, source_base_url=source_base_url)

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


def main(source_base_url: str = None):
    """
    메인 실행 함수
    
    Args:
        source_base_url: source_sites 테이블의 base_url (상대경로를 절대경로로 변환할 때 사용)
    """
    # data 폴더 경로
    data_dir = script_dir / 'data'
    data_dir.mkdir(parents=True, exist_ok=True)  # 디렉토리가 없으면 생성
    input_file = str(data_dir / 'extracted_contents.json')
    output_file = str(data_dir / 'extracted_contents_with_content.json')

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
    if source_base_url:
        logger.info(f"source_base_url 사용: {source_base_url}")

    # 규칙 캐시
    rule_cache: Dict[str, CrawlRuleParser] = {}

    # 병렬 처리
    results = []
    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as executor:
        # 작업 제출
        future_to_item = {
            executor.submit(process_item, item, rule_cache, source_base_url): item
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

