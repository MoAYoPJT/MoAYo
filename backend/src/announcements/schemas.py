from __future__ import annotations
from datetime import datetime
from pydantic import BaseModel, ConfigDict

class SiteName(BaseModel):
    name: str
    model_config = ConfigDict(from_attributes=True)

class AnnouncementSummary(BaseModel):
    """
    공지 목록용 스키마
    """
    id: int
    title: str | None = None
    content_text: str | None = None
    posted_at: datetime | None = None
    site: SiteName | None = None

    model_config = ConfigDict(from_attributes=True)
