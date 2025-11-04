from datetime import datetime
from pydantic import BaseModel, Field

#메인 페이지 공지사항/행사 응답 스키마
class AnnouncementItemResponse(BaseModel):
    id: int | None = None
    title: str | None = None
    summary: str | None = None
    location: str | None = None
    region_code: str | None = None
    posted_at: datetime | None = Field(default=None)
    announcement_type: str
    thumbnail_url: str | None = None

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
    region_code: str | None = None
    posted_at: datetime | None = Field(default=None)
    announcement_type: str
    thumbnail_url: str | None = None
    view_count: int | None = None

    class Config:
        from_attributes = True

class PaginationMeta(BaseModel):
    page: int
    page_size: int
    total: int

class NoticeSearchResponse(BaseModel):
    items: list[NoticeSearchItem]
    meta: PaginationMeta


# 공지사항 상세 조회 응답 스키마
class AnnouncementDetailResponse(BaseModel):
    title: str | None = None
    content_text: str | None = None
    location: str | None = None
    region_code: str | None = None
    origin_url: str
    posted_at: datetime | None = Field(default=None)
    announcement_type: str
    view_count: int | None = None

    # 임시 추가 로직
    # 이미지 URL 목록 (프론트에서 여러 이미지를 노출할 수 있도록 텍스트 URL 리스트 형태로 반환)
    images: list[str] = []

    # FESTIVAL일 때만 값이 존재, 그 외에는 None
    start_at: datetime | None = None
    end_at: datetime | None = None

    class Config:
        from_attributes = True
