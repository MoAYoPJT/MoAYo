"""
크롤링 관련 스키마
"""

from typing import Optional, List, Dict, Any
from pydantic import BaseModel, Field

# config에서 기본값 가져오기
try:
    from .config import MAX_ITEMS_PER_OFFICE
except ImportError:
    MAX_ITEMS_PER_OFFICE = 20  # fallback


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


class CrawlingTestRequest(BaseModel):
    """크롤링 테스트 요청 스키마"""
    max_items_per_office: Optional[int] = Field(None, ge=1, le=100, description=f"각 사이트당 최대 크롤링 개수 (None이면 config 값 사용, 기본값: {MAX_ITEMS_PER_OFFICE})")
    office_names: Optional[List[str]] = Field(None, description="크롤링할 사이트 이름 리스트 (None이면 전체)")
    auto_save_to_db: bool = Field(True, description="크롤링 완료 후 자동으로 DB에 저장할지 여부")


class CrawlingTestResponse(BaseModel):
    """크롤링 테스트 응답 스키마"""
    success: bool = Field(..., description="성공 여부")
    message: str = Field(..., description="결과 메시지")
    list_items: Optional[int] = Field(None, description="목록 페이지에서 추출한 항목 수")
    detail_items: Optional[int] = Field(None, description="상세 페이지에서 추출한 항목 수")
    sites: Optional[List[Dict[str, Any]]] = Field(None, description="크롤링한 사이트별 결과 목록 (각 항목은 {'site': str, 'result': dict})")
    total_sites: Optional[int] = Field(None, description="총 크롤링한 사이트 수")
    success_sites: Optional[int] = Field(None, description="성공한 사이트 수")
    failed_sites: Optional[int] = Field(None, description="실패한 사이트 수")
    total_saved: Optional[int] = Field(None, description="총 저장된 공지사항 수")
    total_skipped: Optional[int] = Field(None, description="총 건너뛴 공지사항 수")
    error: Optional[str] = Field(None, description="오류 메시지 (실패 시)")
    db_save: Optional[Dict[str, Any]] = Field(None, description="DB 저장 결과 (auto_save_to_db=True인 경우)")
    warnings: Optional[List[str]] = Field(None, description="경고 메시지 목록 (규칙이 없는 사이트 등)")
    elapsed_time_seconds: Optional[float] = Field(None, description="크롤링 총 소요 시간 (초)")
    elapsed_time_formatted: Optional[str] = Field(None, description="크롤링 총 소요 시간 (포맷팅된 문자열, 예: '1분 23초')")

