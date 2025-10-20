from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List, Optional

from . import service, schemas, exceptions
from .dependencies import (
    get_db, 
    get_site_by_id_dependency, 
    get_pagination_params, 
    get_site_filter_params,
    get_admin_user
)
from ..auth.models import User

router = APIRouter(prefix="/admin/site", tags=["admin-sites"])

@router.post("/", response_model=schemas.SiteResponse, status_code=status.HTTP_201_CREATED)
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
        HTTPException: 중복 URL 또는 데이터베이스 오류 시
    """
    try:
        new_site = await service.create_site(db, site_data)
        return schemas.SiteResponse.model_validate(new_site)
    except exceptions.DuplicateSiteUrlException as e:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=f"이미 존재하는 URL입니다: {e.url}"
        )
    except exceptions.SiteValidationException as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"데이터 검증 실패: {e.message}"
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"사이트 생성 중 오류가 발생했습니다: {str(e)}"
        )

@router.get("/", response_model=schemas.SiteListResponse)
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
    try:
        skip = pagination["skip"]
        limit = pagination["limit"]
        is_active = filters["is_active"]
        
        # 사이트 목록 조회
        sites = await service.get_sites(db, skip=skip, limit=limit, is_active=is_active)
        
        # 전체 개수 조회
        total = await service.get_sites_count(db, is_active=is_active)
        
        # 페이지 계산
        page = (skip // limit) + 1
        
        return schemas.SiteListResponse(
            sites=[schemas.SiteResponse.model_validate(site) for site in sites],
            total=total,
            page=page,
            size=limit
        )
        
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"사이트 목록 조회 중 오류가 발생했습니다: {str(e)}"
        )

@router.get("/{site_id}", response_model=schemas.SiteResponse)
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
    return site

@router.put("/{site_id}", response_model=schemas.SiteResponse)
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
        HTTPException: 사이트를 찾을 수 없거나 중복 URL일 때
    """
    try:
        updated_site = await service.update_site(db, site_id, site_data)
        return schemas.SiteResponse.model_validate(updated_site)
    except exceptions.SiteNotFoundException as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"사이트를 찾을 수 없습니다: {e.site_id}"
        )
    except exceptions.DuplicateSiteUrlException as e:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=f"이미 존재하는 URL입니다: {e.url}"
        )
    except exceptions.SiteValidationException as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"데이터 검증 실패: {e.message}"
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"사이트 수정 중 오류가 발생했습니다: {str(e)}"
        )

@router.delete("/{site_id}", status_code=status.HTTP_204_NO_CONTENT)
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
    
    Raises:
        HTTPException: 사이트를 찾을 수 없을 때
    """
    try:
        await service.delete_site(db, site_id)
    except exceptions.SiteNotFoundException as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"사이트를 찾을 수 없습니다: {e.site_id}"
        )
    except exceptions.SiteValidationException as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"삭제 실패: {e.message}"
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"사이트 삭제 중 오류가 발생했습니다: {str(e)}"
        )