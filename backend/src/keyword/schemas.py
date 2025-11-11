"""
키워드 관련 Pydantic 스키마
"""
from datetime import datetime
from typing import List, Optional

from pydantic import BaseModel, Field


class KeywordItem(BaseModel):
    id: int = Field(..., description="키워드 ID")
    keyword: str = Field(..., description="키워드 명")
    is_active: bool = Field(False, description="사용자의 구독 여부")

    class Config:
        from_attributes = True


class KeywordListResponse(BaseModel):
    keywords: List[KeywordItem] = Field(..., description="키워드 목록")


class KeywordSubscriptionSyncRequest(BaseModel):
    keyword_ids: List[int] = Field(
        ...,
        min_items=0,
        description="활성화 상태로 유지할 키워드 ID 목록",
    )


class KeywordSubscriptionSyncResult(BaseModel):
    user_id: int = Field(..., description="사용자 ID")
    activated_keyword_ids: List[int] = Field(
        default_factory=list, description="활성화(구독)된 키워드 ID 목록"
    )
    deactivated_keyword_ids: List[int] = Field(
        default_factory=list, description="비활성화(구독 해제)된 키워드 ID 목록"
    )
    unchanged_keyword_ids: List[int] = Field(
        default_factory=list, description="상태 변경이 없던 키워드 ID 목록"
    )
    current_active_keyword_ids: List[int] = Field(
        default_factory=list, description="현재 활성화 상태인 키워드 ID 목록"
    )
    updted_at: datetime = Field(
        default_factory=datetime.utcnow, description="응답 생성 시각(UTC)"
    )


class NotificationItem(BaseModel):
    id: int = Field(..., description="알림 ID")
    announcement_id: int = Field(..., description="공고 ID")
    keyword_id: Optional[int] = Field(None, description="키워드 ID")
    status: str = Field(..., description="알림 상태")
    created_at: datetime = Field(..., description="생성 시각")
    sent_at: Optional[datetime] = Field(None, description="전송 시각")
    announcement_title: Optional[str] = Field(None, description="공고 제목")
    keyword_name: Optional[str] = Field(None, description="키워드 명")

    class Config:
        from_attributes = True


class NotificationListResponse(BaseModel):
    notifications: List[NotificationItem] = Field(..., description="알림 목록")


class NotificationMarkReadRequest(BaseModel):
    notification_ids: List[int] = Field(
        ..., description="읽음 처리할 알림 ID 목록"
    )


class NotificationMarkReadResult(BaseModel):
    marked_notification_ids: List[int] = Field(
        ..., description="읽음 처리된 알림 ID 목록"
    )
    created_at: datetime = Field(
        default_factory=datetime.utcnow, description="응답 생성 시각(UTC)"
    )



