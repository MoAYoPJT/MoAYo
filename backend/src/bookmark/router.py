"""
북마크 관련 라우터
"""
import logging
from typing import List

from fastapi import APIRouter, Depends, status, Query, Body
from sqlalchemy.ext.asyncio import AsyncSession

from ..database import get_db
from ..auth.models import User
from ..auth.dependencies import get_current_user
from . import service, BookmarkListResponse, SimpleMessage, BulkDeleteBookmarkRequest, BulkDeleteBookmarkResponse, BookmarkCreateResponse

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
    **역할**: 특정 공지사항을 북마크에 추가합니다.\n
    **사용처**: 게시글 상세 페이지에서 사용자가 공지사항을 북마크할 때 호출됩니다.\n
    **권한**: 로그인된 사용자 (Bearer Token 필요)\n

    **Args**:
    - `announcement_id` (int): 북마크할 공지사항 ID.

    **Returns**:
    - `BookmarkCreateResponse`: 생성된 북마크 정보.

    **Raises**:
    - `HTTPException` (400): 이미 북마크된 공지사항인 경우.
    - `HTTPException` (404): 해당 `announcement_id`를 가진 공지사항을 찾을 수 없는 경우.
    - `HTTPException` (401): 인증 토큰이 없거나 유효하지 않은 경우.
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
    **역할**: 특정 공지사항의 북마크를 삭제합니다.\n
    **사용처**: 게시글 상세 페이지 또는 마이페이지에서 사용자가 특정 공지사항의 북마크를 해제할 때 호출됩니다.\n
    **권한**: 로그인된 사용자 (Bearer Token 필요)\n

    **Args**:
    - `announcement_id` (int): 북마크 해제할 공지사항 ID.

    **Returns**:
    - `SimpleMessage`: 삭제 결과 메시지.

    **Raises**:
    - `HTTPException` (404): 해당 `announcement_id`를 가진 북마크를 찾을 수 없는 경우.
    - `HTTPException` (401): 인증 토큰이 없거나 유효하지 않은 경우.
    """
    logger.info(f"북마크 삭제 API 호출: user_id={current_user.id}, announcement_id={announcement_id}")

    return await service.delete_bookmark(db, current_user.id, announcement_id)


@router.patch("/bookmark/delete", status_code=status.HTTP_200_OK, response_model=BulkDeleteBookmarkResponse)
async def delete_bookmarks_bulk(
    request: BulkDeleteBookmarkRequest,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    **역할**: 여러 공지사항의 북마크를 일괄 삭제합니다.\n
    **사용처**: 마이페이지 등에서 사용자가 여러 북마크를 한 번에 삭제할 때 호출됩니다.\n
    **권한**: 로그인된 사용자 (Bearer Token 필요)\n

    **Args**:
    - `request` (BulkDeleteBookmarkRequest): 삭제할 공지사항 ID 목록을 포함하는 요청 바디.
        - `announcement_ids` (List[int]): 삭제할 공지사항 ID 목록.

    **Returns**:
    - `BulkDeleteBookmarkResponse`: 삭제된 북마크 수와 삭제 실패한 공지사항 ID 목록을 포함하는 응답 객체.

    **Raises**:
    - `HTTPException` (422): `announcement_ids`가 비어있거나 유효하지 않은 경우.
    - `HTTPException` (401): 인증 토큰이 없거나 유효하지 않은 경우.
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
    **역할**: 현재 로그인된 사용자의 북마크 목록을 페이지네이션하여 조회합니다.\n
    **사용처**: 마이페이지에서 사용자가 북마크한 공지사항 목록을 확인할 때 사용됩니다.\n
    **권한**: 로그인된 사용자 (Bearer Token 필요)\n

    **Args**:
    - `page` (int, optional): 조회할 페이지 번호 (1부터 시작). 기본값은 1입니다.
    - `page_size` (int, optional): 페이지당 반환할 항목의 수. 기본값은 10이며, 최대 50까지 가능합니다.

    **Returns**:
    - `BookmarkListResponse`: 북마크 목록 (`bookmarks`)과 페이지네이션 메타데이터 (`meta`)를 포함하는 응답 객체.

    **Raises**:
    - `HTTPException` (422): `page` 또는 `page_size` 파라미터가 유효하지 않은 경우.
    - `HTTPException` (401): 인증 토큰이 없거나 유효하지 않은 경우.
    """
    logger.info(f"북마크 목록 조회 API 호출: user_id={current_user.id}, page={page}, page_size={page_size}")

    return await service.get_paginated_user_bookmarks_response(
        db=db,
        user_id=current_user.id,
        page=page,
        page_size=page_size
    )
