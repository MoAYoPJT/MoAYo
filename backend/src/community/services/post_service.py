"""
커뮤니티 서비스 로직 - 게시글 관련
"""
import logging
from typing import Optional, List, Union
from datetime import datetime

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func, update, delete, and_, or_
from sqlalchemy.orm import joinedload, selectinload

from fastapi import UploadFile

from ..models import Post, Topic, Comment, PostAttachment
from ...auth.models import User
from ...aws.s3_service import upload_post_attachment, generate_presigned_url, extract_s3_key_from_url
from ..schemas import (
    PostCreate, PostUpdate, PostResponse, PostListResponse, PostPaginationMeta, SimpleMessage, PostAttachmentResponse
)
from ..constants import PostSearchType, PostSortType
from ..exceptions import (
    PostNotFoundException, TopicNotFoundException, UnauthorizedActionException, FileUploadException
)
from sqlalchemy import select

logger = logging.getLogger(__name__)


# Post CRUD Operations

async def create_post(db: AsyncSession, user_id: int, post_data: PostCreate, attachments: Optional[List[UploadFile]] = None, size_limit: int = 100 * 1024 * 1024) -> PostResponse:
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
        announcement_id=post_data.announcement_id
    )

    db.add(new_post)
    await db.flush()  # ID 생성

    # 첨부파일 처리 (attachments가 제공된 경우)
    if attachments:
        attachments_data = await process_attachments(attachments, new_post.id, size_limit)
        for attachment_data in attachments_data:
            attachment = PostAttachment(
                post_id=new_post.id,
                file_url=attachment_data['file_url'],
                filename=attachment_data.get('filename'),
                file_type=attachment_data.get('file_type', 'image'),
                content_type=attachment_data.get('content_type'),
                file_size=attachment_data.get('file_size')
            )
            db.add(attachment)
    await db.commit()

    # 관계를 포함해서 게시글 다시 조회 (lazy loading 방지)
    query = select(Post).options(
        joinedload(Post.topic),
        joinedload(Post.user).joinedload(User.profile_image),
        joinedload(Post.announcement),
        selectinload(Post.attachments),
        selectinload(Post.likes)
    ).where(Post.id == new_post.id)

    result = await db.execute(query)
    post_with_relations = result.scalar_one()

    logger.info(f"게시글 생성 성공: post_id={new_post.id}")
    return await _build_post_response(post_with_relations, user_id)


async def get_post(db: AsyncSession, post_id: int, current_user_id: Optional[int] = None) -> PostResponse:
    """게시글 조회 (조회수 증가)"""
    from src.auth.models import User
    query = select(Post).options(
        joinedload(Post.topic),
        joinedload(Post.user).joinedload(User.profile_image),
        joinedload(Post.announcement),
        selectinload(Post.comments).joinedload(Comment.user).joinedload(User.profile_image),
        selectinload(Post.comments).selectinload(Comment.replies).joinedload(Comment.user).joinedload(User.profile_image),
        selectinload(Post.comments).selectinload(Comment.likes),
        selectinload(Post.comments).selectinload(Comment.replies).selectinload(Comment.likes),
        selectinload(Post.attachments),
        selectinload(Post.likes)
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

    return await _build_post_response(post, current_user_id)


async def get_posts_paginated(
    db: AsyncSession,
    page: int = 1,
    page_size: int = 10,
    topic_id: Optional[int] = None,
    current_user_id: Optional[int] = None
) -> PostListResponse:
    """게시글 목록 조회 (페이지네이션)"""
    query = select(Post).options(
        joinedload(Post.topic),
        joinedload(Post.user).joinedload(User.profile_image),
        joinedload(Post.announcement),
        selectinload(Post.attachments),
        selectinload(Post.likes)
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
        post_responses.append(await _build_post_response(post,current_user_id))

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
        joinedload(Post.announcement),
        selectinload(Post.attachments),   # 추가
        selectinload(Post.likes)          # 추가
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
        post_responses.append(await _build_post_response(post, user_id))

    meta = PostPaginationMeta(page=page, page_size=page_size, total=total)
    return PostListResponse(posts=post_responses, meta=meta)

async def search_posts(
    db: AsyncSession,
    find: str = "",
    page: int = 1,
    page_size: int = 10,
    topic_id: Optional[int] = None,
    sort_by: PostSortType = PostSortType.RECENT,  # recent|views|likes|comments
    search_type: PostSearchType = PostSearchType.TITLE_AND_CONTENT,
) -> PostListResponse:
    """게시글 검색 (전체/토픽별) - 제목/본문/제목+본문 검색, 최신순/인기순 정렬, PostResponse로 반환"""
    filters = []
    if topic_id:
        filters.append(Post.topic_id == topic_id)

    keyword = find.strip()
    if keyword:
        pattern = f"%{keyword}%"
        if search_type == PostSearchType.TITLE:
            filters.append(Post.title.ilike(pattern))
        elif search_type == PostSearchType.CONTENT:
            filters.append(Post.content.ilike(pattern))
        else:  # TITLE_AND_CONTENT
            filters.append(or_(Post.title.ilike(pattern), Post.content.ilike(pattern)))

    combined = and_(*filters) if filters else and_()

    # total count
    count_stmt = select(func.count()).select_from(Post).where(combined)
    total = (await db.execute(count_stmt)).scalar() or 0

    # order
    if sort_by == PostSortType.VIEWS:
        order_cols = [Post.views_count.desc(), Post.created_at.desc()]
    elif sort_by == PostSortType.LIKES:
        order_cols = [Post.likes_count.desc(), Post.created_at.desc()]
    elif sort_by == PostSortType.COMMENTS:
        order_cols = [Post.comments_count.desc(), Post.created_at.desc()]
    else:  # recent
        order_cols = [Post.created_at.desc()]

    query = (
        select(Post)
        .options(
            joinedload(Post.topic),
            joinedload(Post.user).joinedload(User.profile_image),
            joinedload(Post.announcement),
            selectinload(Post.attachments),
            selectinload(Post.likes),
        )
        .where(combined)
        .order_by(*order_cols)
        .offset((page - 1) * page_size)
        .limit(page_size)
    )
    posts = (await db.execute(query)).scalars().all()

    # build responses with existing helper
    post_responses: list[PostResponse] = []
    for post in posts:
        post_responses.append(await _build_post_response(post, None))

    return PostListResponse(
        posts=post_responses,
        meta=PostPaginationMeta(page=page, page_size=page_size, total=total),
    )

async def update_post(db: AsyncSession, post_id: int, user_id: int, post_data: PostUpdate, insert_files: Optional[List[UploadFile]] = None, delete_files: Optional[List[int]] = None, size_limit: int = 100 * 1024 * 1024) -> PostResponse:
    """게시글 수정"""
    logger.info(f"게시글 수정 시도: post_id={post_id}, user_id={user_id}")

    # 게시글 조회 및 권한 확인
    query = select(Post).options(
        joinedload(Post.topic),
        joinedload(Post.user).joinedload(User.profile_image),  # profile_image도 eager load
        joinedload(Post.announcement),
        selectinload(Post.attachments),  # attachments도 eager load
        selectinload(Post.likes)  # likes도 eager load
    ).where(Post.id == post_id)

    result = await db.execute(query)
    post = result.scalar_one_or_none()

    if not post:
        raise PostNotFoundException(post_id)

    if post.user_id != user_id:
        raise UnauthorizedActionException("게시글 수정")

    # 주제 존재 확인 (선택적)
    if post_data.topic_id is not None:
        topic_query = select(Topic).where(Topic.id == post_data.topic_id)
        topic_result = await db.execute(topic_query)
        topic = topic_result.scalar_one_or_none()

        if not topic:
            raise TopicNotFoundException(post_data.topic_id)

    # 공지사항 존재 확인 (선택적)
    if post_data.announcement_id is not None:
        from src.announcements.models import Announcement
        announcement_query = select(Announcement).where(Announcement.id == post_data.announcement_id)
        announcement_result = await db.execute(announcement_query)
        announcement = announcement_result.scalar_one_or_none()

        if not announcement:
            from fastapi import HTTPException
            raise HTTPException(status_code=404, detail="Announcement not found")

    # 업데이트할 필드 설정
    update_data = {}
    if post_data.topic_id is not None:
        update_data['topic_id'] = post_data.topic_id
    if post_data.title is not None:
        update_data['title'] = post_data.title
    if post_data.content is not None:
        update_data['content'] = post_data.content
    update_data['announcement_id'] = post_data.announcement_id    
    if update_data:
        update_data['is_edited'] = True

    # 첨부파일 처리
    # 삭제할 파일 검증 및 삭제
    if delete_files:
        # 삭제할 파일이 해당 게시글의 첨부파일인지 확인
        existing_attachments = await db.execute(
            select(PostAttachment.id).where(
                PostAttachment.post_id == post_id,
                PostAttachment.id.in_(delete_files)
            )
        )
        existing_ids = {row[0] for row in existing_attachments.fetchall()}
        invalid_ids = set(delete_files) - existing_ids
        if invalid_ids:
            from fastapi import HTTPException
            raise HTTPException(status_code=400, detail=f"Invalid attachment IDs to delete: {list(invalid_ids)}")

        # 유효한 파일들 삭제
        await db.execute(
            delete(PostAttachment).where(
                PostAttachment.post_id == post_id,
                PostAttachment.id.in_(delete_files)
            )
        )
        await db.commit()

    # 새 파일 추가
    if insert_files:
        attachments_data = await process_attachments(insert_files, post_id, size_limit)
        for attachment_data in attachments_data:
            attachment = PostAttachment(
                post_id=post_id,
                file_url=attachment_data['file_url'],
                filename=attachment_data.get('filename'),
                file_type=attachment_data.get('file_type', 'image'),
                content_type=attachment_data.get('content_type'),
                file_size=attachment_data.get('file_size')
            )
            db.add(attachment)
        await db.commit()

    if update_data:
        await db.execute(
            update(Post).where(Post.id == post_id).values(**update_data)
        )
        await db.commit()

        # 업데이트된 게시글 다시 조회
        result = await db.execute(query)
        post = result.scalar_one_or_none()

    # 게시글 다시 조회 (첨부파일 포함)
    result = await db.execute(
        select(Post).options(
            joinedload(Post.topic),
            joinedload(Post.user).joinedload(User.profile_image),  # profile_image도 eager load
            joinedload(Post.announcement),
            selectinload(Post.attachments),
            selectinload(Post.likes)
        ).where(Post.id == post_id)
    )
    updated_post = result.scalar_one_or_none()

    if not updated_post:
        raise PostNotFoundException(post_id)

    logger.info(f"게시글 수정 성공: post_id={post_id}")
    return await _build_post_response(updated_post, user_id)


async def add_attachments_to_post(db: AsyncSession, post_id: int, attachments_data: List[dict]) -> None:
    """기존 게시글에 첨부파일을 추가합니다."""
    if not attachments_data:
        return

    for attachment_data in attachments_data:
        attachment = PostAttachment(
            post_id=post_id,
            file_url=attachment_data['file_url'],
            filename=attachment_data.get('filename'),
            file_type=attachment_data.get('file_type', 'image'),
            content_type=attachment_data.get('content_type'),
            file_size=attachment_data.get('file_size')
        )
        db.add(attachment)
    await db.commit()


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


async def process_attachments(attachments: List[UploadFile], post_id: int, size_limit: int = 100 * 1024 * 1024) -> List[dict]:
    """첨부파일을 처리하여 S3에 업로드하고 데이터 리스트를 반환"""
    attachments_data = []
    for file in attachments:
        # 이미지 파일만 허용
        if not file.content_type or not file.content_type.startswith('image/'):
            raise FileUploadException(file.filename, "이미지 파일만 업로드 가능합니다")

        # 파일 크기 제한
        file.file.seek(0, 2)  # 파일 끝으로 이동
        file_size = file.file.tell()
        file.file.seek(0)  # 다시 시작으로 이동

        if file_size > size_limit:
            max_mb = size_limit // (1024 * 1024)
            raise FileUploadException(file.filename, f"파일 크기가 너무 큽니다 (최대 {max_mb}MB)")

        # S3 업로드
        try:
            file_url = await upload_post_attachment(
                file_obj=file.file,
                prefix_id=post_id,
                filename=file.filename,
                content_type=file.content_type
            )
            # S3 키 추출 (전체 URL 대신 키만 저장)
            s3_key = extract_s3_key_from_url(file_url)
            if not s3_key:
                raise FileUploadException(file.filename, "S3 키 추출 실패")
        except Exception as e:
            logger.error(f"파일 업로드 실패: {file.filename} - {str(e)}")
            raise FileUploadException(file.filename, f"파일 업로드 실패: {str(e)}")

        attachments_data.append({
            'file_url': s3_key,  # S3 키 저장
            'filename': file.filename,
            'file_type': 'image',
            'content_type': file.content_type,
            'file_size': file_size
        })

    return attachments_data


# Helper Functions

async def _build_post_response(post: Post, current_user_id: Optional[int] = None) -> PostResponse:
    """Post 객체를 PostResponse로 변환"""

    announcement_title = None
    announcement_content = None
    announcement_summary = None
    announcement_thumbnail_url = None
    announcement_type = None
    if post.announcement:
        announcement_title = post.announcement.title
        announcement_content = post.announcement.content_text
        announcement_summary = post.announcement.summary
        announcement_thumbnail_url = post.announcement.thumbnail_url
        announcement_type = post.announcement.announcement_type

    # 첨부파일 정보 구성 (Presigned URL 생성)
    attachments = []
    if hasattr(post, 'attachments') and post.attachments:
        for attachment in post.attachments:
            # Presigned URL 생성
            presigned_url = None
            try:
                presigned_url = await generate_presigned_url(attachment.file_url, expiration=3600)
            except Exception as e:
                logger.warning(f"첨부파일 Presigned URL 생성 실패: {attachment.file_url} - {str(e)}")
                # 실패 시 None으로 유지

            attachments.append(
                PostAttachmentResponse(
                    id=attachment.id,
                    file_url=presigned_url,  # Presigned URL 반환
                    filename=attachment.filename,
                    file_type=attachment.file_type,
                    content_type=attachment.content_type,
                    file_size=attachment.file_size,
                    created_at=attachment.created_at  # type: ignore
                )
            )

    # 좋아요 여부 확인 (is_liked=True인 것만 확인)
    is_liked = False
    if current_user_id and hasattr(post, 'likes'):
        is_liked = any(like.user_id == current_user_id and like.is_liked for like in post.likes)

    # 프로필 이미지 Presigned URL 생성
    profile_image_url = None
    if post.user.profile_image and post.user.profile_image.image_url:
        try:
            profile_image_url = await generate_presigned_url(post.user.profile_image.image_url, expiration=3600)
        except Exception as e:
            logger.warning(f"프로필 이미지 Presigned URL 생성 실패: {post.user.profile_image.image_url} - {str(e)}")
            profile_image_url = None

    return PostResponse(
        id=post.id,
        topic_id=post.topic_id,
        user_id=post.user_id,
        title=post.title,
        content=post.content,
        attachments=attachments,
        created_at=post.created_at,  # type: ignore
        likes_count=post.likes_count,
        comments_count=post.comments_count,
        views_count=post.views_count,
        is_notice=post.is_notice,
        is_edited=post.is_edited,
        is_liked=is_liked,
        username=post.user.username,
        profile_image_url=profile_image_url,
        experience_level=post.user.experience_level,
        reliability_score=post.user.reliability_score,
        topic_name=post.topic.name,
        announcement_id=post.announcement_id,
        announcement_type=announcement_type,
        announcement_title=announcement_title,
        announcement_content=announcement_content,
        announcement_summary=announcement_summary,
        announcement_thumbnail_url=announcement_thumbnail_url
    )
