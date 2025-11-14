"""
커뮤니티 스키마 - 게시글 관련
"""
from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field

__all__ = [
    "PostCreate",
    "PostUpdate",
    "PostResponse",
    "PostListResponse",
    "PostPaginationMeta",
    "PostLikeResponse"
]


class PostCreate(BaseModel):
    """게시글 생성 요청 스키마"""
    topic_id: int = Field(..., description="주제 ID")
    title: str = Field(..., min_length=1, max_length=200, description="제목")
    content: str = Field(..., min_length=1, description="내용")
    image_url: Optional[str] = Field(None, description="이미지 URL")
    announcement_id: Optional[int] = Field(None, description="연결할 공지사항 ID")

    class Config:
        json_schema_extra = {
            "example": {
                "topic_id": 1,
                "title": "게시글 제목",
                "content": "게시글 내용입니다.",
                "image_url": "https://example.com/image.jpg"
            }
        }


class PostUpdate(BaseModel):
    """게시글 수정 요청 스키마"""
    title: Optional[str] = Field(None, min_length=1, max_length=200, description="제목")
    content: Optional[str] = Field(None, min_length=1, description="내용")
    image_url: Optional[str] = Field(None, description="이미지 URL")

    class Config:
        json_schema_extra = {
            "example": {
                "title": "수정된 제목",
                "content": "수정된 내용입니다."
            }
        }


class PostResponse(BaseModel):
    """게시글 응답 스키마"""
    id: int = Field(..., description="게시글 ID")
    topic_id: int = Field(..., description="주제 ID")
    user_id: int = Field(..., description="작성자 ID")
    title: str = Field(..., description="제목")
    content: str = Field(..., description="내용")
    image_url: Optional[str] = Field(None, description="이미지 URL")
    created_at: datetime = Field(..., description="생성 시각")
    likes_count: int = Field(..., description="좋아요 수")
    comments_count: int = Field(..., description="댓글 수")
    views_count: int = Field(..., description="조회 수")
    is_notice: bool = Field(..., description="공지글 여부")
    is_edited: bool = Field(..., description="수정 여부")

    # 작성자 정보
    username: str = Field(..., description="작성자 이름")
    profile_image_url: Optional[str] = Field(None, description="프로필 이미지 URL")
    experience_level: int = Field(..., description="작성자 경험치/레벨")
    reliability_score: int = Field(..., description="작성자 신뢰도/매너온도")

    # 주제 정보
    topic_name: str = Field(..., description="주제명")

    # 공지사항 정보
    announcement_id: Optional[int] = Field(None, description="연결된 공지사항 ID")
    announcement_title: Optional[str] = Field(None, description="공지사항 제목")
    announcement_content: Optional[str] = Field(None, description="공지사항 내용")

    class Config:
        from_attributes = True


class PostPaginationMeta(BaseModel):
    """게시글 페이지네이션 메타 정보"""
    page: int = Field(..., description="현재 페이지")
    page_size: int = Field(..., description="페이지 크기")
    total: int = Field(..., description="전체 게시글 개수")


class PostListResponse(BaseModel):
    """게시글 목록 응답 스키마"""
    posts: list[PostResponse] = Field(..., description="게시글 목록")
    meta: PostPaginationMeta = Field(..., description="페이지네이션 메타 정보")


class PostLikeResponse(BaseModel):
    """게시글 좋아요 응답 스키마"""
    post_id: int = Field(..., description="게시글 ID")
    user_id: int = Field(..., description="사용자 ID")
    created_at: datetime = Field(..., description="좋아요 생성 시각")

    class Config:
        from_attributes = True