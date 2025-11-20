"""
GPU 서버용 스키마
"""

from typing import Optional, List
from pydantic import BaseModel


# GPU 서버용 스키마
class PendingAnnouncementResponse(BaseModel):
    id: int
    title: str
    content_text: Optional[str] = None
    summary: Optional[str] = None


class PendingAnnouncementsListResponse(BaseModel):
    announcements: List[PendingAnnouncementResponse]
    total: int


# 배치 처리용 스키마
class BatchClassifyItem(BaseModel):
    announcement_id: int
    keyword: str
    title: Optional[str] = None  # 제목 (로그용, 선택사항)


class BatchClassifyRequest(BaseModel):
    classifications: List[BatchClassifyItem]  # 여러 개의 분류 요청


class BatchClassifyItemResponse(BaseModel):
    announcement_id: int
    success: bool
    message: str


class BatchClassifyResponse(BaseModel):
    total: int
    success_count: int
    failed_count: int
    results: List[BatchClassifyItemResponse]

