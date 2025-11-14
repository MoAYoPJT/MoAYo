"""
커뮤니티 서비스 로직 - 좋아요 관련
"""
import logging

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, update, delete

from ..models import Post, Comment, PostLike, CommentLike
from ..schemas import PostLikeResponse, CommentLikeResponse, SimpleMessage
from ..exceptions import (
    PostNotFoundException, CommentNotFoundException,
    PostLikeAlreadyExistsException, CommentLikeAlreadyExistsException
)

logger = logging.getLogger(__name__)


# Like Operations

async def like_post(db: AsyncSession, post_id: int, user_id: int) -> PostLikeResponse:
    """게시글 좋아요"""
    logger.info(f"게시글 좋아요 시도: post_id={post_id}, user_id={user_id}")

    # 게시글 존재 확인
    post_query = select(Post).where(Post.id == post_id)
    post_result = await db.execute(post_query)
    post = post_result.scalar_one_or_none()

    if not post:
        raise PostNotFoundException(post_id)

    # 이미 좋아요했는지 확인
    like_query = select(PostLike).where(
        PostLike.post_id == post_id,
        PostLike.user_id == user_id
    )
    like_result = await db.execute(like_query)
    existing_like = like_result.scalar_one_or_none()

    if existing_like:
        raise PostLikeAlreadyExistsException(post_id)

    # 좋아요 생성 및 게시글 좋아요 수 증가 (단일 트랜잭션)
    new_like = PostLike(post_id=post_id, user_id=user_id)
    db.add(new_like)

    # 게시글 좋아요 수 증가
    await db.execute(
        update(Post).where(Post.id == post_id)
        .values(likes_count=Post.likes_count + 1)
    )

    await db.commit()
    await db.refresh(new_like)

    logger.info(f"게시글 좋아요 성공: post_id={post_id}, user_id={user_id}")
    return PostLikeResponse(
        post_id=new_like.post_id,
        user_id=new_like.user_id,
        created_at=new_like.created_at
    )


async def unlike_post(db: AsyncSession, post_id: int, user_id: int) -> SimpleMessage:
    """게시글 좋아요 취소"""
    logger.info(f"게시글 좋아요 취소 시도: post_id={post_id}, user_id={user_id}")

    # Check if like exists
    existing_like = await db.execute(
        select(PostLike).where(
            PostLike.post_id == post_id,
            PostLike.user_id == user_id
        )
    )
    if not existing_like.scalar_one_or_none():
        raise PostNotFoundException(post_id)  # 좋아요가 없으면 게시글이 없는 것으로 처리

    # 좋아요 삭제 및 게시글 좋아요 수 감소 (단일 트랜잭션)
    await db.execute(
        delete(PostLike).where(
            PostLike.post_id == post_id,
            PostLike.user_id == user_id
        )
    )

    # 게시글 좋아요 수 감소
    await db.execute(
        update(Post).where(Post.id == post_id)
        .values(likes_count=Post.likes_count - 1)
    )
    await db.commit()

    logger.info(f"게시글 좋아요 취소 성공: post_id={post_id}, user_id={user_id}")
    return SimpleMessage(message="좋아요가 취소되었습니다.")


async def like_comment(db: AsyncSession, comment_id: int, user_id: int) -> CommentLikeResponse:
    """댓글 좋아요"""
    logger.info(f"댓글 좋아요 시도: comment_id={comment_id}, user_id={user_id}")

    # 댓글 존재 확인
    comment_query = select(Comment).where(Comment.id == comment_id)
    comment_result = await db.execute(comment_query)
    comment = comment_result.scalar_one_or_none()

    if not comment:
        raise CommentNotFoundException(comment_id)

    # 이미 좋아요했는지 확인
    like_query = select(CommentLike).where(
        CommentLike.comment_id == comment_id,
        CommentLike.user_id == user_id
    )
    like_result = await db.execute(like_query)
    existing_like = like_result.scalar_one_or_none()

    if existing_like:
        raise CommentLikeAlreadyExistsException(comment_id)

    # 좋아요 생성 및 댓글 좋아요 수 증가 (단일 트랜잭션)
    new_like = CommentLike(comment_id=comment_id, user_id=user_id)
    db.add(new_like)

    # 댓글 좋아요 수 증가
    await db.execute(
        update(Comment).where(Comment.id == comment_id)
        .values(likes_count=Comment.likes_count + 1)
    )

    await db.commit()
    await db.refresh(new_like)

    logger.info(f"댓글 좋아요 성공: comment_id={comment_id}, user_id={user_id}")
    return CommentLikeResponse(
        comment_id=new_like.comment_id,
        user_id=new_like.user_id,
        created_at=new_like.created_at
    )


async def unlike_comment(db: AsyncSession, comment_id: int, user_id: int) -> SimpleMessage:
    """댓글 좋아요 취소"""
    logger.info(f"댓글 좋아요 취소 시도: comment_id={comment_id}, user_id={user_id}")

    # Check if like exists
    existing_like = await db.execute(
        select(CommentLike).where(
            CommentLike.comment_id == comment_id,
            CommentLike.user_id == user_id
        )
    )
    if not existing_like.scalar_one_or_none():
        raise CommentNotFoundException(comment_id)  # 좋아요가 없으면 댓글이 없는 것으로 처리

    # 좋아요 삭제 및 댓글 좋아요 수 감소 (단일 트랜잭션)
    await db.execute(
        delete(CommentLike).where(
            CommentLike.comment_id == comment_id,
            CommentLike.user_id == user_id
        )
    )

    # 댓글 좋아요 수 감소
    await db.execute(
        update(Comment).where(Comment.id == comment_id)
        .values(likes_count=Comment.likes_count - 1)
    )
    await db.commit()

    logger.info(f"댓글 좋아요 취소 성공: comment_id={comment_id}, user_id={user_id}")
    return SimpleMessage(message="좋아요가 취소되었습니다.")