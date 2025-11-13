"""
커뮤니티 라우터 - 좋아요 관련
"""
import logging

from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from ...database import get_db
from ...auth.models import User
from ...auth.dependencies import get_current_user
from ..schemas import PostLikeResponse, CommentLikeResponse, SimpleMessage
from ..services.like_service import (
    like_post, unlike_post, like_comment, unlike_comment
)

# 로거 설정
logger = logging.getLogger(__name__)

router = APIRouter()

# Like Endpoints

@router.post("/posts/{post_id}/like", status_code=status.HTTP_201_CREATED, response_model=PostLikeResponse)
async def like_post_endpoint(
    post_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    **역할**: 게시글에 좋아요를 추가합니다.\n
    **사용처**: 게시글 상세 페이지에서 사용자가 좋아요 버튼을 클릭할 때 호출됩니다.\n
    **권한**: 로그인된 사용자 (Bearer Token 필요)\n

    **Args**:
    - `post_id` (int): 좋아요할 게시글 ID.

    **Returns**:
    - `PostLikeResponse`: 좋아요 정보.

    **Raises**:
    - `HTTPException` (404): 해당 ID의 게시글을 찾을 수 없는 경우.
    - `HTTPException` (400): 이미 좋아요한 게시글인 경우.
    - `HTTPException` (401): 인증 토큰이 없거나 유효하지 않은 경우.
    """
    logger.info(f"게시글 좋아요 API 호출: post_id={post_id}, user_id={current_user.id}")
    return await like_post(db, post_id, current_user.id)


@router.delete("/posts/{post_id}/like", status_code=status.HTTP_200_OK, response_model=SimpleMessage)
async def unlike_post_endpoint(
    post_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    **역할**: 게시글의 좋아요를 취소합니다.\n
    **사용처**: 게시글 상세 페이지에서 사용자가 좋아요 취소 버튼을 클릭할 때 호출됩니다.\n
    **권한**: 로그인된 사용자 (Bearer Token 필요)\n

    **Args**:
    - `post_id` (int): 좋아요 취소할 게시글 ID.

    **Returns**:
    - `SimpleMessage`: 취소 결과 메시지.

    **Raises**:
    - `HTTPException` (404): 해당 ID의 게시글을 찾을 수 없거나 좋아요가 없는 경우.
    - `HTTPException` (401): 인증 토큰이 없거나 유효하지 않은 경우.
    """
    logger.info(f"게시글 좋아요 취소 API 호출: post_id={post_id}, user_id={current_user.id}")
    return await unlike_post(db, post_id, current_user.id)


@router.post("/comments/{comment_id}/like", status_code=status.HTTP_201_CREATED, response_model=CommentLikeResponse)
async def like_comment_endpoint(
    comment_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    **역할**: 댓글에 좋아요를 추가합니다.\n
    **사용처**: 댓글에서 사용자가 좋아요 버튼을 클릭할 때 호출됩니다.\n
    **권한**: 로그인된 사용자 (Bearer Token 필요)\n

    **Args**:
    - `comment_id` (int): 좋아요할 댓글 ID.

    **Returns**:
    - `CommentLikeResponse`: 좋아요 정보.

    **Raises**:
    - `HTTPException` (404): 해당 ID의 댓글을 찾을 수 없는 경우.
    - `HTTPException` (400): 이미 좋아요한 댓글인 경우.
    - `HTTPException` (401): 인증 토큰이 없거나 유효하지 않은 경우.
    """
    logger.info(f"댓글 좋아요 API 호출: comment_id={comment_id}, user_id={current_user.id}")
    return await like_comment(db, comment_id, current_user.id)


@router.delete("/comments/{comment_id}/like", status_code=status.HTTP_200_OK, response_model=SimpleMessage)
async def unlike_comment_endpoint(
    comment_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    **역할**: 댓글의 좋아요를 취소합니다.\n
    **사용처**: 댓글에서 사용자가 좋아요 취소 버튼을 클릭할 때 호출됩니다.\n
    **권한**: 로그인된 사용자 (Bearer Token 필요)\n

    **Args**:
    - `comment_id` (int): 좋아요 취소할 댓글 ID.

    **Returns**:
    - `SimpleMessage`: 취소 결과 메시지.

    **Raises**:
    - `HTTPException` (404): 해당 ID의 댓글을 찾을 수 없거나 좋아요가 없는 경우.
    - `HTTPException` (401): 인증 토큰이 없거나 유효하지 않은 경우.
    """
    logger.info(f"댓글 좋아요 취소 API 호출: comment_id={comment_id}, user_id={current_user.id}")
    return await unlike_comment(db, comment_id, current_user.id)