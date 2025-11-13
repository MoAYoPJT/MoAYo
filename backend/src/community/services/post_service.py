"""
커뮤니티 서비스 로직 - 게시글 관련
"""
import logging
from typing import Optional, List

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func, update, delete
from sqlalchemy.orm import joinedload, selectinload

from ..models import Post, Topic, Comment
from ...auth.models import User
from ..schemas import (
    PostCreate, PostUpdate, PostResponse, PostListResponse, PostPaginationMeta, SimpleMessage
)
from ..exceptions import (
    PostNotFoundException, TopicNotFoundException, UnauthorizedActionException
)
from sqlalchemy import select

logger = logging.getLogger(__name__)


# Post CRUD Operations

async def create_post(db: AsyncSession, user_id: int, post_data: PostCreate) -> PostResponse:
    """게시글 생성"""
    logger.info(f"게시글 생성 시도: user_id={user_id}, topic_id={post_data.topic_id}")

    # 주제 존재 확인
    topic_query = select(Topic).where(Topic.id == post_data.topic_id)
    topic_result = await db.execute(topic_query)
    topic = topic_result.scalar_one_or_none()

    if not topic:
        raise TopicNotFoundException(post_data.topic_id)

    # 공지사항 존재 확인 (선택적)
    if post_data.announcement_id:
        from src.announcements.models import Announcement
        announcement_query = select(Announcement).where(Announcement.id == post_data.announcement_id)
        announcement_result = await db.execute(announcement_query)
        announcement = announcement_result.scalar_one_or_none()

        if not announcement:
            from fastapi import HTTPException
            raise HTTPException(status_code=404, detail="Announcement not found")

    # 게시글 생성
    new_post = Post(
        topic_id=post_data.topic_id,
        user_id=user_id,
        title=post_data.title,
        content=post_data.content,
        image_url=post_data.image_url,
        announcement_id=post_data.announcement_id
    )

    db.add(new_post)
    await db.commit()
    await db.refresh(new_post)

    # 관계 로드
    await db.refresh(new_post, ['topic', 'user'])

    logger.info(f"게시글 생성 성공: post_id={new_post.id}")
    return await _build_post_response(new_post)


async def get_post(db: AsyncSession, post_id: int) -> PostResponse:
    """게시글 조회 (조회수 증가)"""
    from src.auth.models import User
    query = select(Post).options(
        joinedload(Post.topic),
        joinedload(Post.user).joinedload(User.profile_image),
        joinedload(Post.announcement),
        selectinload(Post.comments).joinedload(Comment.user).joinedload(User.profile_image)
    ).where(Post.id == post_id)

    result = await db.execute(query)
    post = result.scalar_one_or_none()

    if not post:
        raise PostNotFoundException(post_id)

    # 조회수 증가
    await db.execute(
        update(Post).where(Post.id == post_id).values(views_count=Post.views_count + 1)
    )
    await db.commit()
    post.views_count += 1

    return await _build_post_response(post)


async def get_posts_paginated(
    db: AsyncSession,
    page: int = 1,
    page_size: int = 10,
    topic_id: Optional[int] = None
) -> PostListResponse:
    """게시글 목록 조회 (페이지네이션)"""
    query = select(Post).options(
        joinedload(Post.topic),
        joinedload(Post.user).joinedload(User.profile_image),
        joinedload(Post.announcement)
    )

    if topic_id:
        query = query.where(Post.topic_id == topic_id)

    # 전체 개수 조회
    count_query = select(func.count()).select_from(query.subquery())
    total_result = await db.execute(count_query)
    total = total_result.scalar() or 0

    # 페이지네이션 적용
    query = query.offset((page - 1) * page_size).limit(page_size)
    query = query.order_by(Post.is_notice.desc(), Post.created_at.desc())

    result = await db.execute(query)
    posts = result.scalars().all()

    post_responses = []
    for post in posts:
        post_responses.append(await _build_post_response(post))

    meta = PostPaginationMeta(page=page, page_size=page_size, total=total)
    return PostListResponse(posts=post_responses, meta=meta)


async def get_my_posts_paginated(
    db: AsyncSession,
    user_id: int,
    page: int = 1,
    page_size: int = 10
) -> PostListResponse:
    """사용자의 게시글 목록 조회 (페이지네이션)"""
    query = select(Post).options(
        joinedload(Post.topic),
        joinedload(Post.user).joinedload(User.profile_image),
        joinedload(Post.announcement)
    ).where(Post.user_id == user_id)

    # 전체 개수 조회
    count_query = select(func.count()).select_from(query.subquery())
    total_result = await db.execute(count_query)
    total = total_result.scalar() or 0

    # 페이지네이션 적용
    query = query.offset((page - 1) * page_size).limit(page_size)
    query = query.order_by(Post.is_notice.desc(), Post.created_at.desc())

    result = await db.execute(query)
    posts = result.scalars().all()

    post_responses = []
    for post in posts:
        post_responses.append(await _build_post_response(post))

    meta = PostPaginationMeta(page=page, page_size=page_size, total=total)
    return PostListResponse(posts=post_responses, meta=meta)


async def update_post(db: AsyncSession, post_id: int, user_id: int, post_data: PostUpdate) -> PostResponse:
    """게시글 수정"""
    logger.info(f"게시글 수정 시도: post_id={post_id}, user_id={user_id}")

    # 게시글 조회 및 권한 확인
    query = select(Post).options(
        joinedload(Post.topic),
        joinedload(Post.user)
    ).where(Post.id == post_id)

    result = await db.execute(query)
    post = result.scalar_one_or_none()

    if not post:
        raise PostNotFoundException(post_id)

    if post.user_id != user_id:
        raise UnauthorizedActionException("게시글 수정")

    # 업데이트할 필드 설정
    update_data = {}
    if post_data.title is not None:
        update_data['title'] = post_data.title
    if post_data.content is not None:
        update_data['content'] = post_data.content
    if post_data.image_url is not None:
        update_data['image_url'] = post_data.image_url
    if update_data:
        update_data['is_edited'] = True

    if update_data:
        await db.execute(
            update(Post).where(Post.id == post_id).values(**update_data)
        )
        await db.commit()

        # 업데이트된 게시글 다시 조회
        result = await db.execute(query)
        post = result.scalar_one_or_none()

    logger.info(f"게시글 수정 성공: post_id={post_id}")
    return await _build_post_response(post)


async def delete_post(db: AsyncSession, post_id: int, user_id: int) -> SimpleMessage:
    """게시글 삭제"""
    logger.info(f"게시글 삭제 시도: post_id={post_id}, user_id={user_id}")

    # 게시글 존재 및 권한 확인
    query = select(Post).where(Post.id == post_id)
    result = await db.execute(query)
    post = result.scalar_one_or_none()

    if not post:
        raise PostNotFoundException(post_id)

    if post.user_id != user_id:
        raise UnauthorizedActionException("게시글 삭제")

    # 삭제 실행
    await db.execute(delete(Post).where(Post.id == post_id))
    await db.commit()

    logger.info(f"게시글 삭제 성공: post_id={post_id}")
    return SimpleMessage(message="게시글이 성공적으로 삭제되었습니다.")


# Helper Functions

async def _build_post_response(post: Post) -> PostResponse:
    """Post 객체를 PostResponse로 변환"""
    announcement_title = None
    announcement_content = None
    if post.announcement:
        announcement_title = post.announcement.title
        announcement_content = post.announcement.content_text

    return PostResponse(
        id=post.id,
        topic_id=post.topic_id,
        user_id=post.user_id,
        title=post.title,
        content=post.content,
        image_url=post.image_url,
        created_at=post.created_at,
        likes_count=post.likes_count,
        comments_count=post.comments_count,
        views_count=post.views_count,
        is_notice=post.is_notice,
        is_edited=post.is_edited,
        username=post.user.username,
        profile_image_url=post.user.profile_image.image_url if post.user.profile_image else None,
        topic_name=post.topic.name,
        announcement_id=post.announcement_id,
        announcement_title=announcement_title,
        announcement_content=announcement_content
    )