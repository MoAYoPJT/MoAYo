from __future__ import annotations
from typing import Sequence
from sqlalchemy import select, nulls_last
from sqlalchemy.ext.asyncio import AsyncSession

from .models import Announcement
from .schemas import AnnouncementOut

async def list_announcements(db: AsyncSession) -> list[AnnouncementOut]:
    """
    전체 공지 목록 조회
    - 조회 컬럼: title, content_text, posted_at (+ site.name)
    - 정렬: posted_at DESC NULLS LAST
    """
    stmt = (
        select(Announcement)
        .join(Announcement.site, isouter=True)
        .order_by(nulls_last(Announcement.posted_at.desc()))
    )
    result = await db.execute(stmt)
    rows: Sequence[Announcement] = result.scalars().all()
    return [AnnouncementOut.model_validate(a) for a in rows]
