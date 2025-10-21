import logging
from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from src.database import get_db
from .schemas import MainAnnouncementsResponse
from .service import fetch_latest_by_type
from .constants import AnnouncementType, MAIN_LIMIT

logger = logging.getLogger(__name__)

router = APIRouter()

@router.get(
    "/main",
    response_model=MainAnnouncementsResponse,
    status_code=status.HTTP_200_OK,
    responses={
        200: {"description": "최신 공지사항 3개와 행사 3개를 성공적으로 반환합니다."},
        500: {"description": "데이터베이스 조회 중 내부 서버 오류가 발생했습니다."},
    },
)
async def get_main_announcements(db: AsyncSession = Depends(get_db)):
    """
    메인 페이지용: 최신 공지 3개 + 행사 3개
    """
    notices = await fetch_latest_by_type(db, AnnouncementType.NOTICE, MAIN_LIMIT)
    festivals = await fetch_latest_by_type(db, AnnouncementType.FESTIVAL, MAIN_LIMIT)

    logger.info(
        "[API 성공] /announcements/main - 공지 %d개, 행사 %d개 반환",
        len(notices),
        len(festivals),
    )

    return MainAnnouncementsResponse(notices=notices, festivals=festivals)
