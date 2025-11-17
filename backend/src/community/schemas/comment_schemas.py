"""
커뮤니티 스키마 - 댓글 관련
"""
from datetime import datetime
from typing import Optional, List

from pydantic import BaseModel, Field

__all__ = [
    "CommentCreate",
    "CommentUpdate",
    "CommentResponse",
    "CommentListResponse",
    "CommentLikeResponse"
]


class CommentCreate(BaseModel):
    """댓글 생성 요청 스키마"""
    post_id: int = Field(..., description="게시글 ID")
    content: str = Field(..., min_length=1, max_length=500, description="댓글 내용")
    parent_comment_id: Optional[int] = Field(None, description="부모 댓글 ID (답글인 경우)")

    class Config:
        json_schema_extra = {
            "example": {
                "post_id": 1,
                "content": "댓글 내용입니다.",
                "parent_comment_id": None
            }
        }


class CommentUpdate(BaseModel):
    """댓글 수정 요청 스키마"""
    content: str = Field(..., min_length=1, max_length=500, description="댓글 내용")

    class Config:
        json_schema_extra = {
            "example": {
                "content": "수정된 댓글 내용입니다."
            }
        }


class CommentResponse(BaseModel):
    """댓글 응답 스키마"""
    id: int = Field(..., description="댓글 ID")
    post_id: int = Field(..., description="게시글 ID")
    user_id: int = Field(..., description="작성자 ID")
    content: str = Field(..., description="댓글 내용")
    created_at: datetime = Field(..., description="생성 시각")
    likes_count: int = Field(..., description="좋아요 수")
    parent_comment_id: Optional[int] = Field(None, description="부모 댓글 ID")
    is_liked: bool = Field(False, description="현재 사용자가 좋아요를 눌렀는지 여부")

    # 작성자 정보
    username: str = Field(..., description="작성자 이름")
    profile_image_url: Optional[str] = Field(None, description="프로필 이미지 URL")
    experience_level: int = Field(..., description="작성자 경험치/레벨")
    reliability_score: int = Field(..., description="작성자 신뢰도/매너온도")

    # 답글 정보
    replies: List['CommentResponse'] = Field(default_factory=list, description="답글 목록")

    class Config:
        from_attributes = True


class CommentListResponse(BaseModel):
    """댓글 목록 응답 스키마"""
    comments: List[CommentResponse] = Field(..., description="댓글 목록")
    total: int = Field(..., description="전체 댓글 개수")


class CommentLikeResponse(BaseModel):
    """댓글 좋아요 응답 스키마"""
    comment_id: int = Field(..., description="댓글 ID")
    user_id: int = Field(..., description="사용자 ID")
    created_at: datetime = Field(..., description="좋아요 생성 시각")

    class Config:
        from_attributes = True