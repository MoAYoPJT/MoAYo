"""
북마크 관련 스키마
"""
from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional


class BookmarkResponse(BaseModel):
    """북마크 응답 스키마 (공지사항 정보 포함)"""
    user_id: int = Field(..., description="사용자 ID")
    announcement_id: int = Field(..., description="공지사항 ID")
    created_at: datetime = Field(..., description="북마크 생성 시각")
    
    # 공지사항 정보
    title: Optional[str] = Field(None, description="공지사항 제목")
    summary: Optional[str] = Field(None, description="공지사항 요약")
    thumbnail_url: Optional[str] = Field(None, description="썸네일 URL")
    origin_url: Optional[str] = Field(None, description="원본 URL")
    posted_at: Optional[datetime] = Field(None, description="게시일시")
    announcement_type: Optional[str] = Field(None, description="공지사항 유형")
    
    class Config:
        from_attributes = True


class BookmarkStatusResponse(BaseModel):
    """북마크 상태 응답 스키마"""
    user_id: int = Field(..., description="사용자 ID")
    announcement_id: int = Field(..., description="공지사항 ID")
    is_bookmarked: bool = Field(..., description="북마크 여부")
    created_at: Optional[str] = Field(None, description="북마크 생성 시각")


class BookmarkCreateResponse(BaseModel):
    """북마크 생성 응답 스키마"""
    user_id: int = Field(..., description="사용자 ID")
    announcement_id: int = Field(..., description="공지사항 ID")
    created_at: datetime = Field(..., description="북마크 생성 시각")
    message: str = Field(..., description="응답 메시지")

    class Config:
        from_attributes = True


class SimpleMessage(BaseModel):
    """간단한 메시지 응답 스키마"""
    message: str = Field(..., description="응답 메시지")


class BulkDeleteBookmarkRequest(BaseModel):
    """일괄 북마크 삭제 요청 스키마"""
    announcement_ids: list[int] = Field(..., min_items=1, description="삭제할 공지사항 ID 목록")
    
    class Config:
        json_schema_extra = {
            "example": {
                "announcement_ids": [101, 102, 103]
            }
        }


class BulkDeleteBookmarkResponse(BaseModel):
    """일괄 북마크 삭제 응답 스키마"""
    deleted_count: int = Field(..., description="삭제된 북마크 개수")
    failed_announcement_ids: list[int] = Field(default_factory=list, description="삭제 실패한 공지사항 ID 목록")
    message: str = Field(..., description="결과 메시지")


class BookmarkPaginationMeta(BaseModel):
    """북마크 페이지네이션 메타 정보"""
    page: int = Field(..., description="현재 페이지")
    page_size: int = Field(..., description="페이지 크기")
    total: int = Field(..., description="전체 북마크 개수")


class BookmarkListResponse(BaseModel):
    """북마크 목록 응답 스키마"""
    bookmarks: list[BookmarkResponse] = Field(..., description="북마크 목록")
    meta: BookmarkPaginationMeta = Field(..., description="페이지네이션 메타 정보")

