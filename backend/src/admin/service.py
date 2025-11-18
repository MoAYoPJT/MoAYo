from typing import List, Optional
from datetime import datetime
import logging
import json
import httpx

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, and_, func, desc, or_
from sqlalchemy.orm import selectinload
from sqlalchemy.exc import IntegrityError

from . import models, schemas, exceptions, utils, constants, config
from .constants import CrawlLogSearchField
from ..crawling.models import CrawlLog, CrawlJob

# 로거 설정
logger = logging.getLogger(__name__)

async def get_site_by_id(db: AsyncSession, site_id: int) -> Optional[models.SourceSite]:
    """
    ID로 사이트 조회

    Args:
        db: 데이터베이스 세션
        site_id: 사이트 ID

    Returns:
        Optional[models.SourceSite]: 조회된 사이트 또는 None
    """
    logger.debug(f"사이트 조회 시도: site_id={site_id}")
    try:
        result = await db.execute(
            select(models.SourceSite)
            .options(selectinload(models.SourceSite.crawling_sites))
            .where(models.SourceSite.id == site_id)
        )
        site = result.scalar_one_or_none()

        if site:
            logger.info(f"사이트 조회 성공: site_id={site_id}, name={site.name}")
        else:
            logger.warning(f"사이트를 찾을 수 없음: site_id={site_id}")

        return site
    except Exception as e:
        logger.error(f"사이트 조회 중 오류 발생: site_id={site_id}, error={str(e)}")
        # 데이터베이스 연결 오류 등은 500으로 처리
        from fastapi import HTTPException
        raise HTTPException(status_code=500, detail=f"Database error: {str(e)}")

async def get_site_by_url(db: AsyncSession, url: str) -> Optional[models.SourceSite]:
    """
    URL로 사이트 조회

    Args:
        db: 데이터베이스 세션
        url: 사이트 URL

    Returns:
        Optional[models.SourceSite]: 조회된 사이트 또는 None
    """
    result = await db.execute(select(models.SourceSite).where(models.SourceSite.base_url == url))
    return result.scalar_one_or_none()

async def get_sites(
    db: AsyncSession,
    page: int = 1,
    page_size: int = constants.DEFAULT_PAGE_SIZE,
    is_active: Optional[bool] = None,
    find: Optional[str] = None,
) -> List[models.SourceSite]:
    """
    사이트 목록 조회

    Args:
        db: 데이터베이스 세션
        page: 페이지 번호
        page_size: 페이지당 항목 수
        is_active: 활성 상태 필터 (사용하지 않음, 하위 호환성 유지)
        find: 검색어 (사이트명, URL에서 검색)

    Returns:
        List[models.SourceSite]: 사이트 목록
    """
    query = select(models.SourceSite)

    # 검색 필터 적용
    if find:
        search_term = f"%{find}%"
        query = query.where(
            (models.SourceSite.name.ilike(search_term)) |
            (models.SourceSite.base_url.ilike(search_term))
        )

    # 정렬 및 페이지네이션
    offset = (page - 1) * page_size
    query = (
        query.order_by(models.SourceSite.created_at.desc())
        .offset(offset)
        .limit(page_size)
    )

    result = await db.execute(query)
    return result.scalars().all()

async def create_site(db: AsyncSession, site_data: schemas.SiteCreateRequest) -> models.SourceSite:
    """
    새 사이트 생성

    Args:
        db: 데이터베이스 세션
        site_data: 사이트 생성 데이터

    Returns:
        models.SourceSite: 생성된 사이트

    Raises:
        exceptions.DuplicateSiteUrlException: 중복 URL
        exceptions.SiteValidationException: 데이터 검증 실패
    """
    logger.info(f"사이트 생성 시도: name={site_data.name}, url={site_data.base_url}")

    try:
        # 데이터 검증 및 정리 (먼저 수행)
        payload_dict = site_data.model_dump()
        crawling_sites_payload = payload_dict.pop('crawling_sites', None)
        # crawl_rule_json 처리: 빈 dict {}는 유지, 필드가 없으면 None
        default_crawl_rule_json = payload_dict.pop('crawl_rule_json', None)
        validated_data = utils.format_site_response_data(payload_dict)

        logger.debug(f"데이터 검증 완료: validated_url={validated_data['base_url']}")

        # 정규화된 URL로 중복 검사 (중요!)
        existing_site = await get_site_by_url(db, validated_data['base_url'])
        if existing_site:
            logger.warning(f"중복 URL 발견: url={validated_data['base_url']}")
            raise exceptions.DuplicateSiteUrlException(validated_data['base_url'])

        # 사이트 객체 생성
        db_site = models.SourceSite(
            name=validated_data['name'],
            base_url=validated_data['base_url'],
            region_name=validated_data.get('region_name')
        )

        db.add(db_site)
        await db.flush()  # site_id 생성

        # 하위 크롤링 대상 생성(있으면)
        if crawling_sites_payload:
            children = []
            for item in crawling_sites_payload:
                # crawl_rule_json 처리: 빈 dict {}는 유지, 필드가 없으면 기본값 사용
                if 'crawl_rule_json' in item:
                    crawl_rule_json = item['crawl_rule_json']  # None이든 {}든 그대로 사용
                else:
                    crawl_rule_json = default_crawl_rule_json
                children.append(
                    models.CrawlingSite(
                        site_id=db_site.id,
                        crawlsite_name=item['crawlsite_name'],
                        crawlsite_url=utils.normalize_url(item['crawlsite_url']),
                        category=item.get('category'),
                        crawl_rule_json=crawl_rule_json,
                        is_active=item.get('is_active', True)
                    )
                )
            db.add_all(children)

        await db.commit()
        await db.refresh(db_site)

        logger.info(f"사이트 생성 성공: site_id={db_site.id}, name={db_site.name}")
        return db_site

    except exceptions.DuplicateSiteUrlException:
        logger.error(f"중복 URL로 인한 사이트 생성 실패: url={site_data.base_url}")
        raise
    except exceptions.SiteValidationException as e:
        logger.error(f"데이터 검증 실패로 인한 사이트 생성 실패: {e.message}")
        raise
    except IntegrityError as e:
        await db.rollback()
        logger.error(f"데이터베이스 무결성 오류로 인한 사이트 생성 실패: {str(e)}")
        if "duplicate key" in str(e).lower():
            raise exceptions.DuplicateSiteUrlException(validated_data['base_url'])
        raise exceptions.SiteValidationException(f"Database integrity error: {str(e)}")
    except Exception as e:
        logger.error(f"사이트 생성 중 예상치 못한 오류 발생: {str(e)}")
        # 데이터베이스 연결 오류 등은 500으로 처리
        from fastapi import HTTPException
        raise HTTPException(status_code=500, detail=f"Database error: {str(e)}")

async def update_site(
    db: AsyncSession,
    site_id: int,
    update_data: schemas.SiteUpdateRequest
) -> Optional[models.SourceSite]:
    """
    사이트 정보 수정

    Args:
        db: 데이터베이스 세션
        site_id: 사이트 ID
        update_data: 수정할 데이터

    Returns:
        Optional[models.SourceSite]: 수정된 사이트 또는 None

    Raises:
        exceptions.SiteNotFoundException: 사이트를 찾을 수 없음
        exceptions.DuplicateSiteUrlException: 중복 URL
    """
    logger.info(f"사이트 수정 시도: site_id={site_id}")

    # 사이트 존재 확인
    db_site = await get_site_by_id(db, site_id)
    if not db_site:
        logger.warning(f"수정할 사이트를 찾을 수 없음: site_id={site_id}")
        raise exceptions.SiteNotFoundException(site_id)

    logger.debug(f"기존 사이트 정보: name={db_site.name}, url={db_site.base_url}")

    # 데이터 검증 및 정리 (먼저 수행)
    update_dict = update_data.model_dump(exclude_unset=True)
    crawling_sites_payload = update_dict.pop('crawling_sites', None)
    # crawl_rule_json 처리: 빈 dict {}는 유지, 필드가 없으면 None
    default_crawl_rule_json = update_dict.pop('crawl_rule_json', None)
    validated_data = utils.format_site_response_data(update_dict)

    # URL 변경 시 중복 검사 (정규화된 URL로 검사)
    if 'base_url' in validated_data and validated_data['base_url'] != db_site.base_url:
        logger.debug(f"URL 변경 감지: {db_site.base_url} -> {validated_data['base_url']}")
        existing_site = await get_site_by_url(db, validated_data['base_url'])
        # 다른 사이트가 이미 이 URL을 사용 중인지 확인 (자기 자신 제외)
        if existing_site and existing_site.id != site_id:
            logger.warning(f"중복 URL 발견: url={validated_data['base_url']}")
            raise exceptions.DuplicateSiteUrlException(validated_data['base_url'])

    for field, value in validated_data.items():
        if hasattr(db_site, field):
            setattr(db_site, field, value)

    # 수정 시간 업데이트
    db_site.updated_at = datetime.utcnow()

    try:
        # 우선 부모 변경사항 flush
        await db.flush()

        # 하위 크롤링 대상 upsert/삭제 처리
        if crawling_sites_payload is not None:
            # 기존 하위 로드
            result = await db.execute(select(models.CrawlingSite).where(models.CrawlingSite.site_id == site_id))
            existing_children = {c.id: c for c in result.scalars().all()}

            seen_ids = set()
            for item in crawling_sites_payload:
                child_id = item.get('id')
                if child_id:
                    # 기존 항목 수정
                    child = existing_children.get(child_id)
                    if not child:
                        raise exceptions.SiteValidationException(f"존재하지 않는 하위 대상 id: {child_id}")
                    child.crawlsite_name = item['crawlsite_name']
                    child.crawlsite_url = utils.normalize_url(item['crawlsite_url'])
                    if 'category' in item:
                        child.category = item['category']
                    # crawl_rule_json 처리: 빈 dict {}는 유지, 필드가 없으면 기본값 사용
                    if 'crawl_rule_json' in item:
                        child.crawl_rule_json = item['crawl_rule_json']
                    elif default_crawl_rule_json is not None:
                        child.crawl_rule_json = default_crawl_rule_json
                    if 'is_active' in item:
                        child.is_active = item['is_active']
                    seen_ids.add(child_id)
                else:
                    # 신규 항목 생성
                    # crawl_rule_json 처리: 빈 dict {}는 유지, 필드가 없으면 기본값 사용
                    if 'crawl_rule_json' in item:
                        crawl_rule_json = item['crawl_rule_json']  # None이든 {}든 그대로 사용
                    else:
                        crawl_rule_json = default_crawl_rule_json
                    new_child = models.CrawlingSite(
                        site_id=site_id,
                        crawlsite_name=item['crawlsite_name'],
                        crawlsite_url=utils.normalize_url(item['crawlsite_url']),
                        category=item.get('category'),
                        crawl_rule_json=crawl_rule_json,
                        is_active=item.get('is_active', True)
                    )
                    db.add(new_child)

            # 삭제: payload에 없는 기존 항목 제거
            ids_to_delete = [c for cid, c in existing_children.items() if cid not in seen_ids]
            for child in ids_to_delete:
                await db.delete(child)

        await db.commit()
        await db.refresh(db_site)
        logger.info(f"사이트 수정 성공: site_id={site_id}, name={db_site.name}")
        return db_site
    except IntegrityError as e:
        await db.rollback()
        logger.error(f"데이터베이스 무결성 오류로 인한 사이트 수정 실패: site_id={site_id}, error={str(e)}")
        if "duplicate key" in str(e).lower():
            raise exceptions.DuplicateSiteUrlException(validated_data.get('base_url', 'unknown'))
        raise exceptions.SiteValidationException(f"Database integrity error: {str(e)}")
    except Exception as e:
        logger.error(f"사이트 수정 중 예상치 못한 오류 발생: site_id={site_id}, error={str(e)}")
        # 데이터베이스 연결 오류 등은 500으로 처리
        from fastapi import HTTPException
        raise HTTPException(status_code=500, detail=f"Database error: {str(e)}")

async def delete_site(db: AsyncSession, site_id: int) -> bool:
    """
    사이트 삭제

    Args:
        db: 데이터베이스 세션
        site_id: 사이트 ID

    Returns:
        bool: 삭제 성공 여부

    Raises:
        exceptions.SiteNotFoundException: 사이트를 찾을 수 없음
    """
    logger.info(f"사이트 삭제 시도: site_id={site_id}")

    # 사이트 존재 확인
    db_site = await get_site_by_id(db, site_id)
    if not db_site:
        logger.warning(f"삭제할 사이트를 찾을 수 없음: site_id={site_id}")
        raise exceptions.SiteNotFoundException(site_id)

    logger.debug(f"삭제할 사이트 정보: name={db_site.name}, url={db_site.base_url}")

    try:
        await db.delete(db_site)
        await db.commit()
        logger.info(f"사이트 삭제 성공: site_id={site_id}, name={db_site.name}")
        return True
    except Exception as e:
        await db.rollback()
        logger.error(f"사이트 삭제 중 오류 발생: site_id={site_id}, error={str(e)}")
        # 데이터베이스 연결 오류 등은 500으로 처리
        from fastapi import HTTPException
        raise HTTPException(status_code=500, detail=f"Database error: {str(e)}")

async def get_sites_count(
    db: AsyncSession, 
    is_active: Optional[bool] = None,
    find: Optional[str] = None
) -> int:
    """
    사이트 총 개수 조회

    Args:
        db: 데이터베이스 세션
        is_active: 활성 상태 필터 (사용하지 않음, 하위 호환성 유지)
        find: 검색어 (사이트명, URL에서 검색)

    Returns:
        int: 사이트 총 개수
    """
    from sqlalchemy import func
    
    query = select(func.count()).select_from(models.SourceSite)

    # 검색 필터 적용
    if find:
        search_term = f"%{find}%"
        query = query.where(
            (models.SourceSite.name.ilike(search_term)) |
            (models.SourceSite.base_url.ilike(search_term))
        )

    result = await db.execute(query)
    return result.scalar() or 0


# ===== 스케줄 관리 (파일 기반, DB 연동 제거) =====
def _load_schedules_from_file() -> list[dict]:
    """스케줄 파일 로드"""
    path = constants.SCHEDULE_FILE_PATH
    if not path.exists():
        logger.warning("크롤링 스케줄 파일이 없어 기본값으로 처리: %s", path)
        return []
    try:
        with path.open("r", encoding="utf-8") as fp:
            data = json.load(fp)
        return data.get("schedules", [])
    except (json.JSONDecodeError, OSError) as exc:
        logger.error("스케줄 파일 읽기 오류: %s", exc)
        raise exceptions.ScheduleFileReadError()


def _write_schedules_to_file(schedules: list[dict]) -> None:
    """스케줄 파일 저장 (원자적 교체는 필요 시 추가)"""
    path = constants.SCHEDULE_FILE_PATH
    path.parent.mkdir(parents=True, exist_ok=True)
    try:
        with path.open("w", encoding="utf-8") as fp:
            json.dump({"schedules": schedules}, fp, ensure_ascii=False, indent=2)
    except OSError as exc:
        logger.error("스케줄 파일 저장 오류: %s", exc)
        raise exceptions.ScheduleFileWriteError()


async def get_crawling_schedules() -> list[schemas.CrawlingScheduleItem]:
    """스케줄 목록 조회"""
    schedules_data = _load_schedules_from_file()
    return [schemas.CrawlingScheduleItem.model_validate(item) for item in schedules_data]


async def update_crawling_schedules(
    payload: schemas.CrawlingScheduleUpdateRequest,
) -> list[schemas.CrawlingScheduleItem]:
    """
    스케줄 전체 갱신: 파일만 업데이트 (DB 연동 없음)
    - 관리자 요청으로 들어온 스케줄 목록을 그대로 저장합니다.
    """
    schedules_payload = [item.model_dump() for item in payload.schedules]
    _write_schedules_to_file(schedules_payload)
    logger.info("스케줄 파일 업데이트 완료: count=%d", len(schedules_payload))
    return payload.schedules


async def get_crawl_logs(
    db: AsyncSession,
    page: int,
    page_size: int,
    *,
    level: Optional[str] = None,
    crawl_job_id: Optional[int] = None,
    find: Optional[str] = None,
    start_at: Optional[datetime] = None,
    end_at: Optional[datetime] = None,
    search_field: CrawlLogSearchField = CrawlLogSearchField.ALL,
) -> tuple[list[CrawlLog], int, dict[int, str]]:
    """
    크롤링 로그 목록 조회
    """
    filters = []
    if level:
        filters.append(CrawlLog.level == level)
    if crawl_job_id:
        filters.append(CrawlLog.crawl_job_id == crawl_job_id)
    if find:
        like_expr = f"%{find}%"
        message_condition = CrawlLog.message.ilike(like_expr)
        site_condition = models.CrawlingSite.crawlsite_name.ilike(like_expr)
        if search_field == CrawlLogSearchField.MESSAGE:
            filters.append(message_condition)
        elif search_field == CrawlLogSearchField.SITE_NAME:
            filters.append(site_condition)
        else:
            filters.append(or_(message_condition, site_condition))
    if start_at:
        filters.append(CrawlLog.created_at >= start_at)
    if end_at:
        filters.append(CrawlLog.created_at <= end_at)

    base_query = (
        select(CrawlLog, models.CrawlingSite.crawlsite_name.label("site_name"))
        .outerjoin(CrawlJob, CrawlLog.crawl_job_id == CrawlJob.id)
        .outerjoin(models.CrawlingSite, CrawlJob.crawling_site_id == models.CrawlingSite.id)
        .options(selectinload(CrawlLog.crawl_job))
    )

    crawl_log_table = CrawlLog.__table__
    crawl_job_table = CrawlJob.__table__
    crawling_site_table = models.CrawlingSite.__table__
    count_from = crawl_log_table.outerjoin(
        crawl_job_table,
        crawl_log_table.c.crawl_job_id == crawl_job_table.c.id,
    ).outerjoin(
        crawling_site_table,
        crawl_job_table.c.crawling_site_id == crawling_site_table.c.id,
    )
    count_query = select(func.count()).select_from(count_from)

    if filters:
        condition = and_(*filters)
        base_query = base_query.where(condition)
        count_query = count_query.where(condition)

    offset = (page - 1) * page_size
    list_stmt = (
        base_query.order_by(desc(CrawlLog.created_at))
        .offset(offset)
        .limit(page_size)
    )

    records = await db.execute(list_stmt)
    rows = records.all()
    logs: list[CrawlLog] = [row.CrawlLog for row in rows]

    total_result = await db.execute(count_query)
    total = total_result.scalar_one() or 0

    site_name_map: dict[int, str] = {}
    for row in rows:
        log = row.CrawlLog
        site_name = row.site_name
        site_id = log.crawl_job.crawling_site_id if log.crawl_job else None
        if site_id and site_name:
            site_name_map[site_id] = site_name

    return logs, total, site_name_map


async def trigger_n8n_crawl_rule_generation(
    db: AsyncSession,
    request: schemas.GenerateCrawlRuleRequest
) -> schemas.GenerateCrawlRuleResponse:
    """
    n8n 워크플로우를 트리거하여 크롤링 룰을 자동 생성합니다.
    
    Args:
        db: 데이터베이스 세션
        request: 크롤링 룰 생성 요청
        
    Returns:
        GenerateCrawlRuleResponse: 워크플로우 트리거 결과
    """
    logger.info(f"크롤링 룰 자동 생성 요청: crawling_site_id={request.crawling_site_id}, list_url={request.list_url}")
    
    # 크롤링 사이트 존재 확인
    crawling_site = await db.execute(
        select(models.CrawlingSite)
        .where(models.CrawlingSite.id == request.crawling_site_id)
    )
    crawling_site = crawling_site.scalar_one_or_none()
    
    if not crawling_site:
        logger.error(f"크롤링 사이트를 찾을 수 없음: crawling_site_id={request.crawling_site_id}")
        raise exceptions.SiteNotFoundException(f"크롤링 사이트 ID {request.crawling_site_id}를 찾을 수 없습니다")
    
    # n8n 웹훅 호출
    try:
        webhook_payload = {
            "crawling_site_id": request.crawling_site_id,
            "list_url": request.list_url,
            "max_items": request.max_items,
            "site_name": crawling_site.crawlsite_name,
            "callback_url": f"{config.BACKEND_BASE_URL}/api/admin/crawl-rule/callback"
        }
        
        async with httpx.AsyncClient(timeout=config.N8N_TIMEOUT_SECONDS) as client:
            response = await client.post(
                config.N8N_WEBHOOK_URL,
                json=webhook_payload,
                headers={"Content-Type": "application/json"}
            )
            response.raise_for_status()
            result = response.json()
            
        logger.info(f"n8n 워크플로우 트리거 성공: workflow_id={result.get('workflow_id')}")
        
        return schemas.GenerateCrawlRuleResponse(
            success=True,
            message="크롤링 룰 생성 워크플로우가 시작되었습니다",
            workflow_id=result.get("workflow_id"),
            crawl_rule_json=None
        )
        
    except httpx.HTTPError as e:
        logger.error(f"n8n 웹훅 호출 실패: {str(e)}")
        raise exceptions.SiteValidationException(f"n8n 워크플로우 호출 실패: {str(e)}")
    except Exception as e:
        logger.error(f"크롤링 룰 생성 요청 중 오류: {str(e)}")
        raise exceptions.SiteValidationException(f"크롤링 룰 생성 요청 실패: {str(e)}")


async def update_crawl_rule_from_n8n(
    db: AsyncSession,
    request: schemas.UpdateCrawlRuleRequest
) -> models.CrawlingSite:
    """
    n8n에서 생성된 크롤링 룰을 DB에 업데이트합니다 (콜백용).
    
    Args:
        db: 데이터베이스 세션
        request: 크롤링 룰 업데이트 요청
        
    Returns:
        CrawlingSite: 업데이트된 크롤링 사이트
    """
    logger.info(f"크롤링 룰 업데이트 요청: crawling_site_id={request.crawling_site_id}, status={request.status}")
    
    # 크롤링 사이트 조회
    crawling_site = await db.execute(
        select(models.CrawlingSite)
        .where(models.CrawlingSite.id == request.crawling_site_id)
    )
    crawling_site = crawling_site.scalar_one_or_none()
    
    if not crawling_site:
        logger.error(f"크롤링 사이트를 찾을 수 없음: crawling_site_id={request.crawling_site_id}")
        raise exceptions.SiteNotFoundException(f"크롤링 사이트 ID {request.crawling_site_id}를 찾을 수 없습니다")
    
    if request.status == "success":
        # 크롤링 룰 검증
        validated_rule = utils.validate_crawl_rule_json_for_schema(request.crawl_rule_json)
        crawling_site.crawl_rule_json = validated_rule
        logger.info(f"크롤링 룰 업데이트 성공: crawling_site_id={request.crawling_site_id}")
    else:
        logger.warning(f"크롤링 룰 생성 실패: crawling_site_id={request.crawling_site_id}, error={request.error_message}")
        # 실패 시에도 로그는 남기지만 룰은 업데이트하지 않음
    
    await db.commit()
    await db.refresh(crawling_site)
    
    return crawling_site

