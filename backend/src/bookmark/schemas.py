"""
북마크 관련 스키마
"""
from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional


class BookmarkResponse(BaseModel):
    """북마크 응답 스키마"""
    user_id: int = Field(..., description="사용자 ID")
    announcement_id: int = Field(..., description="공지사항 ID")
    created_at: datetime = Field(..., description="북마크 생성 시각")
    
    class Config:
        from_attributes = True


class BookmarkStatusResponse(BaseModel):
    """북마크 상태 응답 스키마"""
    user_id: int = Field(..., description="사용자 ID")
    announcement_id: int = Field(..., description="공지사항 ID")
    is_bookmarked: bool = Field(..., description="북마크 여부")
    created_at: Optional[str] = Field(None, description="북마크 생성 시각")

