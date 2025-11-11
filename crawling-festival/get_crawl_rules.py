#!/usr/bin/env python3
"""
DB에서 source_sites 테이블의 crawl_rule_json을 조회하는 예시 코드
"""

import json
import os
import psycopg2
import psycopg2.extras
import logging
from pathlib import Path
from typing import Dict, List, Optional

# .env 파일 읽기
try:
    from dotenv import load_dotenv
    script_dir = Path(__file__).parent.resolve()
    project_root = script_dir.parent.resolve()
    env_file = project_root / '.env'
    
    if env_file.exists():
        load_dotenv(env_file)
        print(f"✓ .env 파일 로드: {env_file}")
    else:
        print(f"⚠ .env 파일을 찾을 수 없습니다: {env_file}")
except ImportError:
    print("⚠ python-dotenv가 설치되지 않았습니다.")

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# DB 연결 설정
# Docker 컨테이너 밖에서 실행할 때는 'postgres'를 'localhost'로 변환
raw_host = os.environ.get("POSTGRES_HOST") or os.environ.get("DB_HOST", "localhost")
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

def get_crawl_rule_by_site_name(site_name: str) -> Optional[Dict]:
    """
    사이트 이름으로 crawl_rule_json 조회
    
    Args:
        site_name: source_sites 테이블의 name 필드 값 (예: '성동구청')
        
    Returns:
        crawl_rule_json 딕셔너리 또는 None
    """
    conn = connect_db()
    if not conn:
        return None
    
    try:
        with conn.cursor(cursor_factory=psycopg2.extras.RealDictCursor) as cursor:
            query = """
                SELECT id, name, base_url, crawl_rule_json, is_active
                FROM source_sites
                WHERE name = %s
                LIMIT 1
            """
            cursor.execute(query, (site_name,))
            result = cursor.fetchone()
            
            if result:
                logger.info(f"사이트 찾음: {result['name']} (id: {result['id']})")
                return {
                    'id': result['id'],
                    'name': result['name'],
                    'base_url': result['base_url'],
                    'crawl_rule_json': result['crawl_rule_json'],
                    'is_active': result['is_active']
                }
            else:
                logger.warning(f"사이트를 찾을 수 없습니다: {site_name}")
                return None
                
    except Exception as e:
        logger.error(f"쿼리 실행 중 오류: {e}")
        return None
    finally:
        conn.close()

def get_crawl_rule_by_id(site_id: int) -> Optional[Dict]:
    """
    사이트 ID로 crawl_rule_json 조회
    
    Args:
        site_id: source_sites 테이블의 id
        
    Returns:
        crawl_rule_json 딕셔너리 또는 None
    """
    conn = connect_db()
    if not conn:
        return None
    
    try:
        with conn.cursor(cursor_factory=psycopg2.extras.RealDictCursor) as cursor:
            query = """
                SELECT id, name, base_url, crawl_rule_json, is_active
                FROM source_sites
                WHERE id = %s
            """
            cursor.execute(query, (site_id,))
            result = cursor.fetchone()
            
            if result:
                return {
                    'id': result['id'],
                    'name': result['name'],
                    'base_url': result['base_url'],
                    'crawl_rule_json': result['crawl_rule_json'],
                    'is_active': result['is_active']
                }
            else:
                logger.warning(f"사이트를 찾을 수 없습니다: id={site_id}")
                return None
                
    except Exception as e:
        logger.error(f"쿼리 실행 중 오류: {e}")
        return None
    finally:
        conn.close()

def get_all_active_sites() -> List[Dict]:
    """
    활성화된 모든 사이트의 crawl_rule_json 조회
    
    Returns:
        사이트 정보 리스트
    """
    conn = connect_db()
    if not conn:
        return []
    
    try:
        with conn.cursor(cursor_factory=psycopg2.extras.RealDictCursor) as cursor:
            query = """
                SELECT id, name, base_url, crawl_rule_json, is_active, region_code
                FROM source_sites
                WHERE is_active = TRUE
                ORDER BY id
            """
            cursor.execute(query)
            results = cursor.fetchall()
            
            sites = []
            for row in results:
                sites.append({
                    'id': row['id'],
                    'name': row['name'],
                    'base_url': row['base_url'],
                    'crawl_rule_json': row['crawl_rule_json'],
                    'is_active': row['is_active'],
                    'region_code': row['region_code']
                })
            
            logger.info(f"활성화된 사이트 {len(sites)}개 조회 완료")
            return sites
                
    except Exception as e:
        logger.error(f"쿼리 실행 중 오류: {e}")
        return []
    finally:
        conn.close()

# 사용 예시
if __name__ == "__main__":
    print("\n" + "="*60)
    print("크롤링 규칙 조회 예시")
    print("="*60)
    
    # 예시 1: 사이트 이름으로 조회
    print("\n1. 사이트 이름으로 조회 (성동구청):")
    site_info = get_crawl_rule_by_site_name("성동구청")
    if site_info:
        print(f"   사이트 ID: {site_info['id']}")
        print(f"   사이트 이름: {site_info['name']}")
        print(f"   Base URL: {site_info['base_url']}")
        print(f"   활성화 여부: {site_info['is_active']}")
        if site_info['crawl_rule_json']:
            print(f"   크롤링 규칙:")
            print(json.dumps(site_info['crawl_rule_json'], indent=2, ensure_ascii=False))
        else:
            print("   크롤링 규칙: 없음")
    
    # 예시 2: 모든 활성화된 사이트 조회
    print("\n2. 모든 활성화된 사이트 조회:")
    all_sites = get_all_active_sites()
    for site in all_sites:
        print(f"   - {site['name']} (id: {site['id']})")
        if site['crawl_rule_json']:
            print(f"     크롤링 규칙 있음")
        else:
            print(f"     크롤링 규칙 없음")


