"""
크롤링 결과를 DB에 저장하는 서비스
ORM을 사용하여 announcements 테이블에 데이터를 삽입합니다.
"""

import json
import hashlib
import re
import logging
from pathlib import Path
from typing import Dict, List, Optional
from datetime import datetime
from urllib.parse import urlparse, parse_qs, urlencode, urlunparse

from sqlalchemy import select, or_, and_
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.exc import IntegrityError

from ..announcements.models import Announcement, Attachment
from ..admin.models import CrawlingSite, SourceSite

logger = logging.getLogger(__name__)


def generate_content_hash(content: Optional[str]) -> Optional[str]:
    """content_text에서 MD5 해시 생성"""
    if not content:
        return None
    return hashlib.md5(content.encode('utf-8')).hexdigest()


def parse_date(date_str: Optional[str]) -> Optional[datetime]:
    """날짜 문자열을 datetime 객체로 변환"""
    if not date_str:
        return None
    
    try:
        date_str = date_str.strip()
        
        # 날짜가 아닌 문자열인 경우 (예: '지역경제과')
        if not re.match(r'\d{4}', date_str):
            return None
        
        # 점(.)을 대시(-)로 변경
        date_str = date_str.replace('.', '-')
        
        # 여러 형식 시도
        formats = [
            '%Y-%m-%d %H:%M:%S',  # '2025-11-06 17:28:38'
            '%Y-%m-%d',           # '2025-11-06'
        ]
        
        for fmt in formats:
            try:
                dt = datetime.strptime(date_str, fmt)
                # timezone 정보 추가 (한국 시간대 +09:00)
                # PostgreSQL의 TIMESTAMPTZ는 timezone-aware datetime을 요구
                from datetime import timezone, timedelta
                kst = timezone(timedelta(hours=9))
                if dt.tzinfo is None:
                    dt = dt.replace(tzinfo=kst)
                return dt
            except ValueError:
                continue
        
        return None
    except Exception as e:
        logger.warning(f"날짜 파싱 실패: {date_str}, 오류: {e}")
        return None


def normalize_url_for_duplicate_check(url: str) -> str:
    """
    중복 검사를 위해 URL을 정규화합니다.
    페이지네이션 파라미터(pageIndex, pgno, fetchStart 등)를 제거하여
    같은 게시물을 가리키는 URL을 동일하게 처리합니다.
    
    예:
    - 입력: 'https://www.sd.go.kr/main/selectBbsNttView.do?bbsNo=183&nttNo=353515&pageIndex=1'
    - 출력: 'https://www.sd.go.kr/main/selectBbsNttView.do?bbsNo=183&nttNo=353515'
    
    Args:
        url: 원본 URL
    
    Returns:
        정규화된 URL
    """
    if not url:
        return url
    
    try:
        parsed = urlparse(url)
        query_params = parse_qs(parsed.query, keep_blank_values=True)
        
        # 페이지네이션 관련 파라미터 제거
        pagination_params = ['pageIndex', 'pgno', 'page', 'fetchStart', 'pageUnit', 'nttShowPd']
        for param in pagination_params:
            query_params.pop(param, None)
        
        # 정규화된 쿼리 문자열 생성
        normalized_query = urlencode(query_params, doseq=True)
        normalized_url = urlunparse(parsed._replace(query=normalized_query))
        
        return normalized_url
    except Exception as e:
        logger.warning(f"URL 정규화 실패: {url}, 오류: {e}")
        return url  # 정규화 실패 시 원본 반환


def get_location_code(office_name: str) -> str:
    """office 이름으로 행정구역코드 반환"""
    location_map = {
        '성동구청': '1120000000',
        '강남구청': '1168000000',
        '서울시청': '1100000000',
        '서울특별시청': '1100000000',
    }
    return location_map.get(office_name, '1100000000')  # 기본값: 서울시


async def get_crawling_site_id(
    db: AsyncSession,
    office_name: str,
    url: str
) -> Optional[int]:
    """
    office_name과 url로 crawling_site_id를 찾습니다.
    
    Args:
        db: 데이터베이스 세션
        office_name: 사이트 이름 (예: '성동구청', '서울시청')
        url: 크롤링된 URL
    
    Returns:
        crawling_site_id 또는 None
    """
    if not office_name or not url:
        return None
    
    parsed = urlparse(url)
    netloc = parsed.netloc
    path = parsed.path
    query = parsed.query
    
    try:
        # 1. SourceSite에서 office_name으로 찾기
        source_site_stmt = select(SourceSite.id).where(
            or_(
                SourceSite.name == office_name,
                SourceSite.name.like(f'%{office_name}%')
            )
        )
        source_site_result = await db.execute(source_site_stmt)
        source_site_id = source_site_result.scalar_one_or_none()
        
        if not source_site_id:
            logger.warning(f"SourceSite를 찾을 수 없습니다: {office_name}")
            return None
        
        # 2. CrawlingSite 찾기 (URL 패턴 매칭)
        crawling_site_stmt = select(CrawlingSite.id).where(
            CrawlingSite.site_id == source_site_id
        )
        
        # 공지사항 URL 패턴 매칭
        if 'sd.go.kr' in netloc:
            # 성동구청 공지사항: selectBbsNttList.do?bbsNo=183&key=1472
            if 'selectBbsNttList' in path or ('bbsNo=183' in query and 'key=1472' in query):
                crawling_site_stmt = crawling_site_stmt.where(
                    or_(
                        CrawlingSite.crawlsite_url.like('%selectBbsNttList%'),
                        and_(
                            CrawlingSite.crawlsite_url.like('%bbsNo=183%'),
                            CrawlingSite.crawlsite_url.like('%key=1472%')
                        )
                    )
                )
            else:
                # 기본 공지사항 매칭
                crawling_site_stmt = crawling_site_stmt.where(
                    and_(
                        CrawlingSite.crawlsite_url.ilike('%sd.go.kr%'),
                        CrawlingSite.crawlsite_name.like('%공지사항%')
                    )
                )
        elif 'gangnam.go.kr' in netloc:
            # 강남구청 공지사항: board/B_000001/list.do?mid=FM040101
            if 'B_000001' in path or 'mid=FM040101' in query:
                crawling_site_stmt = crawling_site_stmt.where(
                    or_(
                        CrawlingSite.crawlsite_url.like('%B_000001%'),
                        CrawlingSite.crawlsite_url.like('%mid=FM040101%')
                    )
                )
            else:
                # 기본 공지사항 매칭
                crawling_site_stmt = crawling_site_stmt.where(
                    and_(
                        CrawlingSite.crawlsite_url.ilike('%gangnam.go.kr%'),
                        CrawlingSite.crawlsite_name.like('%공지사항%')
                    )
                )
        elif 'seoul.go.kr' in netloc or 'news.seoul.go.kr' in netloc:
            # 서울시청 공지사항: category='NOTICE' AND is_active=true
            crawling_site_stmt = crawling_site_stmt.where(
                and_(
                    CrawlingSite.category == 'NOTICE',
                    CrawlingSite.is_active == True
                )
            )
        
        crawling_site_result = await db.execute(crawling_site_stmt.limit(1))
        crawling_site_id = crawling_site_result.scalar_one_or_none()
        
        if crawling_site_id:
            logger.debug(f"crawling_site_id 찾음: {crawling_site_id} (office={office_name}, url={url})")
        else:
            logger.warning(f"crawling_site_id를 찾을 수 없습니다: office={office_name}, url={url}")
        
        return crawling_site_id
        
    except Exception as e:
        logger.error(f"crawling_site_id 조회 중 오류: {e}")
        return None


async def save_crawling_results_to_db(
    db: AsyncSession,
    json_file_path: Optional[str] = None
) -> Dict:
    """
    크롤링 결과 JSON 파일을 읽어서 DB에 저장합니다.
    
    Args:
        db: 데이터베이스 세션
        json_file_path: JSON 파일 경로 (None이면 기본 경로 사용)
    
    Returns:
        저장 결과 딕셔너리
    """
    # 기본 경로 설정
    if not json_file_path:
        script_dir = Path(__file__).parent.resolve()
        json_file_path = str(script_dir / 'data' / 'extracted_contents_with_content.json')
    
    # JSON 파일 읽기
    try:
        with open(json_file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
    except FileNotFoundError:
        logger.error(f"JSON 파일을 찾을 수 없습니다: {json_file_path}")
        return {
            "success": False,
            "error": f"JSON 파일을 찾을 수 없습니다: {json_file_path}",
            "saved_count": 0,
            "skipped_count": 0,
            "error_count": 0
        }
    except Exception as e:
        logger.error(f"JSON 파일 읽기 실패: {e}")
        return {
            "success": False,
            "error": f"JSON 파일 읽기 실패: {e}",
            "saved_count": 0,
            "skipped_count": 0,
            "error_count": 0
        }
    
    logger.info(f"📁 JSON 파일 로드 완료: {json_file_path}")
    logger.info(f"📊 총 항목 수: {len(data)}")
    
    # 1단계: 유효한 항목만 필터링 및 URL 추출
    valid_items = []
    skipped_reasons = {
        'extraction_failed': 0,
        'no_url': 0,
        'duplicate_in_json': 0
    }
    
    seen_urls_in_json = set()  # JSON 내 중복 체크
    
    for idx, item in enumerate(data, 1):
        # extraction_status가 'failed' 또는 'error'인 경우 건너뛰기
        extraction_status = item.get('extraction_status', '')
        if extraction_status in ['failed', 'error']:
            skipped_reasons['extraction_failed'] += 1
            logger.debug(f"[{idx}/{len(data)}] 건너뛰기: extraction_status='{extraction_status}'")
            continue
        
        url = item.get('url', '')
        if not url:
            skipped_reasons['no_url'] += 1
            logger.warning(f"[{idx}/{len(data)}] 건너뛰기: url이 없습니다")
            continue
        
        # JSON 내 중복 체크
        if url in seen_urls_in_json:
            skipped_reasons['duplicate_in_json'] += 1
            logger.debug(f"[{idx}/{len(data)}] 건너뛰기: JSON 내 중복 URL: {url[:80]}...")
            continue
        
        seen_urls_in_json.add(url)
        valid_items.append((idx, item))
    
    logger.info(f"📋 유효한 항목: {len(valid_items)}개 (건너뛰기: extraction_failed={skipped_reasons['extraction_failed']}, no_url={skipped_reasons['no_url']}, duplicate_in_json={skipped_reasons['duplicate_in_json']})")
    
    if not valid_items:
        logger.warning("저장할 유효한 항목이 없습니다.")
        return {
            "success": True,
            "message": f"저장할 유효한 항목이 없습니다. 건너뛰기: {sum(skipped_reasons.values())}개",
            "saved_count": 0,
            "skipped_count": sum(skipped_reasons.values()),
            "error_count": 0,
            "errors": []
        }
    
    # 2단계: 배치로 중복 URL 조회 (DB에 이미 존재하는지)
    # URL 정규화: 페이지네이션 파라미터 제거하여 같은 게시물을 동일하게 처리
    valid_urls = [item['url'] for _, item in valid_items]
    normalized_valid_urls = [normalize_url_for_duplicate_check(url) for url in valid_urls]
    
    # DB에서 모든 origin_url을 가져와서 정규화하여 비교
    all_announcements_stmt = select(Announcement.origin_url)
    all_announcements_result = await db.execute(all_announcements_stmt)
    all_existing_urls = all_announcements_result.scalars().all()
    normalized_existing_urls = {normalize_url_for_duplicate_check(url) for url in all_existing_urls if url}
    
    # 정규화된 URL로 중복 체크
    existing_urls_set = set()
    for idx, (original_url, normalized_url) in enumerate(zip(valid_urls, normalized_valid_urls)):
        if normalized_url in normalized_existing_urls:
            existing_urls_set.add(original_url)  # 원본 URL을 set에 추가 (나중에 비교 시 사용)
    
    logger.info(f"🔍 DB 중복 체크 완료: {len(existing_urls_set)}개 URL이 이미 DB에 존재 (정규화된 URL 기준)")
    
    saved_count = 0
    skipped_count = sum(skipped_reasons.values())
    error_count = 0
    errors = []
    
    # 3단계: 유효한 항목 처리
    for idx, item in valid_items:
        try:
            url = item.get('url', '')
            
            # DB 중복 확인
            if url in existing_urls_set:
                skipped_count += 1
                logger.info(f"[{idx}/{len(data)}] 건너뛰기: 이미 DB에 존재하는 URL: {url[:80]}...")
                continue
            
            office = item.get('office', '')
            title = item.get('title', '')
            content = item.get('content') or item.get('html_content', '')
            text_content = item.get('text_content', '')
            summary = item.get('summary', '')
            location = item.get('location', '')
            thumbnail_url = item.get('thumbnail_url')
            posted_at = item.get('posted_at') or item.get('date', '')
            attachments = item.get('attachments', [])
            
            # crawling_site_id 찾기
            crawling_site_id = await get_crawling_site_id(db, office, url)
            
            # location_code 찾기
            if not location:
                location = get_location_code(office)
            
            # content_hash 생성
            content_hash = generate_content_hash(content)
            
            # 날짜 파싱
            posted_at_dt = parse_date(posted_at)
            
            # Announcement 객체 생성
            announcement = Announcement(
                crawlsite_id=crawling_site_id,
                origin_url=url,
                title=title if title else None,
                content_hash=content_hash,
                content_text=content if content else None,
                summary=summary if summary else None,
                location=location,
                thumbnail_url=thumbnail_url if thumbnail_url else None,
                posted_at=posted_at_dt,
                start_at=None,
                end_at=None,
                announcement_type='NOTICE',
                status='PENDING',  # GPU 서버 키워드 분류 완료까지 대기 상태
                view_count=0
            )
            
            db.add(announcement)
            await db.flush()  # ID 생성
            
            # Attachment 객체 생성
            if attachments and isinstance(attachments, list):
                for att in attachments:
                    if isinstance(att, dict):
                        file_url = att.get('url') or att.get('file_url', '')
                        # file_name 추출 (여러 필드에서 시도)
                        file_name = att.get('filename') or att.get('file_name') or att.get('name') or ''
                        # s3_key를 local_path에 저장
                        s3_key = att.get('s3_key')
                        local_path = s3_key if s3_key else att.get('local_path')
                        
                        # file_type 추출 (파일 확장자로부터)
                        file_type = None
                        if file_name:
                            # 파일 확장자 추출 (예: "document.pdf" -> "pdf")
                            from pathlib import Path
                            try:
                                ext = Path(file_name).suffix.lower()
                                if ext:
                                    # 점(.) 제거하고 소문자로 변환
                                    file_type = ext[1:].lower()
                            except Exception:
                                pass
                        
                        # file_type이 없으면 file_url에서 추출 시도
                        if not file_type and file_url:
                            try:
                                from pathlib import Path
                                from urllib.parse import urlparse
                                parsed_url = urlparse(file_url)
                                ext = Path(parsed_url.path).suffix.lower()
                                if ext:
                                    file_type = ext[1:].lower()
                            except Exception:
                                pass
                        
                        if file_url:
                            attachment = Attachment(
                                announcement_id=announcement.id,
                                file_url=file_url,
                                file_name=file_name if file_name else None,
                                file_type=file_type,
                                local_path=local_path if local_path else None
                            )
                            db.add(attachment)
            
            saved_count += 1
            if saved_count % 10 == 0 or idx % 20 == 0:
                logger.info(f"[{idx}/{len(data)}] 진행 중... (저장: {saved_count}, 건너뛰기: {skipped_count})")
            
        except IntegrityError as e:
            await db.rollback()
            error_count += 1
            error_msg = f"무결성 오류: {str(e)}"
            errors.append(f"항목 {idx}: {error_msg}")
            logger.error(f"[{idx}/{len(data)}] {error_msg}")
            # 다음 항목을 위해 새 트랜잭션 시작
            continue
        except Exception as e:
            error_count += 1
            error_msg = f"예상치 못한 오류: {str(e)}"
            errors.append(f"항목 {idx}: {error_msg}")
            logger.error(f"[{idx}/{len(data)}] {error_msg}", exc_info=True)
            continue
    
    # 최종 커밋
    try:
        await db.commit()
        logger.info(f"✅ DB 저장 완료: 저장={saved_count}, 건너뛰기={skipped_count}, 오류={error_count}")
    except Exception as e:
        await db.rollback()
        logger.error(f"커밋 실패: {e}")
        return {
            "success": False,
            "error": f"커밋 실패: {e}",
            "saved_count": 0,
            "skipped_count": skipped_count,
            "error_count": error_count + len(data) - saved_count - skipped_count,
            "errors": errors[:10]  # 최대 10개만
        }
    
    return {
        "success": True,
        "message": f"DB 저장 완료: {saved_count}개 저장, {skipped_count}개 건너뛰기, {error_count}개 오류",
        "saved_count": saved_count,
        "skipped_count": skipped_count,
        "error_count": error_count,
        "errors": errors[:10] if errors else []  # 최대 10개만
    }

