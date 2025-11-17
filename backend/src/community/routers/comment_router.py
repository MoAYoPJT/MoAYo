"""
커뮤니티 라우터 - 댓글 관련
"""
import logging
from typing import Optional

from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from ...database import get_db
from ...auth.models import User
from ...auth.dependencies import get_current_user, get_optional_user
from ..schemas import (
    CommentCreate, CommentUpdate, CommentResponse, CommentListResponse, SimpleMessage
)
from ..services.comment_service import (
    create_comment, get_comments_by_post, update_comment, delete_comment
)

# 로거 설정
logger = logging.getLogger(__name__)

router = APIRouter()

# Comment Endpoints

@router.post("/comments", status_code=status.HTTP_201_CREATED, response_model=CommentResponse)
async def create_comment_endpoint(
    comment_data: CommentCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    **역할**: 새로운 댓글을 생성합니다.\n
    **사용처**: 게시글 상세 페이지에서 사용자가 댓글을 작성할 때 호출됩니다.\n
    **권한**: 로그인된 사용자 (Bearer Token 필요)\n

    **Args**:
    - `comment_data` (CommentCreate): 댓글 생성 데이터.

    **Returns**:
    - `CommentResponse`: 생성된 댓글 정보.

    **Raises**:
    - `HTTPException` (404): 존재하지 않는 게시글 또는 부모 댓글 ID인 경우.
    - `HTTPException` (401): 인증 토큰이 없거나 유효하지 않은 경우.
    """
    logger.info(f"댓글 생성 API 호출: user_id={current_user.id}, post_id={comment_data.post_id}")
    return await create_comment(db, current_user.id, comment_data)


@router.get("/posts/{post_id}/comments", status_code=status.HTTP_200_OK, response_model=CommentListResponse)
async def get_comments_by_post_endpoint(
    post_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: Optional[User] = Depends(get_optional_user)
):
    """
    **역할**: 특정 게시글의 댓글 목록을 조회합니다.\n
    **사용처**: 게시글 상세 페이지에서 댓글을 표시할 때 사용됩니다.\n
    **권한**: 없음 (공개, 로그인 시 좋아요 여부 포함)\n

    **Args**:
    - `post_id` (int): 게시글 ID.
    - `current_user` (Optional[User]): 현재 로그인한 사용자 (선택사항).

    **Returns**:
    - `CommentListResponse`: 댓글 목록 (로그인한 경우 각 댓글의 `is_liked` 필드 포함).

    **Raises**:
    - `HTTPException` (404): 해당 ID의 게시글을 찾을 수 없는 경우.
    """
    user_id = current_user.id if current_user else None
    logger.info(f"게시글 댓글 조회 API 호출: post_id={post_id}, user_id={user_id}")
    return await get_comments_by_post(db, post_id, user_id)


@router.patch("/comments/{comment_id}", status_code=status.HTTP_200_OK, response_model=CommentResponse)
async def update_comment_endpoint(
    comment_id: int,
    comment_data: CommentUpdate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    **역할**: 특정 댓글을 수정합니다.\n
    **사용처**: 댓글 수정 시 호출됩니다.\n
    **권한**: 댓글 작성자만 (Bearer Token 필요)\n

    **Args**:
    - `comment_id` (int): 수정할 댓글 ID.
    - `comment_data` (CommentUpdate): 수정할 댓글 데이터.

    **Returns**:
    - `CommentResponse`: 수정된 댓글 정보.

    **Raises**:
    - `HTTPException` (404): 해당 ID의 댓글을 찾을 수 없는 경우.
    - `HTTPException` (403): 댓글 작성자가 아닌 경우.
    - `HTTPException` (401): 인증 토큰이 없거나 유효하지 않은 경우.
    """
    logger.info(f"댓글 수정 API 호출: comment_id={comment_id}, user_id={current_user.id}")
    return await update_comment(db, comment_id, current_user.id, comment_data)


@router.delete("/comments/{comment_id}", status_code=status.HTTP_200_OK, response_model=SimpleMessage)
async def delete_comment_endpoint(
    comment_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    **역할**: 특정 댓글을 삭제합니다.\n
    **사용처**: 댓글 삭제 시 호출됩니다.\n
    **권한**: 댓글 작성자만 (Bearer Token 필요)\n

    **Args**:
    - `comment_id` (int): 삭제할 댓글 ID.

    **Returns**:
    - `SimpleMessage`: 삭제 결과 메시지.

    **Raises**:
    - `HTTPException` (404): 해당 ID의 댓글을 찾을 수 없는 경우.
    - `HTTPException` (403): 댓글 작성자가 아닌 경우.
    - `HTTPException` (401): 인증 토큰이 없거나 유효하지 않은 경우.
    """
    logger.info(f"댓글 삭제 API 호출: comment_id={comment_id}, user_id={current_user.id}")
    return await delete_comment(db, comment_id, current_user.id)