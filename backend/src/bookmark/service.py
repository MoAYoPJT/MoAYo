"""
북마크 서비스 로직
"""
from typing import Optional, List
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import joinedload
import logging

from .models import Bookmark
from src.announcements.models import Announcement
from .schemas import BookmarkListResponse, BookmarkResponse, BookmarkPaginationMeta, BookmarkCreateResponse, SimpleMessage, BulkDeleteBookmarkResponse
from .exceptions import BookmarkNotFoundException, BookmarkAlreadyExistsException

logger = logging.getLogger(__name__)


async def get_bookmark(
    db: AsyncSession,
    user_id: int,
    announcement_id: int
) -> Optional[Bookmark]:
    """
    특정 북마크 조회
    
    Args:
        db: 데이터베이스 세션
        user_id: 사용자 ID
        announcement_id: 공지사항 ID
        
    Returns:
        Optional[Bookmark]: 북마크 객체 또는 None
    """
    query = select(Bookmark).where(
        Bookmark.user_id == user_id,
        Bookmark.announcement_id == announcement_id
    )
    result = await db.execute(query)
    return result.scalar_one_or_none()


async def create_bookmark(
    db: AsyncSession,
    user_id: int,
    announcement_id: int
) -> BookmarkCreateResponse:
    """
    북마크 생성
    
    Args:
        db: 데이터베이스 세션
        user_id: 사용자 ID
        announcement_id: 공지사항 ID
        
    Returns:
        BookmarkCreateResponse: 생성된 북마크 정보와 메시지
        
    Raises:
        IntegrityError: 중복 북마크 시도
        BookmarkNotFoundException: 공지사항이 존재하지 않을 때
    """
    logger.info(f"북마크 생성 시도: user_id={user_id}, announcement_id={announcement_id}")
    
    try:
        # 공지사항이 존재하는지 확인
        announcement_query = select(Announcement).where(Announcement.id == announcement_id)
        announcement_result = await db.execute(announcement_query)
        announcement = announcement_result.scalar_one_or_none()
        
        if not announcement:
            raise BookmarkNotFoundException(announcement_id)
        
        # 이미 북마크가 있는지 확인
        existing_bookmark = await get_bookmark(db, user_id, announcement_id)
        if existing_bookmark:
            raise BookmarkAlreadyExistsException(announcement_id)
        
        # 북마크 생성
        new_bookmark = Bookmark(
            user_id=user_id,
            announcement_id=announcement_id
        )
        db.add(new_bookmark)
        await db.commit()
        await db.refresh(new_bookmark)
        
        logger.info(f"북마크 생성 성공: user_id={user_id}, announcement_id={announcement_id}")
        return BookmarkCreateResponse(
            user_id=new_bookmark.user_id,
            announcement_id=new_bookmark.announcement_id,
            created_at=new_bookmark.created_at,
            message="북마크가 성공적으로 생성되었습니다."
        )
        
    except IntegrityError as e:
        await db.rollback()
        logger.error(f"북마크 생성 중 무결성 오류: {e}")
        raise BookmarkAlreadyExistsException(announcement_id)
    except Exception as e:
        await db.rollback()
        logger.error(f"북마크 생성 중 예상치 못한 오류: {e}")
        raise


async def delete_bookmark(
    db: AsyncSession,
    user_id: int,
    announcement_id: int
) -> SimpleMessage:
    """
    북마크 삭제
    
    Args:
        db: 데이터베이스 세션
        user_id: 사용자 ID
        announcement_id: 공지사항 ID
        
    Returns:
        SimpleMessage: 삭제 결과 메시지
        
    Raises:
        BookmarkNotFoundException: 북마크를 찾을 수 없을 때
    """
    logger.info(f"북마크 삭제 시도: user_id={user_id}, announcement_id={announcement_id}")
    
    bookmark = await get_bookmark(db, user_id, announcement_id)
    if not bookmark:
        raise BookmarkNotFoundException(announcement_id)
    
    await db.delete(bookmark)
    await db.commit()
    
    logger.info(f"북마크 삭제 성공: user_id={user_id}, announcement_id={announcement_id}")
    return SimpleMessage(message="북마크가 성공적으로 삭제되었습니다.")


async def delete_bookmarks(
    db: AsyncSession,
    user_id: int,
    announcement_ids: List[int]
) -> BulkDeleteBookmarkResponse:
    """
    북마크 일괄 삭제
    
    Args:
        db: 데이터베이스 세션
        user_id: 사용자 ID
        announcement_ids: 삭제할 공지사항 ID 목록
        
    Returns:
        BulkDeleteBookmarkResponse: 삭제 결과 정보
    """
    logger.info(f"북마크 일괄 삭제 시도: user_id={user_id}, announcement_ids={announcement_ids}")
    
    if not announcement_ids:
        return BulkDeleteBookmarkResponse(
            deleted_count=0,
            failed_announcement_ids=[],
            message="삭제할 북마크 ID가 제공되지 않았습니다."
        )
    
    # 존재하는 북마크 확인 및 삭제
    query = select(Bookmark).where(
        Bookmark.user_id == user_id,
        Bookmark.announcement_id.in_(announcement_ids)
    )
    
    result = await db.execute(query)
    bookmarks = result.scalars().all()
    
    deleted_count = 0
    deleted_ids = set()
    
    for bookmark in bookmarks:
        await db.delete(bookmark)
        deleted_ids.add(bookmark.announcement_id)
        deleted_count += 1
    
    await db.commit()
    
    # 삭제 실패한 ID (요청한 ID 중 실제로 삭제되지 않은 것들)
    failed_ids = [aid for aid in announcement_ids if aid not in deleted_ids]
    
    response_message = f"{deleted_count}개의 북마크가 삭제되었습니다."
    if failed_ids:
        response_message += f" ({len(failed_ids)}개의 북마크를 찾을 수 없습니다.)"
    
    logger.info(f"북마크 일괄 삭제 완료: user_id={user_id}, deleted={deleted_count}, failed={len(failed_ids)}")
    
    return BulkDeleteBookmarkResponse(
        deleted_count=deleted_count,
        failed_announcement_ids=failed_ids,
        message=response_message
    )


async def get_user_bookmarks(
    db: AsyncSession,
    user_id: int,
    page: int = 1,
    page_size: int = 10
) -> List[Bookmark]:
    """
    사용자의 북마크 목록 조회 (공지사항 정보 포함)
    
    Args:
        db: 데이터베이스 세션
        user_id: 사용자 ID
        page: 페이지 번호
        page_size: 페이지 크기
        
    Returns:
        List[Bookmark]: 공지사항 정보가 포함된 북마크 목록
    """
    
    # offset 계산 (announcements와 동일한 방식)
    offset = (page - 1) * page_size
    
    # 목록 조회
    query = (
        select(Bookmark)
        .where(Bookmark.user_id == user_id)
        .options(joinedload(Bookmark.announcement))  # 공지사항 정보 로드
        .order_by(Bookmark.created_at.desc())
        .limit(page_size)
        .offset(offset)
    )
    
    result = await db.execute(query)
    # unique()를 사용하여 중복 제거
    return list(result.unique().scalars().all())


async def get_user_bookmarks_count(
    db: AsyncSession,
    user_id: int
) -> int:
    """
    사용자의 북마크 전체 개수 조회
    
    Args:
        db: 데이터베이스 세션
        user_id: 사용자 ID
        
    Returns:
        int: 전체 북마크 개수
    """
    
    count_query = select(func.count()).where(Bookmark.user_id == user_id)
    return (await db.execute(count_query)).scalar_one()


async def get_paginated_user_bookmarks_response(
    db: AsyncSession,
    user_id: int,
    page: int = 1,
    page_size: int = 10
) -> BookmarkListResponse:
    """
    사용자의 북마크 목록을 페이지네이션하여 응답 스키마 형태로 반환합니다.
    
    Args:
        db: 데이터베이스 세션
        user_id: 사용자 ID
        page: 페이지 번호
        page_size: 페이지 크기
        
    Returns:
        BookmarkListResponse: 북마크 목록과 페이징 정보
    """
    logger.info(f"북마크 목록 조회 서비스 호출: user_id={user_id}, page={page}, page_size={page_size}")

    # 북마크 목록 조회
    bookmarks = await get_user_bookmarks(db, user_id, page, page_size)
    
    # 전체 개수 조회
    total = await get_user_bookmarks_count(db, user_id)
    
    logger.info(f"북마크 목록 조회 서비스 완료: user_id={user_id}, count={len(bookmarks)}, total={total}")
    
    # 북마크와 공지사항 정보를 결합한 응답 생성
    bookmark_list = []
    for bookmark in bookmarks:
        if bookmark.announcement:
            bookmark_list.append(BookmarkResponse(
                user_id=bookmark.user_id,
                announcement_id=bookmark.announcement_id,
                created_at=bookmark.created_at,
                title=bookmark.announcement.title,
                summary=bookmark.announcement.summary,
                thumbnail_url=bookmark.announcement.thumbnail_url,
                origin_url=bookmark.announcement.origin_url,
                posted_at=bookmark.announcement.posted_at,
                announcement_type=bookmark.announcement.announcement_type
            ))
        else:
            # 공지사항이 삭제되었거나 없는 경우 (ondelete="CASCADE"로 인해 발생하지 않을 수 있지만, 방어적으로 처리)
            bookmark_list.append(BookmarkResponse(
                user_id=bookmark.user_id,
                announcement_id=bookmark.announcement_id,
                created_at=bookmark.created_at,
                title=None,
                summary=None,
                thumbnail_url=None,
                origin_url=None,
                posted_at=None,
                announcement_type=None
            ))
    
    return BookmarkListResponse(
        bookmarks=bookmark_list,
        meta=BookmarkPaginationMeta(
            page=page,
            page_size=page_size,
            total=total
        )
    )
