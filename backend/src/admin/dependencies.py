from typing import Optional
from fastapi import Depends, HTTPException, Query
from sqlalchemy.ext.asyncio import AsyncSession
from ..database import get_db
from ..auth.dependencies import get_current_active_user
from ..auth.models import User
from . import service, schemas, exceptions
from .config import SITES_PER_PAGE, MAX_SITES_PER_PAGE

async def get_site_by_id_dependency(
    site_id: int,
    db: AsyncSession = Depends(get_db)
) -> schemas.SiteResponse:
    """
    사이트 ID로 사이트 조회 의존성
    
    Args:
        site_id: 사이트 ID
        db: 데이터베이스 세션
        
    Returns:
        schemas.SiteResponse: 사이트 정보
        
    Raises:
        HTTPException: 사이트를 찾을 수 없을 때
    """
    try:
        site = await service.get_site_by_id(db, site_id)
        if not site:
            raise HTTPException(status_code=404, detail=f"Site with id {site_id} not found")
        return schemas.SiteResponse.model_validate(site)
    except exceptions.SiteNotFoundException:
        raise HTTPException(status_code=404, detail=f"Site with id {site_id} not found")

def get_pagination_params(
    skip: int = Query(0, ge=0, description="건너뛸 개수"),
    limit: int = Query(SITES_PER_PAGE, ge=1, le=MAX_SITES_PER_PAGE, description="조회할 개수")
) -> dict:
    """
    페이지네이션 파라미터 의존성
    
    Args:
        skip: 건너뛸 개수
        limit: 조회할 개수
        
    Returns:
        dict: 페이지네이션 파라미터
        
    Note:
        I/O 작업이 없으므로 동기 함수로 정의
    """
    return {"skip": skip, "limit": limit}

def get_site_filter_params(
    is_active: Optional[bool] = Query(None, description="활성 상태 필터")
) -> dict:
    """
    사이트 필터 파라미터 의존성
    
    Args:
        is_active: 활성 상태 필터
        
    Returns:
        dict: 필터 파라미터
        
    Note:
        I/O 작업이 없으므로 동기 함수로 정의
    """
    return {"is_active": is_active}

async def get_admin_user(
    current_user: User = Depends(get_current_active_user)
) -> User:
    """
    관리자 권한 확인 의존성
    
    Args:
        current_user: 현재 로그인된 사용자
        
    Returns:
        User: 관리자 사용자
        
    Raises:
        HTTPException: 관리자 권한이 없을 때 403 에러
        
    Note:
        Bearer Token을 통해 인증된 사용자의 role을 확인
    """
    if current_user.role != "admin":
        raise HTTPException(
            status_code=403, 
            detail="관리자 권한이 필요합니다"
        )
    return current_user
