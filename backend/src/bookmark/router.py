"""
북마크 관련 라우터
"""
from fastapi import APIRouter, Depends, status, Query, Body
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List
import logging

from ..database import get_db
from ..auth.models import User
from ..auth.dependencies import get_current_user
from . import schemas, service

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


# @router.delete("/bookmark/{announcement_id}", status_code=status.HTTP_200_OK)
# async def delete_bookmark(
#     announcement_id: int,
#     db: AsyncSession = Depends(get_db),
#     current_user: User = Depends(get_current_user)
# ):
#     """
#     북마크 삭제 (게시글 상세 페이지에서 사용)
#     
#     Args:
#         announcement_id: 북마크 해제할 공지사항 ID
#         db: 데이터베이스 세션
#         current_user: 현재 로그인한 사용자
#         
#     Returns:
#         dict: 삭제 결과 메시지
#     """
#     logger.info(f"북마크 삭제 API 호출: user_id={current_user.id}, announcement_id={announcement_id}")
#     
#     await service.delete_bookmark(db, current_user.id, announcement_id)
#     
#     logger.info(f"북마크 삭제 완료: user_id={current_user.id}, announcement_id={announcement_id}")
#     return {
#         "message": "북마크가 삭제되었습니다.",
#         "user_id": current_user.id,
#         "announcement_id": announcement_id
#     }
#
#
# @router.get("/bookmark", status_code=status.HTTP_200_OK)
# async def get_bookmarks(
#     skip: int = Query(0, ge=0, description="건너뛸 개수"),
#     limit: int = Query(10, ge=1, le=100, description="조회할 개수"),
#     db: AsyncSession = Depends(get_db),
#     current_user: User = Depends(get_current_user)
# ):
#     """
#     북마크 목록 조회 (마이페이지에서 사용)
#     
#     Args:
#         skip: 건너뛸 개수
#         limit: 조회할 개수
#         db: 데이터베이스 세션
#         current_user: 현재 로그인한 사용자
#         
#     Returns:
#         dict: 북마크 목록과 페이징 정보
#     """
#     logger.info(f"북마크 목록 조회 API 호출: user_id={current_user.id}, skip={skip}, limit={limit}")
#     
#     bookmarks = await service.get_user_bookmarks(db, current_user.id, skip, limit)
#     
#     logger.info(f"북마크 목록 조회 완료: user_id={current_user.id}, count={len(bookmarks)}")
#     return {
#         "bookmarks": [schemas.BookmarkResponse.model_validate(b) for b in bookmarks],
#         "total": len(bookmarks),
#         "page": (skip // limit) + 1 if limit > 0 else 1,
#         "size": len(bookmarks)
#     }
#
#
# @router.get("/bookmark/status/{announcement_id}", status_code=status.HTTP_200_OK)
# async def check_bookmark_status(
#     announcement_id: int,
#     db: AsyncSession = Depends(get_db),
#     current_user: User = Depends(get_current_user)
# ):
#     """
#     북마크 상태 확인 (게시글 상세 페이지에서 사용)
#     
#     Args:
#         announcement_id: 확인할 공지사항 ID
#         db: 데이터베이스 세션
#         current_user: 현재 로그인한 사용자
#         
#     Returns:
#         dict: 북마크 여부 정보
#     """
#     logger.info(f"북마크 상태 확인 API 호출: user_id={current_user.id}, announcement_id={announcement_id}")
#     
#     bookmark = await service.get_bookmark(db, current_user.id, announcement_id)
#     
#     result = {
#         "user_id": current_user.id,
#         "announcement_id": announcement_id,
#         "is_bookmarked": bookmark is not None,
#         "created_at": bookmark.created_at.isoformat() if bookmark else None
#     }
#     
#     logger.info(f"북마크 상태 확인 완료: is_bookmarked={result['is_bookmarked']}")
#     return result
