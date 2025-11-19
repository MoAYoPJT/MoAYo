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
from ..utils import update_reliability_score_for_likes

logger = logging.getLogger(__name__)


# Like Operations

async def like_post(db: AsyncSession, post_id: int, user_id: int) -> PostLikeResponse:
    """게시글 좋아요 (is_liked 토글 방식)"""
    logger.info(f"게시글 좋아요 시도: post_id={post_id}, user_id={user_id}")

    # 게시글 존재 확인
    post_query = select(Post).where(Post.id == post_id)
    post_result = await db.execute(post_query)
    post = post_result.scalar_one_or_none()

    if not post:
        raise PostNotFoundException(post_id)

    # 기존 좋아요 레코드 확인
    like_query = select(PostLike).where(
        PostLike.post_id == post_id,
        PostLike.user_id == user_id
    )
    like_result = await db.execute(like_query)
    existing_like = like_result.scalar_one_or_none()

    # 이전 좋아요 수 저장 (신뢰도 점수 계산용)
    previous_likes_count = post.likes_count

    if existing_like:
        # 이미 레코드가 있는 경우: is_liked가 False면 True로 변경
        if not existing_like.is_liked:
            existing_like.is_liked = True
            # 게시글 좋아요 수 증가
            await db.execute(
                update(Post).where(Post.id == post_id)
                .values(likes_count=Post.likes_count + 1)
            )
            await db.commit()
            await db.refresh(existing_like)
            await db.refresh(post)
            
            # 신뢰도 점수 증가는 하지 않음 (이미 최초 좋아요 시 점수가 증가했으므로)
            # 재활성화는 점수 증가를 유발하지 않음
            
            logger.info(f"게시글 좋아요 재활성화: post_id={post_id}, user_id={user_id}")
            return PostLikeResponse(
                post_id=existing_like.post_id,
                user_id=existing_like.user_id,
                created_at=existing_like.created_at
            )
        else:
            # 이미 좋아요가 활성화된 상태
            raise PostLikeAlreadyExistsException(post_id)
    else:
        # 최초 좋아요: 새 레코드 생성 (이 경우에만 점수 증가)
        new_like = PostLike(post_id=post_id, user_id=user_id, is_liked=True)
        db.add(new_like)

        # 게시글 좋아요 수 증가
        await db.execute(
            update(Post).where(Post.id == post_id)
            .values(likes_count=Post.likes_count + 1)
        )

        await db.commit()
        await db.refresh(new_like)
        await db.refresh(post)
        
        # 신뢰도 점수 증가 확인 (최초 좋아요일 때만)
        await update_reliability_score_for_likes(
            db, post.user_id, previous_likes_count, post.likes_count
        )

        logger.info(f"게시글 좋아요 성공: post_id={post_id}, user_id={user_id}")
        return PostLikeResponse(
            post_id=new_like.post_id,
            user_id=new_like.user_id,
            created_at=new_like.created_at
        )


async def unlike_post(db: AsyncSession, post_id: int, user_id: int) -> SimpleMessage:
    """게시글 좋아요 취소 (is_liked를 False로 변경)"""
    logger.info(f"게시글 좋아요 취소 시도: post_id={post_id}, user_id={user_id}")

    # 게시글 존재 확인
    post_query = select(Post).where(Post.id == post_id)
    post_result = await db.execute(post_query)
    post = post_result.scalar_one_or_none()

    if not post:
        raise PostNotFoundException(post_id)

    # 기존 좋아요 레코드 확인
    like_query = select(PostLike).where(
        PostLike.post_id == post_id,
        PostLike.user_id == user_id
    )
    like_result = await db.execute(like_query)
    existing_like = like_result.scalar_one_or_none()

    if not existing_like or not existing_like.is_liked:
        raise PostNotFoundException(post_id)  # 좋아요가 없거나 이미 취소된 상태

    # is_liked를 False로 변경 및 게시글 좋아요 수 감소
    existing_like.is_liked = False
    await db.execute(
        update(Post).where(Post.id == post_id)
        .values(likes_count=Post.likes_count - 1)
    )
    await db.commit()

    logger.info(f"게시글 좋아요 취소 성공: post_id={post_id}, user_id={user_id}")
    return SimpleMessage(message="좋아요가 취소되었습니다.")


async def like_comment(db: AsyncSession, comment_id: int, user_id: int) -> CommentLikeResponse:
    """댓글 좋아요 (is_liked 토글 방식)"""
    logger.info(f"댓글 좋아요 시도: comment_id={comment_id}, user_id={user_id}")

    # 댓글 존재 확인
    comment_query = select(Comment).where(Comment.id == comment_id)
    comment_result = await db.execute(comment_query)
    comment = comment_result.scalar_one_or_none()

    if not comment:
        raise CommentNotFoundException(comment_id)

    # 기존 좋아요 레코드 확인
    like_query = select(CommentLike).where(
        CommentLike.comment_id == comment_id,
        CommentLike.user_id == user_id
    )
    like_result = await db.execute(like_query)
    existing_like = like_result.scalar_one_or_none()

    # 이전 좋아요 수 저장 (신뢰도 점수 계산용)
    previous_likes_count = comment.likes_count

    if existing_like:
        # 이미 레코드가 있는 경우: is_liked가 False면 True로 변경
        if not existing_like.is_liked:
            existing_like.is_liked = True
            # 댓글 좋아요 수 증가
            await db.execute(
                update(Comment).where(Comment.id == comment_id)
                .values(likes_count=Comment.likes_count + 1)
            )
            await db.commit()
            await db.refresh(existing_like)
            await db.refresh(comment)
            
            # 신뢰도 점수 증가는 하지 않음 (이미 최초 좋아요 시 점수가 증가했으므로)
            # 재활성화는 점수 증가를 유발하지 않음
            
            logger.info(f"댓글 좋아요 재활성화: comment_id={comment_id}, user_id={user_id}")
            return CommentLikeResponse(
                comment_id=existing_like.comment_id,
                user_id=existing_like.user_id,
                created_at=existing_like.created_at
            )
        else:
            # 이미 좋아요가 활성화된 상태
            raise CommentLikeAlreadyExistsException(comment_id)
    else:
        # 최초 좋아요: 새 레코드 생성 (이 경우에만 점수 증가)
        new_like = CommentLike(comment_id=comment_id, user_id=user_id, is_liked=True)
        db.add(new_like)

        # 댓글 좋아요 수 증가
        await db.execute(
            update(Comment).where(Comment.id == comment_id)
            .values(likes_count=Comment.likes_count + 1)
        )

        await db.commit()
        await db.refresh(new_like)
        await db.refresh(comment)
        
        # 신뢰도 점수 증가 확인 (최초 좋아요일 때만)
        await update_reliability_score_for_likes(
            db, comment.user_id, previous_likes_count, comment.likes_count
        )

        logger.info(f"댓글 좋아요 성공: comment_id={comment_id}, user_id={user_id}")
        return CommentLikeResponse(
            comment_id=new_like.comment_id,
            user_id=new_like.user_id,
            created_at=new_like.created_at
        )


async def unlike_comment(db: AsyncSession, comment_id: int, user_id: int) -> SimpleMessage:
    """댓글 좋아요 취소 (is_liked를 False로 변경)"""
    logger.info(f"댓글 좋아요 취소 시도: comment_id={comment_id}, user_id={user_id}")

    # 댓글 존재 확인
    comment_query = select(Comment).where(Comment.id == comment_id)
    comment_result = await db.execute(comment_query)
    comment = comment_result.scalar_one_or_none()

    if not comment:
        raise CommentNotFoundException(comment_id)

    # 기존 좋아요 레코드 확인
    like_query = select(CommentLike).where(
        CommentLike.comment_id == comment_id,
        CommentLike.user_id == user_id
    )
    like_result = await db.execute(like_query)
    existing_like = like_result.scalar_one_or_none()

    if not existing_like or not existing_like.is_liked:
        raise CommentNotFoundException(comment_id)  # 좋아요가 없거나 이미 취소된 상태

    # is_liked를 False로 변경 및 댓글 좋아요 수 감소
    existing_like.is_liked = False
    await db.execute(
        update(Comment).where(Comment.id == comment_id)
        .values(likes_count=Comment.likes_count - 1)
    )
    await db.commit()

    logger.info(f"댓글 좋아요 취소 성공: comment_id={comment_id}, user_id={user_id}")
    return SimpleMessage(message="좋아요가 취소되었습니다.")