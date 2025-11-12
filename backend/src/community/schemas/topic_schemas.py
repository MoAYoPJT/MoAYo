"""
커뮤니티 스키마 - 주제 관련
"""
from pydantic import BaseModel, Field
from typing import List

__all__ = ["TopicResponse", "TopicInterestSyncRequest", "TopicInterestSyncResponse", "TopicSimpleResponse"]


class TopicSimpleResponse(BaseModel):
    """주제 단순 응답 스키마 (ID, 이름만 포함)"""
    id: int = Field(..., description="주제 ID")
    name: str = Field(..., description="주제명")

    class Config:
        from_attributes = True


class TopicResponse(BaseModel):
    """주제 응답 스키마"""
    id: int = Field(..., description="주제 ID")
    name: str = Field(..., description="주제명")
    interest_count: int = Field(0, description="관심 사용자 수")

    class Config:
        from_attributes = True


class TopicInterestSyncRequest(BaseModel):
    """주제 관심 동기화 요청 스키마"""
    topic_ids: List[int] = Field(..., description="관심 주제 ID 목록")


class TopicInterestSyncResponse(BaseModel):
    """주제 관심 동기화 응답 스키마"""
    user_id: int = Field(..., description="사용자 ID")
    synced_topic_ids: List[int] = Field(..., description="현재 관심 주제 ID 목록")