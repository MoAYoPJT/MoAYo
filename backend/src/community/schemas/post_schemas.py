"""
커뮤니티 스키마 - 게시글 관련
"""
from datetime import datetime
from typing import Optional, List

from pydantic import BaseModel, Field

__all__ = [
    "PostCreate",
    "PostUpdate",
    "PostResponse",
    "PostListResponse",
    "PostPaginationMeta",
    "PostLikeResponse",
    "PostAttachmentResponse",
]


class PostCreate(BaseModel):
    """게시글 생성 요청 스키마"""
    topic_id: int = Field(..., description="주제 ID")
    title: str = Field(..., min_length=1, max_length=200, description="제목")
    content: str = Field(..., min_length=1, description="내용")
    announcement_id: Optional[int] = Field(None, description="연결할 공지사항 ID")

    class Config:
        json_schema_extra = {
            "example": {
                "topic_id": 1,
                "title": "게시글 제목",
                "content": "게시글 내용입니다."
            }
        }


class PostUpdate(BaseModel):
    """게시글 수정 요청 스키마"""
    topic_id: Optional[int] = Field(None, description="주제 ID (변경 시)")
    title: Optional[str] = Field(None, min_length=1, max_length=200, description="제목")
    content: Optional[str] = Field(None, min_length=1, description="내용")
    announcement_id: Optional[int] = Field(None, description="연결할 공지사항 ID (None으로 설정하면 연결 해제)")

    class Config:
        json_schema_extra = {
            "example": {
                "topic_id": 2,
                "title": "수정된 제목",
                "content": "수정된 내용입니다.",
                "announcement_id": 123
            }
        }


class PostAttachmentResponse(BaseModel):
    """게시글 첨부파일 응답 스키마"""
    id: int = Field(..., description="첨부파일 ID")
    file_url: str = Field(..., description="파일 URL")
    filename: str = Field(..., description="파일명")
    file_type: str = Field(..., description="파일 유형")
    content_type: str = Field(..., description="MIME 타입")
    file_size: int = Field(..., description="파일 크기 (bytes)")
    created_at: datetime = Field(..., description="생성 시각")

    class Config:
        from_attributes = True


class PostResponse(BaseModel):
    """게시글 응답 스키마"""
    id: int = Field(..., description="게시글 ID")
    topic_id: int = Field(..., description="주제 ID")
    user_id: int = Field(..., description="작성자 ID")
    title: str = Field(..., description="제목")
    content: str = Field(..., description="내용")
    attachments: List[PostAttachmentResponse] = Field(default_factory=list, description="첨부파일 목록")
    created_at: datetime = Field(..., description="생성 시각")
    likes_count: int = Field(..., description="좋아요 수")
    comments_count: int = Field(..., description="댓글 수")
    views_count: int = Field(..., description="조회 수")
    is_notice: bool = Field(..., description="공지글 여부")
    is_edited: bool = Field(..., description="수정 여부")
    is_liked: bool = Field(False, description="현재 사용자가 좋아요를 눌렀는지 여부")

    # 작성자 정보
    username: str = Field(..., description="작성자 이름")
    profile_image_url: Optional[str] = Field(None, description="프로필 이미지 URL")
    experience_level: int = Field(..., description="작성자 경험치/레벨")
    reliability_score: int = Field(..., description="작성자 신뢰도/매너온도")

    # 주제 정보
    topic_name: str = Field(..., description="주제명")

    # 공지사항 정보
    announcement_id: Optional[int] = Field(None, description="연결된 공지사항 ID")
    announcement_type: Optional[str] = Field(None, description="공지사항 유형 (NOTICE: 공지사항, FESTIVAL: 축제)")
    announcement_title: Optional[str] = Field(None, description="공지사항 제목")
    announcement_content: Optional[str] = Field(None, description="공지사항 내용")
    announcement_summary: Optional[str] = Field(None, description="공지사항 요약")
    announcement_thumbnail_url: Optional[str] = Field(None, description="공지사항 썸네일 URL")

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