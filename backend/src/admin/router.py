from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List, Optional
import logging

from . import service, schemas, exceptions
from .dependencies import (
    get_db, 
    get_site_by_id_dependency, 
    get_pagination_params, 
    get_site_filter_params,
    get_admin_user
)
from ..auth.models import User

# 로거 설정
logger = logging.getLogger(__name__)

router = APIRouter(tags=["admin-sites"])

@router.post("/site", response_model=schemas.SiteResponse, status_code=status.HTTP_201_CREATED)
async def create_site(
    site_data: schemas.SiteCreateRequest,
    db: AsyncSession = Depends(get_db),
    admin_user: User = Depends(get_admin_user)
):
    """
    크롤링 사이트 생성
    
    Args:
        site_data: 사이트 생성 요청 데이터
        db: 데이터베이스 세션
    
    Returns:
        schemas.SiteResponse: 생성된 사이트 정보
    
    Raises:
        DuplicateSiteUrlException: 중복 URL 시
        SiteValidationException: 데이터 검증 실패 시
    """
    logger.info(f"사이트 생성 API 호출: admin_user={admin_user.username}, site_name={site_data.name}")
    new_site = await service.create_site(db, site_data)
    logger.info(f"사이트 생성 API 완료: site_id={new_site.site_id}")
    return schemas.SiteResponse.model_validate(new_site)

@router.get("/site", response_model=schemas.SiteListResponse, status_code=status.HTTP_200_OK)
async def get_sites(
    pagination: dict = Depends(get_pagination_params),
    filters: dict = Depends(get_site_filter_params),
    db: AsyncSession = Depends(get_db),
    admin_user: User = Depends(get_admin_user)
):
    """
    크롤링 사이트 목록 조회
    
    Args:
        pagination: 페이지네이션 파라미터
        filters: 필터 파라미터
        db: 데이터베이스 세션
    
    Returns:
        schemas.SiteListResponse: 사이트 목록과 페이징 정보
    """
    logger.info(f"사이트 목록 조회 API 호출: admin_user={admin_user.username}, skip={pagination['skip']}, limit={pagination['limit']}, is_active={filters['is_active']}")
    
    skip = pagination["skip"]
    limit = pagination["limit"]
    is_active = filters["is_active"]
    
    # 사이트 목록 조회
    sites = await service.get_sites(db, skip=skip, limit=limit, is_active=is_active)
    
    # 전체 개수 조회
    total = await service.get_sites_count(db, is_active=is_active)
    
    # 페이지 계산
    page = (skip // limit) + 1
    
    logger.info(f"사이트 목록 조회 API 완료: total={total}, returned={len(sites)}")
    
    return schemas.SiteListResponse(
        sites=[schemas.SiteResponse.model_validate(site) for site in sites],
        total=total,
        page=page,
        size=limit
    )

@router.get("/site/{site_id}", response_model=schemas.SiteResponse, status_code=status.HTTP_200_OK)
async def get_site(
    site: schemas.SiteResponse = Depends(get_site_by_id_dependency),
    admin_user: User = Depends(get_admin_user)
):
    """
    특정 크롤링 사이트 조회
    
    Args:
        site: 의존성 주입으로 받은 사이트 정보
    
    Returns:
        schemas.SiteResponse: 사이트 정보
    """
    logger.info(f"사이트 단일 조회 API 호출: admin_user={admin_user.username}, site_id={site.site_id}")
    logger.info(f"사이트 단일 조회 API 완료: site_name={site.name}")
    return site

@router.put("/site/{site_id}", response_model=schemas.SiteResponse, status_code=status.HTTP_200_OK)
async def update_site(
    site_id: int,
    site_data: schemas.SiteUpdateRequest,
    db: AsyncSession = Depends(get_db),
    admin_user: User = Depends(get_admin_user)
):
    """
    크롤링 사이트 수정
    
    Args:
        site_id: 사이트 ID
        site_data: 사이트 수정 요청 데이터
        db: 데이터베이스 세션
    
    Returns:
        schemas.SiteResponse: 수정된 사이트 정보
    
    Raises:
        SiteNotFoundException: 사이트를 찾을 수 없을 때
        DuplicateSiteUrlException: 중복 URL일 때
        SiteValidationException: 데이터 검증 실패 시
    """
    logger.info(f"사이트 수정 API 호출: admin_user={admin_user.username}, site_id={site_id}")
    updated_site = await service.update_site(db, site_id, site_data)
    logger.info(f"사이트 수정 API 완료: site_id={site_id}, name={updated_site.name}")
    return schemas.SiteResponse.model_validate(updated_site)

@router.delete("/site/{site_id}", status_code=status.HTTP_200_OK)
async def delete_site(
    site_id: int,
    db: AsyncSession = Depends(get_db),
    admin_user: User = Depends(get_admin_user)
):
    """
    크롤링 사이트 삭제
    
    Args:
        site_id: 사이트 ID
        db: 데이터베이스 세션
    
    Returns:
        dict: 삭제 성공 메시지
    
    Raises:
        SiteNotFoundException: 사이트를 찾을 수 없을 때
        SiteValidationException: 삭제 실패 시
    """
    logger.info(f"사이트 삭제 API 호출: admin_user={admin_user.username}, site_id={site_id}")
    await service.delete_site(db, site_id)
    logger.info(f"사이트 삭제 API 완료: site_id={site_id}")
    return {"message": "사이트가 성공적으로 삭제되었습니다", "site_id": site_id}