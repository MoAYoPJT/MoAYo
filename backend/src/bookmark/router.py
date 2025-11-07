"""
북마크 관련 라우터
"""
from fastapi import APIRouter, Depends, status, Query, Body, Path
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List
import logging

from ..database import get_db
from ..auth.models import User
from ..auth.dependencies import get_current_user
from . import schemas, service
from .schemas import BookmarkListResponse, BookmarkStatusResponse

# 로거 설정
logger = logging.getLogger(__name__)

router = APIRouter()


@router.post("/bookmark", status_code=status.HTTP_201_CREATED)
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
        dict: 생성된 북마크 정보
    """
    logger.info(f"북마크 생성 API 호출: user_id={current_user.id}, announcement_id={announcement_id}")
    
    bookmark = await service.create_bookmark(db, current_user.id, announcement_id)
    
    logger.info(f"북마크 생성 완료: user_id={current_user.id}, announcement_id={announcement_id}")
    return {
        "user_id": bookmark.user_id,
        "announcement_id": bookmark.announcement_id,
        "created_at": bookmark.created_at.isoformat(),
        "message": "북마크가 생성되었습니다."
    }


@router.delete("/bookmark/{announcement_id}", status_code=status.HTTP_200_OK)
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
        dict: 삭제 결과 메시지
    """
    logger.info(f"북마크 삭제 API 호출: user_id={current_user.id}, announcement_id={announcement_id}")
    
    await service.delete_bookmark(db, current_user.id, announcement_id)
    
    logger.info(f"북마크 삭제 완료: user_id={current_user.id}, announcement_id={announcement_id}")
    return {
        "message": "북마크가 삭제되었습니다.",
        "user_id": current_user.id,
        "announcement_id": announcement_id
    }


@router.patch("/bookmark/delete", status_code=status.HTTP_200_OK)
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
        dict: 삭제 결과 정보
    """
    logger.info(f"북마크 일괄 삭제 API 호출: user_id={current_user.id}, announcement_ids={request.announcement_ids}")
    
    deleted_count, failed_ids = await service.delete_bookmarks(
        db, 
        current_user.id, 
        request.announcement_ids
    )
    
    logger.info(f"북마크 일괄 삭제 완료: user_id={current_user.id}, deleted={deleted_count}, failed={len(failed_ids)}")
    
    response_message = f"{deleted_count}개의 북마크가 삭제되었습니다."
    if failed_ids:
        response_message += f" ({len(failed_ids)}개의 북마크를 찾을 수 없습니다.)"
    
    return {
        "deleted_count": deleted_count,
        "failed_announcement_ids": failed_ids,
        "message": response_message
    }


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
    
    # 북마크 목록 조회
    bookmarks = await service.get_user_bookmarks(db, current_user.id, page, page_size)
    
    # 전체 개수 조회
    total = await service.get_user_bookmarks_count(db, current_user.id)
    
    logger.info(f"북마크 목록 조회 완료: user_id={current_user.id}, count={len(bookmarks)}, total={total}")
    
    # 북마크와 공지사항 정보를 결합한 응답 생성
    bookmark_list = []
    for bookmark in bookmarks:
        if bookmark.announcement:
            bookmark_list.append(schemas.BookmarkResponse(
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
            bookmark_list.append(schemas.BookmarkResponse(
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
        meta=schemas.BookmarkPaginationMeta(
            page=page,
            page_size=page_size,
            total=total
        )
    )