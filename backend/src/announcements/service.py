from __future__ import annotations
from typing import Sequence
from sqlalchemy import select, nulls_last
from sqlalchemy.ext.asyncio import AsyncSession

from .models import Announcement
from .schemas import AnnouncementSummary

async def list_announcements(db: AsyncSession) -> list[AnnouncementSummary]:
    """
    전체 공지 목록 조회
    """
    stmt = (
        select(Announcement)
        .join(Announcement.site, isouter=True) # 조회 컬럼: title, content_text, posted_at (+ site.name)
        .order_by(nulls_last(Announcement.posted_at.desc()))     # 정렬: posted_at DESC NULLS LAST

    )
    result = await db.execute(stmt)
    rows: Sequence[Announcement] = result.scalars().all()
    return [AnnouncementSummary.model_validate(a) for a in rows]
