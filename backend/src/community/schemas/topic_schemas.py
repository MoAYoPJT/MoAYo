"""
커뮤니티 스키마 - 주제 관련
"""
from pydantic import BaseModel, Field

__all__ = ["TopicResponse"]


class TopicResponse(BaseModel):
    """주제 응답 스키마"""
    id: int = Field(..., description="주제 ID")
    name: str = Field(..., description="주제명")

    class Config:
        from_attributes = True