from datetime import datetime
from typing import List, Optional

from pydantic import BaseModel, Field, constr

from .constants import (
    AnnouncementSearchType,
    AnnouncementSortType,
    DEFAULT_PAGE_SIZE,
    MAX_PAGE_SIZE,
)

#메인 페이지 공지사항/행사 응답 스키마
class AnnouncementItemResponse(BaseModel):
    id: int | None = None
    title: str | None = None
    summary: str | None = None
    location: str | None = None
    posted_at: datetime | None = Field(default=None)
    announcement_type: str
    thumbnail_url: str | None = None
    start_at: datetime | None = Field(default=None, description="행사 시작일시 (FESTIVAL일 때만 값 존재)")
    end_at: datetime | None = Field(default=None, description="행사 종료일시 (FESTIVAL일 때만 값 존재)")

    class Config:
        from_attributes = True  # ORM → Pydantic 변환 허용

class MainAnnouncementsResponse(BaseModel):
    notices: list[AnnouncementItemResponse]
    festivals: list[AnnouncementItemResponse]


# 공지사항 조회 검색 응답 스키마
class NoticeSearchItem(BaseModel):
    id: int | None = None
    title: str | None = None
    summary: str | None = None
    location: str | None = None
    posted_at: datetime | None = Field(default=None)
    announcement_type: str
    thumbnail_url: str | None = None
    view_count: int | None = None
    start_at: datetime | None = Field(default=None, description="행사 시작일시 (FESTIVAL일 때만 값 존재)")
    end_at: datetime | None = Field(default=None, description="행사 종료일시 (FESTIVAL일 때만 값 존재)")

    class Config:
        from_attributes = True

class PaginationMeta(BaseModel):
    page: int
    page_size: int
    total: int

class NoticeSearchResponse(BaseModel):
    items: list[NoticeSearchItem]
    meta: PaginationMeta


# Attachment 응답 스키마
class AttachmentResponse(BaseModel):
    file_url: str
    file_name: str | None = None

# 공지사항 상세 조회 응답 스키마
class AnnouncementDetailResponse(BaseModel):
    title: str | None = None
    content_text: str | None = None
    location: str | None = None
    origin_url: str
    posted_at: datetime | None = Field(default=None)
    announcement_type: str
    view_count: int | None = None

    # 이미지 URL 목록 (file_type이 image인 경우의 file_url만 포함)
    images: list[str] = []

    # 이미지를 제외한 첨부파일들 (file_type이 image가 아닌 경우의 file_url, file_name)
    attachments: list[AttachmentResponse] = []

    # FESTIVAL일 때만 값이 존재, 그 외에는 None
    start_at: datetime | None = None
    end_at: datetime | None = None

    # 북마크 여부 (로그인 안된 경우: False, 로그인된 경우: 실제 북마크 상태)
    is_bookmarked: bool = Field(False, description="북마크 여부")

    class Config:
        from_attributes = True


class AnnouncementSearchRequest(BaseModel):
    find: Optional[constr(min_length=0, max_length=100)] = Field(default="", description="검색어")
    search_type: AnnouncementSearchType = AnnouncementSearchType.TITLE_AND_CONTENT
    page: int = Field(1, ge=1)
    page_size: int = Field(DEFAULT_PAGE_SIZE, ge=1, le=MAX_PAGE_SIZE)
    sort_by: AnnouncementSortType = AnnouncementSortType.RECENT
    keyword_ids: Optional[List[int]] = Field(
        default=None, description="필터링할 키워드 ID 목록"
    )


class AnnouncementSearchResponse(BaseModel):
    find: str = Field(..., description="검색어 (빈 문자열일 수 있음)")
    search_type: AnnouncementSearchType
    sort_by: AnnouncementSortType
    keyword_ids: Optional[List[int]] = Field(
        default=None, description="선택된 키워드 ID 목록"
    )
    meta: PaginationMeta
    items: List[AnnouncementItemResponse]
