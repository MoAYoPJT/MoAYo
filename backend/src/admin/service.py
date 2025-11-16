from typing import List, Optional
from datetime import datetime
import logging
import json
from pathlib import Path

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, and_
from sqlalchemy.orm import selectinload
from sqlalchemy.exc import IntegrityError

from . import models, schemas, exceptions, utils, constants

# 로거 설정
logger = logging.getLogger(__name__)

SCHEDULE_FILE_PATH = Path(__file__).resolve().parents[1] / "crawling" / "schedules.json"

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
    skip: int = 0,
    limit: int = constants.DEFAULT_PAGE_SIZE,
    is_active: Optional[bool] = None
) -> List[models.SourceSite]:
    """
    사이트 목록 조회

    Args:
        db: 데이터베이스 세션
        skip: 건너뛸 개수
        limit: 조회할 개수
        is_active: 활성 상태 필터 (사용하지 않음, 하위 호환성 유지)

    Returns:
        List[models.SourceSite]: 사이트 목록
    """
    query = select(models.SourceSite)

    # 정렬 및 페이지네이션
    query = query.order_by(models.SourceSite.created_at.desc()).offset(skip).limit(limit)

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
            region_code=validated_data.get('region_code')
        )

        db.add(db_site)
        await db.flush()  # site_id 생성

        # 하위 크롤링 대상 생성(있으면)
        if crawling_sites_payload:
            children = []
            for item in crawling_sites_payload:
                children.append(
                    models.CrawlingSite(
                        site_id=db_site.id,
                        crawlsite_name=item['crawlsite_name'],
                        crawlsite_url=utils.normalize_url(item['crawlsite_url']),
                        category=item.get('category'),
                        crawl_rule_json=item.get('crawl_rule_json'),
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
                    if 'crawl_rule_json' in item:
                        child.crawl_rule_json = item['crawl_rule_json']
                    if 'is_active' in item:
                        child.is_active = item['is_active']
                    seen_ids.add(child_id)
                else:
                    # 신규 항목 생성
                    new_child = models.CrawlingSite(
                        site_id=site_id,
                        crawlsite_name=item['crawlsite_name'],
                        crawlsite_url=utils.normalize_url(item['crawlsite_url']),
                        category=item.get('category'),
                        crawl_rule_json=item.get('crawl_rule_json'),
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

async def get_sites_count(db: AsyncSession, is_active: Optional[bool] = None) -> int:
    """
    사이트 총 개수 조회

    Args:
        db: 데이터베이스 세션
        is_active: 활성 상태 필터 (사용하지 않음, 하위 호환성 유지)

    Returns:
        int: 사이트 총 개수
    """
    query = select(models.SourceSite)

    result = await db.execute(query)
    return len(result.scalars().all())


def _load_schedules_from_file() -> list[dict]:
    if not SCHEDULE_FILE_PATH.exists():
        logger.warning("크롤링 스케줄 파일이 존재하지 않아 새로 생성됩니다: %s", SCHEDULE_FILE_PATH)
        return []
    try:
        with SCHEDULE_FILE_PATH.open("r", encoding="utf-8") as fp:
            data = json.load(fp)
        return data.get("schedules", [])
    except (json.JSONDecodeError, OSError) as exc:
        logger.error("크롤링 스케줄 파일을 읽는 중 오류: %s", exc)
        from fastapi import HTTPException

        raise HTTPException(status_code=500, detail="크롤링 스케줄 파일을 읽을 수 없습니다.") from exc


def _write_schedules_to_file(schedules: list[dict]) -> None:
    SCHEDULE_FILE_PATH.parent.mkdir(parents=True, exist_ok=True)
    try:
        with SCHEDULE_FILE_PATH.open("w", encoding="utf-8") as fp:
            json.dump({"schedules": schedules}, fp, ensure_ascii=False, indent=2)
    except OSError as exc:
        logger.error("크롤링 스케줄 파일을 저장하는 중 오류: %s", exc)
        from fastapi import HTTPException

        raise HTTPException(status_code=500, detail="크롤링 스케줄 파일을 저장할 수 없습니다.") from exc


async def get_crawling_schedules() -> list[schemas.CrawlingScheduleItem]:
    schedules_data = _load_schedules_from_file()
    return [schemas.CrawlingScheduleItem.model_validate(item) for item in schedules_data]


async def update_crawling_schedules(
    payload: schemas.CrawlingScheduleUpdateRequest,
) -> list[schemas.CrawlingScheduleItem]:
    schedules_payload = [item.model_dump() for item in payload.schedules]
    _write_schedules_to_file(schedules_payload)
    logger.info("크롤링 스케줄 파일이 업데이트되었습니다. count=%d", len(schedules_payload))
    return payload.schedules
