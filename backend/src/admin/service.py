from typing import List, Optional, Dict, Any
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, and_
from sqlalchemy.exc import IntegrityError
from datetime import datetime
import logging

from . import models, schemas, exceptions, utils, constants
from .config import DEFAULT_SITE_ACTIVE_STATUS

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
        result = await db.execute(select(models.SourceSite).where(models.SourceSite.site_id == site_id))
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
        is_active: 활성 상태 필터
        
    Returns:
        List[models.SourceSite]: 사이트 목록
    """
    query = select(models.SourceSite)
    
    # 활성 상태 필터 적용
    if is_active is not None:
        query = query.where(models.SourceSite.is_active == is_active)
    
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
        validated_data = utils.format_site_response_data(site_data.model_dump())
        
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
            region_code=validated_data.get('region_code'),
            description=validated_data.get('description'),
            is_active=validated_data.get('is_active', DEFAULT_SITE_ACTIVE_STATUS),
            url_tags=validated_data.get('url_tags', [])
        )
        
        db.add(db_site)
        await db.commit()
        await db.refresh(db_site)
        
        logger.info(f"사이트 생성 성공: site_id={db_site.site_id}, name={db_site.name}")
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
    validated_data = utils.format_site_response_data(update_dict)
    
    # URL 변경 시 중복 검사 (정규화된 URL로 검사)
    if 'base_url' in validated_data and validated_data['base_url'] != db_site.base_url:
        logger.debug(f"URL 변경 감지: {db_site.base_url} -> {validated_data['base_url']}")
        existing_site = await get_site_by_url(db, validated_data['base_url'])
        # 다른 사이트가 이미 이 URL을 사용 중인지 확인 (자기 자신 제외)
        if existing_site and existing_site.site_id != site_id:
            logger.warning(f"중복 URL 발견: url={validated_data['base_url']}")
            raise exceptions.DuplicateSiteUrlException(validated_data['base_url'])
    
    for field, value in validated_data.items():
        if hasattr(db_site, field):
            setattr(db_site, field, value)
    
    # 수정 시간 업데이트
    db_site.updated_at = datetime.utcnow()
    
    try:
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
        is_active: 활성 상태 필터
        
    Returns:
        int: 사이트 총 개수
    """
    query = select(models.SourceSite)
    
    if is_active is not None:
        query = query.where(models.SourceSite.is_active == is_active)
    
    result = await db.execute(query)
    return len(result.scalars().all())
