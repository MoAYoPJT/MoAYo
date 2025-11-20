"""
커뮤니티 서비스 로직 - 댓글 관련
"""
import logging
from typing import List, Optional

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, update, delete
from sqlalchemy.orm import joinedload, selectinload

from ..models import Post, Comment
from ...auth.models import User
from ...aws.s3_service import generate_presigned_url
from ..schemas import (
    CommentCreate, CommentUpdate, CommentResponse, CommentListResponse, SimpleMessage
)
from ..exceptions import (
    PostNotFoundException, CommentNotFoundException, UnauthorizedActionException
)

logger = logging.getLogger(__name__)


# Comment CRUD Operations

async def create_comment(db: AsyncSession, user_id: int, comment_data: CommentCreate) -> CommentResponse:
    """댓글 생성"""
    logger.info(f"댓글 생성 시도: user_id={user_id}, post_id={comment_data.post_id}")

    # 게시글 존재 확인
    post_query = select(Post).where(Post.id == comment_data.post_id)
    post_result = await db.execute(post_query)
    post = post_result.scalar_one_or_none()

    if not post:
        raise PostNotFoundException(comment_data.post_id)

    # 부모 댓글 존재 확인 (답글인 경우)
    if comment_data.parent_comment_id:
        parent_query = select(Comment).where(
            Comment.id == comment_data.parent_comment_id,
            Comment.post_id == comment_data.post_id
        )
        parent_result = await db.execute(parent_query)
        parent_comment = parent_result.scalar_one_or_none()

        if not parent_comment:
            raise CommentNotFoundException(comment_data.parent_comment_id)

    # 댓글 생성
    new_comment = Comment(
        post_id=comment_data.post_id,
        user_id=user_id,
        content=comment_data.content,
        parent_comment_id=comment_data.parent_comment_id
    )

    db.add(new_comment)
    await db.commit()
    await db.refresh(new_comment)

    # 게시글의 댓글 수 업데이트
    await db.execute(
        update(Post).where(Post.id == comment_data.post_id)
        .values(comments_count=Post.comments_count + 1)
    )
    await db.commit()

    # 관계를 포함해서 댓글 다시 조회 (lazy loading 방지)
    query = select(Comment).options(
        joinedload(Comment.user).joinedload(User.profile_image),  # profile_image도 eager load
        selectinload(Comment.replies).joinedload(Comment.user).joinedload(User.profile_image),  # 답글의 profile_image도 eager load
        selectinload(Comment.likes),  # 좋아요 관계도 eager load
        selectinload(Comment.replies).selectinload(Comment.likes)  # 답글의 좋아요도 eager load
    ).where(Comment.id == new_comment.id)

    result = await db.execute(query)
    comment_with_relations = result.scalar_one()

    logger.info(f"댓글 생성 성공: comment_id={new_comment.id}")
    return await _build_comment_response(comment_with_relations, user_id)  # 생성한 사용자의 좋아요 여부 확인


async def get_comments_by_post(db: AsyncSession, post_id: int, user_id: Optional[int] = None) -> CommentListResponse:
    """게시글의 댓글 목록 조회"""
    # 게시글 존재 확인
    post_query = select(Post).where(Post.id == post_id)
    post_result = await db.execute(post_query)
    post = post_result.scalar_one_or_none()

    if not post:
        raise PostNotFoundException(post_id)

    # 댓글 조회 (계층 구조로)
    # 모든 댓글을 조회하고 관계를 미리 로드 (lazy loading 방지)
    all_comments_query = select(Comment).options(
        joinedload(Comment.user).joinedload(User.profile_image),  # profile_image도 eager load
        selectinload(Comment.replies).joinedload(Comment.user).joinedload(User.profile_image),  # 답글의 profile_image도 eager load
        selectinload(Comment.likes),  # 좋아요 관계도 eager load
        selectinload(Comment.replies).selectinload(Comment.likes)  # 답글의 좋아요도 eager load
    ).where(
        Comment.post_id == post_id
    ).order_by(Comment.created_at.asc())

    all_comments_result = await db.execute(all_comments_query)
    all_comments = all_comments_result.scalars().unique().all()
    
    # 최상위 댓글만 필터링 (Python에서 필터링)
    comments = [c for c in all_comments if c.parent_comment_id is None]

    comment_responses = []
    for comment in comments:
        comment_responses.append(await _build_comment_response(comment, user_id))

    return CommentListResponse(comments=comment_responses, total=len(comment_responses))


async def update_comment(db: AsyncSession, comment_id: int, user_id: int, comment_data: CommentUpdate) -> CommentResponse:
    """댓글 수정"""
    logger.info(f"댓글 수정 시도: comment_id={comment_id}, user_id={user_id}")

    # 댓글 조회 및 권한 확인
    query = select(Comment).options(
        joinedload(Comment.user).joinedload(User.profile_image),  # profile_image도 eager load
        selectinload(Comment.replies).joinedload(Comment.user).joinedload(User.profile_image),  # 답글의 profile_image도 eager load
        selectinload(Comment.likes),  # 좋아요 관계도 eager load
        selectinload(Comment.replies).selectinload(Comment.likes)  # 답글의 좋아요도 eager load
    ).where(Comment.id == comment_id)

    result = await db.execute(query)
    comment = result.scalar_one_or_none()

    if not comment:
        raise CommentNotFoundException(comment_id)

    if comment.user_id != user_id:
        raise UnauthorizedActionException("댓글 수정")

    # 업데이트
    await db.execute(
        update(Comment).where(Comment.id == comment_id)
        .values(content=comment_data.content)
    )
    await db.commit()

    # 업데이트된 댓글의 post_id를 가져와서 해당 게시글의 모든 댓글을 조회
    # (lazy loading 방지를 위해 모든 관련 댓글을 미리 로드)
    post_id_query = select(Comment.post_id).where(Comment.id == comment_id)
    post_id_result = await db.execute(post_id_query)
    post_id = post_id_result.scalar_one()
    
    # 해당 게시글의 모든 댓글을 조회하고 관계를 미리 로드
    all_comments_query = select(Comment).options(
        joinedload(Comment.user).joinedload(User.profile_image),  # profile_image도 eager load
        selectinload(Comment.replies).joinedload(Comment.user).joinedload(User.profile_image),  # 답글의 profile_image도 eager load
        selectinload(Comment.likes),  # 좋아요 관계도 eager load
        selectinload(Comment.replies).selectinload(Comment.likes)  # 답글의 좋아요도 eager load
    ).where(
        Comment.post_id == post_id
    ).order_by(Comment.created_at.asc())
    
    all_comments_result = await db.execute(all_comments_query)
    all_comments = all_comments_result.scalars().unique().all()
    
    # 업데이트된 댓글 찾기
    updated_comment = next((c for c in all_comments if c.id == comment_id), None)
    if not updated_comment:
        raise CommentNotFoundException(comment_id)

    logger.info(f"댓글 수정 성공: comment_id={comment_id}")
    return await _build_comment_response(updated_comment, user_id)


async def delete_comment(db: AsyncSession, comment_id: int, user_id: int) -> SimpleMessage:
    """댓글 삭제"""
    logger.info(f"댓글 삭제 시도: comment_id={comment_id}, user_id={user_id}")

    # 댓글 존재 및 권한 확인
    query = select(Comment).where(Comment.id == comment_id)
    result = await db.execute(query)
    comment = result.scalar_one_or_none()

    if not comment:
        raise CommentNotFoundException(comment_id)

    if comment.user_id != user_id:
        raise UnauthorizedActionException("댓글 삭제")

    # 댓글 수 감소
    await db.execute(
        update(Post).where(Post.id == comment.post_id)
        .values(comments_count=Post.comments_count - 1)
    )

    # 삭제 실행
    await db.execute(delete(Comment).where(Comment.id == comment_id))
    await db.commit()

    logger.info(f"댓글 삭제 성공: comment_id={comment_id}")
    return SimpleMessage(message="댓글이 성공적으로 삭제되었습니다.")


# Helper Functions

async def _build_comment_response(comment: Comment, user_id: Optional[int] = None) -> CommentResponse:
    """Comment 객체를 CommentResponse로 변환 (재귀적으로 답글 포함)"""
    replies = []
    for reply in comment.replies:
        replies.append(await _build_comment_response(reply, user_id))

    # 좋아요 여부 확인
    # 좋아요 여부 확인 (is_liked=True인 것만 확인)
    is_liked = False
    if user_id and hasattr(comment, 'likes'):
        is_liked = any(like.user_id == user_id and like.is_liked for like in comment.likes)

    # 프로필 이미지 Presigned URL 생성
    profile_image_url = None
    if comment.user.profile_image and comment.user.profile_image.image_url:
        try:
            profile_image_url = await generate_presigned_url(comment.user.profile_image.image_url, expiration=3600)
        except Exception as e:
            logger.warning(f"프로필 이미지 Presigned URL 생성 실패: {comment.user.profile_image.image_url} - {str(e)}")
            profile_image_url = None

    return CommentResponse(
        id=comment.id,
        post_id=comment.post_id,
        user_id=comment.user_id,
        content=comment.content,
        created_at=comment.created_at,
        likes_count=comment.likes_count,
        parent_comment_id=comment.parent_comment_id,
        is_liked=is_liked,
        username=comment.user.username,
        profile_image_url=profile_image_url,
        experience_level=comment.user.experience_level,
        reliability_score=comment.user.reliability_score,
        replies=replies
    )