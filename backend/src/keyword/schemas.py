"""
키워드 관련 Pydantic 스키마
"""
from datetime import datetime
from typing import List

from pydantic import BaseModel, Field


class KeywordItem(BaseModel):
    id: int = Field(..., description="키워드 ID")
    keyword: str = Field(..., description="키워드 명")
    is_subscribed: bool = Field(False, description="사용자의 구독 여부")

    class Config:
        from_attributes = True


class KeywordListResponse(BaseModel):
    keywords: List[KeywordItem] = Field(..., description="키워드 목록")


class KeywordSubscribeRequest(BaseModel):
    keyword_ids: List[int] = Field(
        ..., min_items=1, description="사용자가 구독할 키워드 ID 목록"
    )


class KeywordSubscribeResult(BaseModel):
    user_id: int = Field(..., description="사용자 ID")
    subscribed_keyword_ids: List[int] = Field(
        ..., description="새로 구독된 키워드 ID 목록"
    )
    already_subscribed_keyword_ids: List[int] = Field(
        default_factory=list, description="이미 구독 중이었던 키워드 ID 목록"
    )
    created_at: datetime = Field(
        default_factory=datetime.utcnow, description="응답 생성 시각(UTC)"
    )


