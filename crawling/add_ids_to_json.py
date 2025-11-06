#!/usr/bin/env python3
"""
extracted_contents_with_content.json 파일의 url과 DB의 origin_url을 비교하여
announcement id를 찾아서 포함한 새로운 JSON 파일을 생성합니다.
"""

import json
import os
import psycopg2
import logging
from pathlib import Path

# .env 파일 읽기 시도
try:
    from dotenv import load_dotenv
    # 프로젝트 루트에서 .env 파일 찾기 (crawling의 상위 디렉토리)
    script_dir = Path(__file__).parent.resolve()  # crawling 디렉토리
    project_root = script_dir.parent.resolve()     # 프로젝트 루트
    env_file = project_root / '.env'
    
    if env_file.exists():
        load_dotenv(env_file)
        print(f"✓ .env 파일 로드: {env_file}")
    else:
        print(f"⚠ .env 파일을 찾을 수 없습니다: {env_file}")
        print("  환경변수나 기본값을 사용합니다.")
except ImportError:
    print("⚠ python-dotenv가 설치되지 않았습니다. 환경변수만 사용합니다.")
    print("  설치: pip install python-dotenv")

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# DB 연결 설정
# 로컬에서 실행할 때는 'postgres' 호스트명을 'localhost'로 변환
# (도커 컨테이너 내부에서는 'postgres'를 사용하지만, 로컬에서는 'localhost' 사용)
raw_host = os.environ.get("POSTGRES_HOST") or os.environ.get("DB_HOST", "localhost")
# 'postgres'는 도커 서비스명이므로 로컬에서는 'localhost'로 변환
db_host = "localhost" if raw_host == "postgres" else raw_host

DB_CONFIG = {
    "host": db_host,
    "port": int(os.environ.get("POSTGRES_PORT") or os.environ.get("DB_PORT", "5432")),
    "user": os.environ.get("POSTGRES_USER") or os.environ.get("DB_USER", "karrot"),
    "password": os.environ.get("POSTGRES_PASSWORD") or os.environ.get("DB_PASSWORD", "karrot"),
    "database": os.environ.get("POSTGRES_NAME") or os.environ.get("POSTGRES_DB") or os.environ.get("DB_NAME", "karrot_app")
}

logger.info(f"DB 연결 설정: host={DB_CONFIG['host']}, port={DB_CONFIG['port']}, user={DB_CONFIG['user']}, database={DB_CONFIG['database']}")

def connect_db():
    """PostgreSQL 데이터베이스에 연결"""
    try:
        conn = psycopg2.connect(**DB_CONFIG)
        logger.info("데이터베이스 연결 성공")
        return conn
    except Exception as e:
        logger.error(f"데이터베이스 연결 실패: {e}")
        return None

def normalize_url(url):
    """
    URL을 정규화하여 비교합니다.
    - http/https 통일 (https로 통일)
    - 쿼리 파라미터 순서 정규화
    - && (이중 앰퍼샌드) 처리
    - 마지막 슬래시 제거
    - 공백 제거
    """
    if not url:
        return None
    
    from urllib.parse import urlparse, urlunparse, parse_qs, urlencode
    
    try:
        url = url.strip()
        # http를 https로 변환 (일부 사이트는 둘 다 지원)
        if url.startswith('http://'):
            url = url.replace('http://', 'https://', 1)
        
        parsed = urlparse(url)
        
        # 쿼리 파라미터 정규화
        # && (이중 앰퍼샌드)를 &로 변환 후 파싱
        query_string = parsed.query.replace('&&', '&')
        query_params = parse_qs(query_string, keep_blank_values=True)
        
        # 빈 값 제거 (&&로 인한 빈 파라미터 제거)
        query_params = {k: v for k, v in query_params.items() if k and v}
        
        # 쿼리 파라미터 정렬
        sorted_query = urlencode(sorted(query_params.items()), doseq=True)
        
        # 경로에서 마지막 슬래시 제거 (단, 루트 경로는 유지)
        path = parsed.path.rstrip('/') if parsed.path != '/' else '/'
        
        normalized = urlunparse((
            parsed.scheme,
            parsed.netloc,
            path,
            parsed.params,
            sorted_query,
            ''  # fragment 제거
        ))
        return normalized
    except Exception as e:
        logger.warning(f"URL 정규화 실패: {url}, 오류: {e}")
        return url.strip()

def get_announcement_id_by_url(cursor, url):
    """
    origin_url로 announcement id를 조회합니다.
    정확한 매칭과 정규화된 매칭을 모두 시도합니다.
    """
    if not url:
        return None
    
    # 1. 정확한 매칭 시도
    cursor.execute(
        "SELECT id FROM announcements WHERE origin_url = %s",
        (url,)
    )
    result = cursor.fetchone()
    if result:
        return result[0]
    
    # 2. 정규화된 URL로 매칭 시도
    normalized_url = normalize_url(url)
    if normalized_url and normalized_url != url:
        cursor.execute(
            "SELECT id FROM announcements WHERE origin_url = %s",
            (normalized_url,)
        )
        result = cursor.fetchone()
        if result:
            return result[0]
    
    # 3. DB의 origin_url도 정규화해서 비교 (더 정확한 매칭)
    # 모든 데이터를 가져와서 정규화 후 비교
    cursor.execute("SELECT id, origin_url FROM announcements")
    all_announcements = cursor.fetchall()
    
    if normalized_url:
        for ann_id, db_url in all_announcements:
            if not db_url:
                continue
            normalized_db_url = normalize_url(db_url)
            if normalized_db_url and normalized_url == normalized_db_url:
                return ann_id
    
    # 4. 부분 매칭 시도 (쿼리 파라미터 일부만 비교)
    # 예: nttNo 파라미터만 비교
    try:
        from urllib.parse import parse_qs, urlparse
        parsed = urlparse(url)
        query_params = parse_qs(parsed.query)
        ntt_no = query_params.get('nttNo', [None])[0]
        
        if ntt_no:
            # nttNo로 검색 (성동구청, 강남구청 등)
            cursor.execute(
                "SELECT id, origin_url FROM announcements WHERE origin_url LIKE %s",
                (f'%nttNo={ntt_no}%',)
            )
            results = cursor.fetchall()
            if results:
                # 정규화해서 정확히 매칭되는 것 찾기
                for ann_id, db_url in results:
                    if normalize_url(url) == normalize_url(db_url):
                        return ann_id
    except Exception:
        pass
    
    return None

def add_ids_to_json(input_file, output_file):
    """
    JSON 파일을 읽어서 각 항목의 url로 DB에서 id를 찾아 추가합니다.
    """
    # 입력 파일 확인
    if not os.path.exists(input_file):
        logger.error(f"입력 파일을 찾을 수 없습니다: {input_file}")
        return False
    
    # JSON 파일 읽기
    logger.info(f"JSON 파일 읽기: {input_file}")
    try:
        with open(input_file, 'r', encoding='utf-8') as f:
            data = json.load(f)
    except Exception as e:
        logger.error(f"JSON 파일 읽기 실패: {e}")
        return False
    
    logger.info(f"총 {len(data)}개의 항목을 처리합니다.")
    
    # DB 연결
    conn = connect_db()
    if not conn:
        return False
    
    try:
        cursor = conn.cursor()
        
        # 통계 변수
        found_count = 0
        not_found_count = 0
        not_found_urls = []
        
        # 각 항목에 대해 id 찾기
        for item in data:
            url = item.get('url')
            if not url:
                logger.warning(f"URL이 없는 항목: {item.get('title', 'Unknown')}")
                item['announcement_id'] = None
                not_found_count += 1
                continue
            
            # DB에서 id 조회
            ann_id = get_announcement_id_by_url(cursor, url)
            
            if ann_id:
                item['announcement_id'] = ann_id
                found_count += 1
                logger.debug(f"ID 찾음: {ann_id} - {url[:80]}...")
            else:
                item['announcement_id'] = None
                not_found_count += 1
                not_found_urls.append(url)
                logger.warning(f"ID를 찾을 수 없음: {url}")
        
        # 결과 저장
        logger.info(f"\n결과 요약:")
        logger.info(f"  - ID 찾음: {found_count}개")
        logger.info(f"  - ID 없음: {not_found_count}개")
        
        if not_found_urls:
            logger.warning(f"\nID를 찾을 수 없는 URL 목록:")
            for url in not_found_urls[:10]:  # 최대 10개만 표시
                logger.warning(f"  - {url}")
            if len(not_found_urls) > 10:
                logger.warning(f"  ... 외 {len(not_found_urls) - 10}개")
        
        # 출력 파일 저장
        logger.info(f"\n결과 저장 중: {output_file}")
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        
        logger.info(f"✓ 완료! 결과가 {output_file}에 저장되었습니다.")
        return True
        
    except Exception as e:
        logger.error(f"처리 중 오류 발생: {e}", exc_info=True)
        return False
    finally:
        cursor.close()
        conn.close()
        logger.info("데이터베이스 연결 종료")

def main():
    """메인 함수"""
    # 파일 경로 설정
    input_file = 'data/extracted_contents_with_content.json'
    output_file = 'data/extracted_contents_with_id.json'
    
    # 현재 디렉토리가 crawling인지 확인
    if not os.path.exists(input_file):
        # 상위 디렉토리에서 실행된 경우
        input_file = os.path.join('crawling', input_file)
        output_file = os.path.join('crawling', output_file)
    
    success = add_ids_to_json(input_file, output_file)
    
    if success:
        logger.info("\n✓ 모든 작업이 완료되었습니다!")
    else:
        logger.error("\n✗ 작업 중 오류가 발생했습니다.")
        return 1
    
    return 0

if __name__ == "__main__":
    exit(main())

