"""
ThreadPoolExecutor 기반 크롤링 시스템
origincrawl 패턴을 적용하여 스레드별 독립적인 DB 세션 사용
"""

import logging
import threading
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from typing import Dict, List, Optional
from pathlib import Path
from contextlib import contextmanager

import psycopg2
from psycopg2 import pool
from psycopg2.extras import RealDictCursor

logger = logging.getLogger(__name__)


class ThreadLocalDBManager:
    """
    스레드별 독립적인 DB 연결 관리
    origincrawl의 threading.local() 패턴 적용
    """

    def __init__(self, connection_params: Dict):
        """
        Args:
            connection_params: PostgreSQL 연결 파라미터
                {
                    'host': 'localhost',
                    'port': 5432,
                    'database': 'db_name',
                    'user': 'user',
                    'password': 'password'
                }
        """
        self.connection_params = connection_params
        self.thread_local = threading.local()
        self._lock = threading.Lock()

        logger.info(f"ThreadLocalDBManager 초기화: {connection_params['host']}:{connection_params['port']}/{connection_params['database']}")

    def get_connection(self):
        """
        현재 스레드의 DB 연결 가져오기 (없으면 생성)

        Returns:
            psycopg2 connection 객체 (스레드별 독립적)
        """
        conn = getattr(self.thread_local, 'connection', None)

        if conn is None or conn.closed:
            # 새 연결 생성 (현재 스레드 전용)
            conn = psycopg2.connect(**self.connection_params)
            conn.autocommit = False  # 트랜잭션 명시적 관리
            self.thread_local.connection = conn

            thread_id = threading.current_thread().ident
            logger.info(f"[Thread-{thread_id}] 새 DB 연결 생성")

        return conn

    @contextmanager
    def get_cursor(self):
        """
        현재 스레드의 커서 가져오기 (컨텍스트 매니저)

        Yields:
            psycopg2 cursor 객체
        """
        conn = self.get_connection()
        cursor = conn.cursor(cursor_factory=RealDictCursor)

        try:
            yield cursor
        except Exception:
            conn.rollback()
            raise
        else:
            conn.commit()
        finally:
            cursor.close()

    def close_connection(self):
        """현재 스레드의 DB 연결 닫기"""
        conn = getattr(self.thread_local, 'connection', None)

        if conn and not conn.closed:
            try:
                conn.close()
                self.thread_local.connection = None
                thread_id = threading.current_thread().ident
                logger.info(f"[Thread-{thread_id}] DB 연결 종료")
            except Exception as e:
                logger.error(f"DB 연결 종료 중 오류: {e}")

    def close_all_connections(self):
        """모든 스레드의 연결 종료 (정리용)"""
        self.close_connection()


class ThreadPoolCrawler:
    """
    ThreadPoolExecutor 기반 크롤러
    각 스레드가 독립적인 DB 연결을 사용
    """

    def __init__(
        self,
        connection_params: Dict,
        max_workers: int = 5
    ):
        """
        Args:
            connection_params: PostgreSQL 연결 파라미터
            max_workers: 동시 실행 스레드 수 (기본: 5)
        """
        self.db_manager = ThreadLocalDBManager(connection_params)
        self.max_workers = max_workers

        logger.info(f"ThreadPoolCrawler 초기화: max_workers={max_workers}")

    def process_single_site(self, site_info: Dict) -> Dict:
        """
        단일 사이트 크롤링 처리 (Worker 스레드에서 실행)

        Args:
            site_info: 사이트 정보
                {
                    'name': '서울시청',
                    'base_url': 'https://...',
                    'crawl_rule_json': {...},
                    'crawling_site_id': 1
                }

        Returns:
            크롤링 결과 딕셔너리
        """
        thread_id = threading.current_thread().ident
        site_name = site_info['name']

        logger.info(f"[Thread-{thread_id}] 크롤링 시작: {site_name}")
        start_time = time.time()

        try:
            # 1. DB에 작업 시작 기록
            job_id = self._start_crawl_job(site_info['crawling_site_id'])

            # 2. 실제 크롤링 실행
            from .service_single_site import _run_single_site_crawling

            crawl_result = _run_single_site_crawling(
                max_items_per_office=site_info.get('max_items', 20),
                site_info=site_info
            )

            # 3. DB 저장 (기존 db_service 사용 - ThreadPool에서는 동기 방식으로)
            if crawl_result.get('success'):
                json_file_path = crawl_result.get('json_file_path')

                if json_file_path:
                    # 기존 db_service를 동기 방식으로 호출 (job_id 전달)
                    saved_count = self._save_to_db_full(
                        json_file_path, 
                        site_info['crawling_site_id'], 
                        job_id=job_id,
                        site_name=site_name
                    )
                    crawl_result['saved_count'] = saved_count

                    # 작업 완료 기록
                    self._finish_crawl_job(
                        job_id=job_id,
                        status='success',
                        announcements_added=saved_count
                    )
                else:
                    self._finish_crawl_job(
                        job_id=job_id,
                        status='failed',
                        error_message='JSON 파일 없음'
                    )
            else:
                # 실패 기록
                self._finish_crawl_job(
                    job_id=job_id,
                    status='failed',
                    error_message=crawl_result.get('error', '알 수 없는 오류')
                )

            elapsed = time.time() - start_time
            logger.info(f"[Thread-{thread_id}] 크롤링 완료: {site_name} ({elapsed:.2f}초)")

            return {
                'site': site_name,
                'success': crawl_result.get('success', False),
                'elapsed_time': elapsed,
                **crawl_result
            }

        except Exception as e:
            elapsed = time.time() - start_time
            logger.error(f"[Thread-{thread_id}] 크롤링 실패: {site_name} - {e}", exc_info=True)

            return {
                'site': site_name,
                'success': False,
                'error': str(e),
                'elapsed_time': elapsed
            }
        finally:
            # 스레드별 DB 연결은 유지 (다음 작업에서 재사용)
            pass

    def _start_crawl_job(self, crawling_site_id: int) -> int:
        """크롤링 작업 시작 기록"""
        with self.db_manager.get_cursor() as cursor:
            cursor.execute("""
                INSERT INTO crawl_jobs (
                    crawling_site_id, started_at, status
                ) VALUES (%s, NOW(), 'running')
                RETURNING id
            """, (crawling_site_id,))

            job_id = cursor.fetchone()['id']
            logger.debug(f"작업 시작 기록: job_id={job_id}")
            return job_id

    def _finish_crawl_job(
        self,
        job_id: int,
        status: str,
        error_message: str = None,
        announcements_added: int = 0
    ):
        """크롤링 작업 완료 기록"""
        with self.db_manager.get_cursor() as cursor:
            cursor.execute("""
                UPDATE crawl_jobs SET
                    ended_at = NOW(),
                    status = %s,
                    error_message = %s,
                    announcements_added = %s,
                    updated_at = NOW()
                WHERE id = %s
            """, (status, error_message, announcements_added, job_id))

            logger.debug(f"작업 완료 기록: job_id={job_id}, status={status}")

    def _save_to_db_full(self, json_file_path: str, crawling_site_id: int, job_id: int = None, site_name: str = None) -> int:
        """
        JSON 파일을 DB에 저장 (모든 필드 포함)
        기존 db_service.py의 save_crawling_results_to_db 로직을 동기 방식으로 구현
        
        Args:
            json_file_path: JSON 파일 경로
            crawling_site_id: 크롤링 사이트 ID
            job_id: 크롤링 작업 ID (로깅용)
            site_name: 사이트 이름 (로깅용)
        """
        import json
        import hashlib
        import re
        from datetime import datetime, timezone, timedelta
        from urllib.parse import urlparse, parse_qs, urlencode, urlunparse

        def normalize_url(url: str) -> str:
            """URL 정규화: 페이지네이션 파라미터 제거"""
            if not url:
                return url
            try:
                parsed = urlparse(url)
                query_params = parse_qs(parsed.query, keep_blank_values=True)
                # 페이지네이션 관련 파라미터 제거
                pagination_params = ['pageIndex', 'pgno', 'page', 'fetchStart', 'pageUnit', 'nttShowPd']
                for param in pagination_params:
                    query_params.pop(param, None)
                normalized_query = urlencode(query_params, doseq=True)
                return urlunparse(parsed._replace(query=normalized_query))
            except:
                return url

        def parse_date(date_str: str) -> datetime:
            """날짜 문자열 파싱 (다양한 형식 지원)"""
            if not date_str:
                return None
            try:
                date_str = date_str.strip()
                # 날짜가 아닌 문자열 제외
                if not re.match(r'\d{4}', date_str):
                    return None
                # 점을 대시로 변경
                date_str = date_str.replace('.', '-')
                # 여러 형식 시도
                formats = [
                    '%Y-%m-%d %H:%M:%S',
                    '%Y-%m-%d',
                ]
                kst = timezone(timedelta(hours=9))
                for fmt in formats:
                    try:
                        dt = datetime.strptime(date_str, fmt)
                        if dt.tzinfo is None:
                            dt = dt.replace(tzinfo=kst)
                        return dt
                    except ValueError:
                        continue
                return None
            except:
                return None

        with open(json_file_path, 'r', encoding='utf-8') as f:
            items = json.load(f)

        saved_count = 0
        skipped_count = 0
        error_count = 0

        # 1. DB에서 기존 URL 조회 (정규화하여 비교)
        with self.db_manager.get_cursor() as cursor:
            cursor.execute("SELECT origin_url FROM announcements")
            all_existing_urls = [row['origin_url'] for row in cursor.fetchall()]
            normalized_existing_urls = {normalize_url(url) for url in all_existing_urls if url}

        # 로그를 배치로 저장하기 위한 리스트
        log_messages = []
        
        # 크롤링 시작 로그 (job_id가 있으면)
        if job_id and site_name:
            log_messages.append(f"[공지] {site_name} 크롤링 시작")
            log_messages.append(f"[공지] {site_name}: {len(items)}개 공지사항 수집")

        with self.db_manager.get_cursor() as cursor:
            for item in items:
                # extraction_status 체크
                extraction_status = item.get('extraction_status', '')
                if extraction_status in ['failed', 'error']:
                    skipped_count += 1
                    logger.debug(f"건너뛰기: extraction_status='{extraction_status}'")
                    continue

                origin_url = item.get('url')
                if not origin_url:
                    skipped_count += 1
                    continue

                # 중복 체크 (정규화된 URL 기준)
                normalized_url = normalize_url(origin_url)
                if normalized_url in normalized_existing_urls:
                    skipped_count += 1
                    logger.debug(f"건너뛰기: 이미 DB에 존재 - {origin_url[:80]}...")
                    continue

                # content_hash 생성 (MD5 사용 - db_service.py와 동일)
                content = item.get('content') or item.get('html_content', '')
                content_hash = hashlib.md5(content.encode('utf-8')).hexdigest() if content else None

                # 날짜 파싱
                posted_at = parse_date(item.get('posted_at') or item.get('date', ''))

                # Announcement 저장
                cursor.execute("""
                    INSERT INTO announcements (
                        crawling_site_id,
                        origin_url,
                        title,
                        content_hash,
                        content_text,
                        summary,
                        location,
                        thumbnail_url,
                        posted_at,
                        start_at,
                        end_at,
                        announcement_type,
                        status,
                        view_count,
                        created_at,
                        updated_at
                    ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, NOW(), NOW())
                    RETURNING id
                """, (
                    crawling_site_id,
                    origin_url,
                    item.get('title') or None,
                    content_hash,
                    content or None,
                    item.get('summary') or None,
                    item.get('location') or None,
                    item.get('thumbnail_url') or None,
                    posted_at,
                    None,  # start_at
                    None,  # end_at
                    'NOTICE',
                    'PENDING',  # GPU 서버 키워드 분류 대기
                    0
                ))

                announcement_id = cursor.fetchone()['id']

                # Attachment 저장
                attachments = item.get('attachments', [])
                if attachments and isinstance(attachments, list):
                    for att in attachments:
                        if isinstance(att, dict):
                            file_url = att.get('url') or att.get('file_url', '')
                            file_name = att.get('filename') or att.get('file_name') or att.get('name') or ''
                            s3_key = att.get('s3_key')
                            local_path = s3_key if s3_key else att.get('local_path')

                            # file_type 추출 (확장자)
                            file_type = None
                            if file_name:
                                from pathlib import Path
                                try:
                                    ext = Path(file_name).suffix.lower()
                                    if ext:
                                        file_type = ext[1:].lower()
                                except:
                                    pass

                            if not file_type and file_url:
                                try:
                                    from pathlib import Path
                                    parsed_url = urlparse(file_url)
                                    ext = Path(parsed_url.path).suffix.lower()
                                    if ext:
                                        file_type = ext[1:].lower()
                                except:
                                    pass

                            if file_url:
                                cursor.execute("""
                                    INSERT INTO attachments (
                                        announcement_id,
                                        file_url,
                                        file_name,
                                        file_type,
                                        local_path,
                                        created_at
                                    ) VALUES (%s, %s, %s, %s, %s, NOW())
                                """, (
                                    announcement_id,
                                    file_url,
                                    file_name or None,
                                    file_type,
                                    local_path or None
                                ))

                saved_count += 1
                # 중복 방지를 위해 set에 추가
                normalized_existing_urls.add(normalized_url)

            # DB 저장 완료 로그 추가
            if job_id and site_name:
                log_messages.append(f"[공지] DB 저장 완료: {saved_count}개 저장, {skipped_count}개 중복, {error_count}개 오류")
            
            # 로그를 배치로 저장 (job_id가 있고 로그가 있으면)
            # job_logger.py의 finish_job 패턴과 동일하게 구현
            if job_id and log_messages:
                # 모든 로그 메시지를 하나로 합치기 (job_logger.py와 동일한 형식)
                combined_messages = []
                for message in log_messages:
                    combined_messages.append(f"[INFO] {message}")

                combined_message = "\n".join(combined_messages)

                cursor.execute("""
                    INSERT INTO crawl_logs (crawl_job_id, level, message, created_at)
                    VALUES (%s, 'INFO', %s, NOW())
                """, (job_id, combined_message))

        logger.info(f"DB 저장 완료: {saved_count}개 저장, {skipped_count}개 건너뛰기")
        return saved_count

    def crawl_multiple_sites(
        self,
        sites: List[Dict],
        max_items_per_site: int = 20
    ) -> List[Dict]:
        """
        여러 사이트 병렬 크롤링

        Args:
            sites: 사이트 정보 리스트
            max_items_per_site: 사이트당 최대 크롤링 개수

        Returns:
            각 사이트의 크롤링 결과 리스트
        """
        logger.info(f"병렬 크롤링 시작: {len(sites)}개 사이트, {self.max_workers}개 워커")

        # 각 사이트에 max_items 추가
        for site in sites:
            site['max_items'] = max_items_per_site

        results = []

        try:
            with ThreadPoolExecutor(max_workers=self.max_workers) as executor:
                # 작업 제출
                future_to_site = {
                    executor.submit(self.process_single_site, site): site
                    for site in sites
                }

                # 완료되는 대로 결과 수집
                for future in as_completed(future_to_site):
                    site = future_to_site[future]

                    try:
                        result = future.result()
                        results.append(result)
                    except Exception as exc:
                        logger.error(f"{site['name']} 처리 중 예외 발생: {exc}")
                        results.append({
                            'site': site['name'],
                            'success': False,
                            'error': str(exc)
                        })

        finally:
            # 모든 스레드의 DB 연결 정리
            logger.info("스레드 풀 정리 중...")
            # ThreadPoolExecutor가 자동으로 스레드를 정리하지만,
            # DB 연결은 명시적으로 닫아야 할 수도 있음
            # (하지만 각 스레드가 종료되면 자동으로 정리됨)

        return results

    def shutdown(self):
        """크롤러 종료 및 리소스 정리"""
        logger.info("ThreadPoolCrawler 종료")
        self.db_manager.close_all_connections()

