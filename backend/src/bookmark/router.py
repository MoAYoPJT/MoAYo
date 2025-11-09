"""
북마크 관련 라우터
"""
import logging
from typing import List

from fastapi import APIRouter, Depends, status, Query, Body, Path
from sqlalchemy.ext.asyncio import AsyncSession

from ..database import get_db
from ..auth.models import User
from ..auth.dependencies import get_current_user
from . import schemas, service
from .schemas import BookmarkListResponse, BookmarkStatusResponse, SimpleMessage, BulkDeleteBookmarkResponse, BookmarkCreateResponse

# 로거 설정
logger = logging.getLogger(__name__)

router = APIRouter()


@router.post("/bookmark", status_code=status.HTTP_201_CREATED, response_model=BookmarkCreateResponse)
async def create_bookmark(
    announcement_id: int = Body(..., embed=True, description="북마크할 공지사항 ID"),
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    북마크 생성 (게시글 상세 페이지에서 사용)

    Args:
        announcement_id: 북마크할 공지사항 ID
        db: 데이터베이스 세션
        current_user: 현재 로그인한 사용자

    Returns:
        BookmarkCreateResponse: 생성된 북마크 정보
    """
    logger.info(f"북마크 생성 API 호출: user_id={current_user.id}, announcement_id={announcement_id}")

    return await service.create_bookmark(db, current_user.id, announcement_id)


@router.delete("/bookmark/{announcement_id}", status_code=status.HTTP_200_OK, response_model=SimpleMessage)
async def delete_bookmark(
    announcement_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    북마크 삭제 (단일)

    Args:
        announcement_id: 북마크 해제할 공지사항 ID
        db: 데이터베이스 세션
        current_user: 현재 로그인한 사용자

    Returns:
        SimpleMessage: 삭제 결과 메시지
    """
    logger.info(f"북마크 삭제 API 호출: user_id={current_user.id}, announcement_id={announcement_id}")

    return await service.delete_bookmark(db, current_user.id, announcement_id)


@router.patch("/bookmark/delete", status_code=status.HTTP_200_OK, response_model=BulkDeleteBookmarkResponse)
async def delete_bookmarks_bulk(
    request: schemas.BulkDeleteBookmarkRequest,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    북마크 일괄 삭제 (하드 삭제)

    Body:
    {
      "announcement_ids": [101, 102, 103]
    }

    Args:
        request: 삭제할 공지사항 ID 목록
        db: 데이터베이스 세션
        current_user: 현재 로그인한 사용자

    Returns:
        BulkDeleteBookmarkResponse: 삭제 결과 정보
    """
    logger.info(f"북마크 일괄 삭제 API 호출: user_id={current_user.id}, announcement_ids={request.announcement_ids}")

    return await service.delete_bookmarks(
        db,
        current_user.id,
        request.announcement_ids
    )


@router.get("/bookmark", status_code=status.HTTP_200_OK, response_model=BookmarkListResponse)
async def get_bookmarks(
    page: int = Query(1, ge=1, description="조회할 페이지(1부터)"),
    page_size: int = Query(10, ge=1, le=50, description="페이지 크기"),
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    북마크 목록 조회 (마이페이지에서 사용)

    Args:
        page: 조회할 페이지(1부터)
        page_size: 페이지 크기
        db: 데이터베이스 세션
        current_user: 현재 로그인한 사용자

    Returns:
        BookmarkListResponse: 북마크 목록과 페이징 정보
    """
    logger.info(f"북마크 목록 조회 API 호출: user_id={current_user.id}, page={page}, page_size={page_size}")

    return await service.get_paginated_user_bookmarks_response(
        db=db,
        user_id=current_user.id,
        page=page,
        page_size=page_size
    )
