from datetime import datetime
from pydantic import BaseModel, Field

class AnnouncementItemResponse(BaseModel):
    id: int | None = None
    title: str | None = None
    summary: str | None = None
    location: str | None = None
    posted_at: datetime | None = Field(default=None)
    announcement_type: str
    thumbnail_url: str | None = None

    class Config:
        from_attributes = True  # ORM → Pydantic 변환 허용

class MainAnnouncementsResponse(BaseModel):
    notices: list[AnnouncementItemResponse]
    festivals: list[AnnouncementItemResponse]
