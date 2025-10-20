from __future__ import annotations
from datetime import datetime
from pydantic import BaseModel, ConfigDict

class SiteMini(BaseModel):
    name: str
    model_config = ConfigDict(from_attributes=True)

class AnnouncementOut(BaseModel):
    """
    목록 응답용 최소 스키마:
    - announcements.title
    - announcements.content_text
    - announcements.posted_at
    - source_sites.name (site.name)
    """
    id: int
    title: str | None = None
    content_text: str | None = None
    posted_at: datetime | None = None
    site: SiteMini | None = None

    model_config = ConfigDict(from_attributes=True)
