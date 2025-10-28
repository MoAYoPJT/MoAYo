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

