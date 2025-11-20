from typing import Optional
from datetime import datetime

import jwt
from jwt import InvalidTokenError
from fastapi import Depends, HTTPException, Query
from fastapi.security import HTTPAuthorizationCredentials
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from ..database import get_db
from ..auth.dependencies import bearer_scheme_optional
from ..auth.models import User
from ..auth.service import is_token_blacklisted
from ..auth.config import SECRET_KEY, ALGORITHM
from . import service, schemas, exceptions, constants
from .constants import CrawlLogSearchField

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
        SiteResponse: 사이트 정보

    Raises:
        SiteNotFoundException: 사이트를 찾을 수 없을 때
    """
    site = await service.get_site_by_id(db, site_id)
    if not site:
        raise exceptions.SiteNotFoundException(site_id)
    return schemas.SiteResponse.model_validate(site)

def get_pagination_params(
    page: int = Query(1, ge=1, description="페이지 번호 (1부터 시작)"),
    page_size: int = Query(
        constants.DEFAULT_PAGE_SIZE,
        ge=1,
        le=constants.MAX_PAGE_SIZE,
        description="페이지당 항목 수",
    ),
) -> dict:
    """
    페이지네이션 파라미터 의존성

    Returns:
        dict: 페이지와 페이지 크기
    """
    return {"page": page, "page_size": page_size}

def get_site_filter_params(
    is_active: Optional[bool] = Query(None, description="활성 상태 필터"),
    find: Optional[str] = Query(None, min_length=1, max_length=255, description="검색어 (사이트명, URL)")
) -> dict:
    """
    사이트 필터 파라미터 의존성

    Args:
        is_active: 활성 상태 필터
        find: 검색어 (사이트명, URL에서 검색)

    Returns:
        dict: 필터 파라미터

    Note:
        I/O 작업이 없으므로 동기 함수로 정의
    """
    return {"is_active": is_active, "find": find}


def get_crawl_log_filter_params(
    level: Optional[str] = Query(None, description="로그 레벨 (INFO/WARNING/ERROR 등)"),
    crawl_job_id: Optional[int] = Query(None, ge=1, description="크롤링 작업 ID"),
    find: Optional[str] = Query(None, min_length=1, max_length=255, description="로그 메시지 검색어"),
    start_at: Optional[datetime] = Query(None, description="조회 시작 시각 (ISO8601)"),
    end_at: Optional[datetime] = Query(None, description="조회 종료 시각 (ISO8601)"),
    search_field: CrawlLogSearchField = Query(
        CrawlLogSearchField.ALL,
        description="검색 대상 (ALL, MESSAGE, SITE_NAME)"
    ),
) -> dict:
    """
    크롤링 로그 필터 파라미터 의존성
    """
    return {
        "level": level,
        "crawl_job_id": crawl_job_id,
        "find": find,
        "start_at": start_at,
        "end_at": end_at,
        "search_field": search_field,
    }

async def get_admin_user(
    credentials: Optional[HTTPAuthorizationCredentials] = Depends(bearer_scheme_optional),
    db: AsyncSession = Depends(get_db)
) -> User:
    """
    관리자 권한 확인 의존성
    Args:
        Bearer Token - 헤더: 현재 로그인한 사용자 정보

    Returns:
        User: 관리자 사용자

    Raises:
        HTTPException: 인증 실패 시 401 에러, 관리자 권한이 없을 때 403 에러

    Note:
        1. 먼저 인증을 확인 (토큰이 없거나 유효하지 않으면 401 반환)
        2. 그 다음 관리자 권한을 확인 (403 반환)
    """
    # 1. 인증 체크 먼저 (권한 체크 전에) - get_current_user의 로직 재사용
    auth_exception = HTTPException(
        status_code=401,
        detail="Not authenticated",
        headers={"WWW-Authenticate": "Bearer"},
    )

    if credentials is None:
        raise auth_exception

    try:
        # get_current_user의 로직 재사용
        token = credentials.credentials
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        identity: str = payload.get("sub")
        jti: str = payload.get("jti")
        if identity is None or jti is None:
            raise auth_exception

        if await is_token_blacklisted(db, jti):
            raise auth_exception

        result = await db.execute(select(User).where(User.email == identity))
        current_user = result.scalars().first()
        if current_user is None:
            raise auth_exception
    except InvalidTokenError:
        raise auth_exception

    # 2. 권한 체크 (인증 성공 후) - 관리자는 이메일 검증 불필요
    if current_user.role != "admin":
        raise HTTPException(
            status_code=403,
            detail="관리자 권한이 필요합니다"
        )
    return current_user
