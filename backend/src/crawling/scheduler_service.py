"""
크롤링 스케줄러 서비스
지역별 크롤링을 스케줄링하고 관리합니다.
"""

import logging
import time
import hashlib
from typing import Dict, List, Optional
from datetime import datetime
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, and_, or_
from sqlalchemy.orm import selectinload

from ..admin.models import CrawlingSite, SourceSite
from ..announcements.models import Announcement
from .service import run_crawling_test

logger = logging.getLogger(__name__)


async def get_sites_by_region_pattern(
    db: AsyncSession,
    region_pattern: str
) -> List[CrawlingSite]:
    """
    지역 패턴으로 크롤링 사이트 조회

    Args:
        db: 데이터베이스 세션
        region_pattern: 지역 이름 패턴 (예: "서울", "경기도", "대구")
                       "서울"이면 "서울특별시", "서울시청" 등이 매칭됨

    Returns:
        해당 지역의 활성화된 크롤링 사이트 리스트
    """
    try:
        # source_sites에서 region_name이 패턴과 일치하는 사이트 찾기
        stmt = select(CrawlingSite).options(
            selectinload(CrawlingSite.source_site)
        ).join(SourceSite).where(
            and_(
                CrawlingSite.is_active == True,
                CrawlingSite.crawl_rule_json.isnot(None),
                CrawlingSite.category == 'NOTICE',  # FESTIVAL 제외
                or_(
                    SourceSite.region_name.like(f'%{region_pattern}%'),
                    SourceSite.name.like(f'%{region_pattern}%')
                )
            )
        )

        result = await db.execute(stmt)
        sites = result.scalars().all()

        logger.info(f"지역 패턴 '{region_pattern}'에 해당하는 NOTICE 사이트 {len(sites)}개 조회")
        return list(sites)

    except Exception as e:
        logger.error(f"지역별 사이트 조회 중 오류: {e}", exc_info=True)
        return []


async def crawl_by_region(
    db: AsyncSession,
    region_pattern: str,
    max_items_per_office: Optional[int] = None
) -> Dict:
    """
    특정 지역의 크롤링 사이트들을 크롤링합니다.

    Args:
        db: 데이터베이스 세션
        region_pattern: 지역 이름 패턴 (예: "서울", "경기도", "대구")
        max_items_per_office: 각 사이트당 최대 크롤링 개수 (None이면 config 값 사용)

    Returns:
        크롤링 결과 딕셔너리
    """
    try:
        logger.info(f"[스케줄러] 지역별 크롤링 시작: {region_pattern}")

        # ===== 축제 분기 추가 =====
        if region_pattern == "축제":
            logger.info("[스케줄러] 축제 전용 크롤링 실행")
            return await crawl_all_festivals_integrated(db)
        # ===== 분기 끝 =====

        # 해당 지역의 사이트 이름 목록 가져오기
        sites = await get_sites_by_region_pattern(db, region_pattern)

        if not sites:
            logger.warning(f"[스케줄러] '{region_pattern}' 지역에 해당하는 크롤링 사이트가 없습니다.")
            return {
                "success": False,
                "message": f"'{region_pattern}' 지역에 해당하는 크롤링 사이트가 없습니다.",
                "region_pattern": region_pattern,
                "sites_count": 0
            }

        # 사이트 이름 리스트 추출
        office_names = [site.source_site.name for site in sites]
        unique_office_names = list(set(office_names))

        logger.info(f"[스케줄러] 크롤링 대상 사이트: {', '.join(unique_office_names)}")

        # 크롤링 실행
        result = await run_crawling_test(
            db=db,
            max_items_per_office=max_items_per_office,
            office_names=unique_office_names,
            auto_save_to_db=True
        )

        # 지역 정보 추가
        result["region_pattern"] = region_pattern
        result["sites_count"] = len(sites)

        logger.info(f"[스케줄러] 지역별 크롤링 완료: {region_pattern} - {result.get('message', '')}")

        return result

    except Exception as e:
        logger.error(f"[스케줄러] 지역별 크롤링 중 오류 발생: {e}", exc_info=True)
        return {
            "success": False,
            "error": str(e),
            "message": f"지역별 크롤링 중 오류가 발생했습니다: {str(e)}",
            "region_pattern": region_pattern
        }


def _get_region_code(region_name: str) -> str:
    """
    지역명을 API 지역 코드로 변환

    Args:
        region_name: 지역명 (예: "서울특별시", "경기도", "인천광역시")

    Returns:
        지역 코드 (예: "1", "31", "2")
    """
    region_mapping = {
        # 특별시/광역시
        '서울': '1', '서울특별시': '1',
        '인천': '2', '인천광역시': '2',
        '대전': '3', '대전광역시': '3',
        '대구': '4', '대구광역시': '4',
        '광주': '5', '광주광역시': '5',
        '부산': '6', '부산광역시': '6',
        '울산': '7', '울산광역시': '7',
        '세종': '8', '세종특별자치시': '8',
        # 도
        '경기': '31', '경기도': '31',
        '강원': '32', '강원특별자치도': '32', '강원도': '32',
        '충북': '33', '충청북도': '33',
        '충남': '34', '충청남도': '34',
        '경북': '35', '경상북도': '35',
        '경남': '36', '경상남도': '36',
        '전북': '37', '전북특별자치도': '37', '전라북도': '37',
        '전남': '38', '전라남도': '38',
        '제주': '39', '제주특별자치도': '39',
    }

    # 지역명에서 공백 제거 및 정규화
    normalized = region_name.strip()

    # 정확한 매칭 시도
    if normalized in region_mapping:
        return region_mapping[normalized]

    # 부분 매칭 시도 (예: "서울특별시" -> "서울"로 매칭)
    for key, code in region_mapping.items():
        if key in normalized or normalized in key:
            return code

    # 매칭 실패 시 빈 문자열 반환 (전체 검색)
    return ''


async def _get_festival_crawling_sites_by_region(db: AsyncSession) -> Dict[str, int]:
    """
    FESTIVAL 카테고리의 crawling_sites를 지역별로 매핑

    Returns:
        {region_name: crawling_site_id} 딕셔너리
        예: {'서울특별시': 8, '부산광역시': 9, ...}
    """
    stmt = select(
        SourceSite.region_name,
        CrawlingSite.id
    ).join(
        CrawlingSite, CrawlingSite.site_id == SourceSite.id
    ).where(
        CrawlingSite.category == 'FESTIVAL',
        CrawlingSite.is_active == True
    )

    result = await db.execute(stmt)
    rows = result.all()

    region_map = {}
    for region_name, crawling_site_id in rows:
        region_map[region_name] = crawling_site_id
        logger.debug(f"[축제] 지역 매핑: {region_name} → crawling_site_id={crawling_site_id}")

    return region_map


def _parse_festival_region(festival_data: Dict) -> Optional[str]:
    """
    축제 데이터에서 지역명 파싱

    우선순위:
    1. areaNm (API에서 제공하는 지역명)
    2. location (상세페이지에서 파싱한 지역)
    3. 주소에서 파싱

    Returns:
        정규화된 지역명 (예: '서울특별시', '부산광역시')
    """
    from .festival_service import normalize_area_name_for_location

    # 1순위: areaNm
    area_nm = festival_data.get('areaNm', '').strip()
    if area_nm:
        return normalize_area_name_for_location(area_nm)

    # 2순위: location
    location = festival_data.get('location', '').strip()
    if location:
        return normalize_area_name_for_location(location)

    # 3순위: 주소에서 파싱
    address = festival_data.get('address', '')
    if address:
        # "서울특별시 종로구..." → "서울특별시"
        for region in ['서울특별시', '부산광역시', '대구광역시', '인천광역시',
                      '광주광역시', '대전광역시', '울산광역시', '세종특별자치시',
                      '경기도', '강원특별자치도', '충청북도', '충청남도',
                      '전북특별자치도', '전라남도', '경상북도', '경상남도', '제주특별자치도']:
            if region in address:
                return region

    logger.warning(f"[축제] 지역 파싱 실패: {festival_data.get('title', 'Unknown')}")
    return None


async def _save_festival_to_db(
    db: AsyncSession,
    festival_data: Dict,
    crawling_site_id: int
) -> str:
    """
    축제 데이터를 DB에 저장

    Returns:
        "saved" | "skipped" | "error"
    """
    # origin_url 생성 (fstvlCntntsId만 사용 - cntntsNm 파라미터 제외)
    fstvl_cntnts_id = festival_data.get('fstvlCntntsId')
    if not fstvl_cntnts_id:
        logger.warning(f"[축제] fstvlCntntsId 없음: {festival_data.get('title')}")
        return "error"

    # origin_url은 fstvlCntntsId만 사용 (cntntsNm 파라미터 제외하여 일관성 유지)
    origin_url = f"https://korean.visitkorea.or.kr/kfes/detail/fstvlDetail.do?fstvlCntntsId={fstvl_cntnts_id}"
    content_hash = hashlib.md5(origin_url.encode()).hexdigest()

    # 중복 체크 (origin_url 기준 - UNIQUE 제약조건)
    stmt = select(Announcement).where(Announcement.origin_url == origin_url)
    result = await db.execute(stmt)
    existing = result.scalar_one_or_none()

    if existing:
        logger.debug(f"[축제] 중복 건너뛰기 (origin_url): {festival_data.get('title')}")
        return "skipped"

    # 날짜 파싱
    start_at = None
    end_at = None
    if festival_data.get('start_at'):
        try:
            start_at = datetime.fromisoformat(festival_data['start_at'].replace('.', '-'))
        except:
            pass
    if festival_data.get('end_at'):
        try:
            end_at = datetime.fromisoformat(festival_data['end_at'].replace('.', '-'))
        except:
            pass

    # 기본값 설정 (NULL 방지)
    if start_at is None:
        start_at = datetime(2000, 1, 1)
    if end_at is None:
        end_at = datetime(2000, 1, 2)

    # 새로운 공지사항 생성
    announcement = Announcement(
        crawlsite_id=crawling_site_id,  # 트리거가 이걸로 location 자동 설정! (Python 속성명은 crawlsite_id)
        origin_url=origin_url,
        title=festival_data.get('title') or festival_data.get('cntntsNm'),
        content_hash=content_hash,
        content_text=festival_data.get('html_content') or festival_data.get('content'),
        summary=festival_data.get('overview', '')[:500] if festival_data.get('overview') else None,
        thumbnail_url=festival_data.get('thumbnail_url'),
        posted_at=start_at or datetime.now(),
        start_at=start_at,
        end_at=end_at,
        # announcement_type은 트리거가 자동 설정 (crawling_sites.category='FESTIVAL')
        # location도 트리거가 자동 설정 (source_sites.region_name)
        status='PUBLISHED',
        view_count=0
    )

    db.add(announcement)

    # 이미지 저장 (attachments 테이블) - TODO: 나중에 구현
    # if festival_data.get('detail_images'):
    #     pass

    logger.info(f"[축제] 저장: {announcement.title}")
    return "saved"


async def crawl_single_region_festival(
    db: AsyncSession,
    region_name: str,
    crawling_site_id: int,
    max_pages: int = 1
) -> Dict:
    """
    특정 지역의 축제만 크롤링
    
    Args:
        db: 데이터베이스 세션
        region_name: 지역명 (예: '서울특별시')
        crawling_site_id: 해당 지역의 crawling_site ID
        max_pages: 크롤링할 페이지 수 (기본: 1)
        
    Returns:
        크롤링 결과 딕셔너리
    """
    from .festival_crawler import FestivalCrawler
    from .job_logger import CrawlJobLogger
    
    try:
        start_time = time.time()
        
        # 크롤러 초기화
        crawler = FestivalCrawler()
        
        # 작업 시작
        region_job_logger = CrawlJobLogger(db, crawling_site_id=crawling_site_id)
        await region_job_logger.start_job()
        await region_job_logger.log("INFO", f"[축제] {region_name} 지역 크롤링 시작")
        
        # 지역 코드 변환
        region_code = _get_region_code(region_name)
        
        if not region_code:
            logger.warning(f"[축제] 지역 코드 변환 실패: {region_name}, 전체 검색으로 진행")
            region_code = ''  # 전체 검색
        
        # API로 해당 지역 축제 목록 가져오기
        festivals = crawler.crawl_festivals(
            search_type='A',  # 축제일순 (시간순)
            search_date='',   # 전체 (개최중, 개최예정, 종료 모두 포함)
            search_area=region_code,  # 지역 필터
            max_pages=max_pages
        )
        
        if not festivals:
            await region_job_logger.log("INFO", f"[축제] {region_name} 지역: 축제 없음")
            await region_job_logger.finish_job(status="success", announcements_added=0)
            await db.commit()
            return {
                "success": True,
                "message": f"{region_name} 지역에 축제가 없습니다.",
                "region": region_name,
                "list_items": 0,
                "saved": 0,
                "skipped": 0,
                "errors": 0
            }
        
        await region_job_logger.log("INFO", f"[축제] {region_name} 지역: {len(festivals)}개 축제 목록 수집")
        
        # 각 축제의 상세 정보 크롤링 및 DB 저장
        region_saved = 0
        region_skipped = 0
        region_error = 0
        
        for i, festival in enumerate(festivals, 1):
            try:
                fstvl_cntnts_id = festival.get('fstvlCntntsId')
                if not fstvl_cntnts_id:
                    continue
                
                # 상세 정보 크롤링
                detail = crawler.crawl_festival_detail(fstvl_cntnts_id)
                if not detail:
                    continue
                
                # 목록 정보와 상세 정보 병합
                merged = {**festival, **detail}
                
                # 바로 DB 저장 (crawling_site_id는 이미 매칭됨)
                result = await _save_festival_to_db(db, merged, crawling_site_id)
                
                if result == "saved":
                    region_saved += 1
                elif result == "skipped":
                    region_skipped += 1
                else:
                    region_error += 1
                    
            except Exception as e:
                error_msg = str(e)
                festival_name = festival.get('cntntsNm', 'Unknown')
                
                # UNIQUE 제약조건 위반은 중복으로 처리
                if "duplicate key value violates unique constraint" in error_msg or "UniqueViolationError" in error_msg:
                    logger.debug(f"[축제] 중복 저장 시도 (UNIQUE 제약): {festival_name}")
                    region_skipped += 1
                    # 세션 rollback 후 계속 진행
                    try:
                        await db.rollback()
                    except:
                        pass
                else:
                    error_msg_full = f"[축제] 상세 크롤링/저장 실패: {festival_name}, {e}"
                    logger.error(error_msg_full)
                    await region_job_logger.log("ERROR", error_msg_full)
                    region_error += 1
                    # 에러 발생 시 세션 rollback 후 계속 진행
                    try:
                        await db.rollback()
                    except:
                        pass
                continue
        
        # 지역별 작업 완료
        await region_job_logger.log("INFO", f"[축제] {region_name} 지역 크롤링 완료: {len(festivals)}개 수집")
        await region_job_logger.log("INFO", f"[축제] DB 저장 완료: {region_saved}개 저장, {region_skipped}개 중복, {region_error}개 오류")
        await region_job_logger.finish_job(
            status="success",
            announcements_added=region_saved
        )
        await db.commit()
        
        elapsed = time.time() - start_time
        
        return {
            "success": True,
            "message": f"{region_name} 축제 크롤링 완료",
            "region": region_name,
            "list_items": len(festivals),
            "saved": region_saved,
            "skipped": region_skipped,
            "errors": region_error,
            "elapsed_time": f"{elapsed:.2f}초"
        }
        
    except Exception as e:
        error_msg = f"[축제] {region_name} 지역 크롤링/저장 중 오류: {e}"
        logger.error(error_msg, exc_info=True)
        if 'region_job_logger' in locals():
            try:
                await region_job_logger.log("ERROR", error_msg)
                await region_job_logger.finish_job(status="failed", error_message=str(e))
                await db.commit()
            except:
                pass
        
        return {
            "success": False,
            "message": error_msg,
            "region": region_name,
            "error": str(e)
        }


async def crawl_all_festivals_integrated(
    db: AsyncSession
) -> Dict:
    """
    전국 축제를 지역별로 크롤링하고 각 지역의 crawling_site_id로 저장

    동작:
    1. 지역별 crawling_site_id 매핑 조회
    2. 각 지역별로 API 호출 (search_area 파라미터 사용)
    3. 각 축제의 상세 정보 크롤링
    4. 해당 지역의 crawling_site_id로 DB 저장 (트리거가 자동으로 location 설정)

    Args:
        db: 데이터베이스 세션

    Returns:
        크롤링 결과 딕셔너리
    """
    from .festival_crawler import FestivalCrawler

    try:
        start_time = time.time()

        # 1. 지역별 crawling_site_id 매핑 조회
        region_to_crawling_site = await _get_festival_crawling_sites_by_region(db)

        if not region_to_crawling_site:
            return {
                "success": False,
                "message": "FESTIVAL 카테고리의 crawling_site가 없습니다.",
                "total_festivals": 0
            }

        # 2. 축제 크롤러 초기화
        crawler = FestivalCrawler()

        # 3. 지역별로 API 호출, 크롤링, DB 저장을 한 작업으로 처리
        saved_count = 0
        skipped_count = 0
        error_count = 0

        for region_name, crawling_site_id in region_to_crawling_site.items():
            # 각 지역별로 개별 crawl_job 생성 (크롤링 + DB 저장을 한 작업으로)
            from .job_logger import CrawlJobLogger
            region_job_logger = CrawlJobLogger(db, crawling_site_id=crawling_site_id)

            try:
                # 지역별 작업 시작
                await region_job_logger.start_job()
                await region_job_logger.log("INFO", f"[축제] {region_name} 지역 크롤링 시작")

                # 지역 코드 변환
                region_code = _get_region_code(region_name)

                if not region_code:
                    logger.warning(f"[축제] 지역 코드 변환 실패: {region_name}, 전체 검색으로 진행")
                    region_code = ''  # 전체 검색

                # API로 해당 지역 축제 목록 가져오기
                festivals = crawler.crawl_festivals(
                    search_type='A',  # 축제일순 (시간순)
                    search_date='',   # 전체 (개최중, 개최예정, 종료 모두 포함)
                    search_area=region_code,  # 지역 필터
                    max_pages=1       # 1페이지만 (빠른 실행)
                )

                if not festivals:
                    await region_job_logger.log("INFO", f"[축제] {region_name} 지역: 축제 없음")
                    await region_job_logger.finish_job(status="success", announcements_added=0)
                    await db.commit()
                    continue

                await region_job_logger.log("INFO", f"[축제] {region_name} 지역: {len(festivals)}개 축제 목록 수집")

                # 각 축제의 상세 정보 크롤링 및 DB 저장
                region_saved = 0
                region_skipped = 0
                region_error = 0

                for i, festival in enumerate(festivals, 1):
                    try:
                        fstvl_cntnts_id = festival.get('fstvlCntntsId')
                        if not fstvl_cntnts_id:
                            continue

                        # 상세 정보 크롤링
                        detail = crawler.crawl_festival_detail(fstvl_cntnts_id)
                        if not detail:
                            continue

                        # 목록 정보와 상세 정보 병합
                        merged = {**festival, **detail}

                        # 바로 DB 저장 (crawling_site_id는 이미 매칭됨)
                        result = await _save_festival_to_db(db, merged, crawling_site_id)

                        if result == "saved":
                            region_saved += 1
                            saved_count += 1
                        elif result == "skipped":
                            region_skipped += 1
                            skipped_count += 1
                        else:
                            region_error += 1
                            error_count += 1

                    except Exception as e:
                        error_msg = str(e)
                        festival_name = festival.get('cntntsNm', 'Unknown')

                        # UNIQUE 제약조건 위반은 중복으로 처리
                        if "duplicate key value violates unique constraint" in error_msg or "UniqueViolationError" in error_msg:
                            logger.debug(f"[축제] 중복 저장 시도 (UNIQUE 제약): {festival_name}")
                            region_skipped += 1
                            skipped_count += 1
                            # 세션 rollback 후 계속 진행
                            try:
                                await db.rollback()
                            except:
                                pass
                        else:
                            error_msg_full = f"[축제] 상세 크롤링/저장 실패: {festival_name}, {e}"
                            logger.error(error_msg_full)
                            await region_job_logger.log("ERROR", error_msg_full)
                            region_error += 1
                            error_count += 1
                            # 에러 발생 시 세션 rollback 후 계속 진행
                            try:
                                await db.rollback()
                            except:
                                pass
                        continue

                # 지역별 작업 완료 (크롤링 + DB 저장 모두 완료)
                await region_job_logger.log("INFO", f"[축제] {region_name} 지역 크롤링 완료: {len(festivals)}개 수집")
                await region_job_logger.log("INFO", f"[축제] DB 저장 완료: {region_saved}개 저장, {region_skipped}개 중복, {region_error}개 오류")
                await region_job_logger.finish_job(
                    status="success",
                    announcements_added=region_saved
                )
                await db.commit()

            except Exception as e:
                error_msg = f"[축제] {region_name} 지역 크롤링/저장 중 오류: {e}"
                logger.error(error_msg)
                if 'region_job_logger' in locals():
                    await region_job_logger.log("ERROR", error_msg)
                    await region_job_logger.fail_job(str(e))
                    await db.commit()
                continue

        elapsed = time.time() - start_time

        return {
            "success": True,
            "message": f"축제 크롤링 완료: {saved_count}개 저장, {skipped_count}개 중복, {error_count}개 오류",
            "total_festivals": saved_count + skipped_count + error_count,
            "saved_count": saved_count,
            "skipped_count": skipped_count,
            "error_count": error_count,
            "elapsed_time": elapsed
        }

    except Exception as e:
        error_msg = f"[축제] 크롤링 중 오류: {e}"
        logger.error(error_msg, exc_info=True)

        await db.rollback()
        return {
            "success": False,
            "error": str(e),
            "message": f"축제 크롤링 중 오류 발생: {str(e)}"
        }


