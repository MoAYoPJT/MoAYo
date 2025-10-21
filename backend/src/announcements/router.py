from __future__ import annotations
from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from src.database import get_db
from .schemas import AnnouncementSummary
from .service import list_announcements

router = APIRouter()

@router.get(
    "/",
    response_model=list[AnnouncementSummary],
    status_code=status.HTTP_200_OK,
)
async def get_announcements(db: AsyncSession = Depends(get_db)) -> list[AnnouncementSummary]:
    """
    전체 공지 조회 (announcements + source_sites)
    """
    return await list_announcements(db)
