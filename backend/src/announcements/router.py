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
    메인 페이지용으로 최신 공지(NOTICE) 3건과 행사(FESTIVAL) 3건을 조회하여 반환합니다.
    내부적으로 서비스 레이어를 호출해 타입별 최신 N개(=MAIN_LIMIT)를 가져오며,
    성공 시 공지/행사 각각의 개수를 로그로 남깁니다.

    Args:
        db (AsyncSession, optional): 비동기 데이터베이스 세션 의존성. Defaults to Depends(get_db).

    Returns:
        MainAnnouncementsResponse: notices(공지 3건)와 festivals(행사 3건)를 포함한 응답 객체.
    """
    notices = await fetch_latest_by_type(db, AnnouncementType.NOTICE, MAIN_LIMIT)
    festivals = await fetch_latest_by_type(db, AnnouncementType.FESTIVAL, MAIN_LIMIT)

    logger.info(
        "[API 성공] /announcements/main - 공지 %d개, 행사 %d개 반환",
        len(notices),
        len(festivals),
    )

    return MainAnnouncementsResponse(notices=notices, festivals=festivals)
