import logging
from sqlalchemy import select, desc
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.exc import SQLAlchemyError

from .models import Announcement
from .schemas import AnnouncementItemResponse
from .constants import AnnouncementType
from .exceptions import db_query_failed

logger = logging.getLogger(__name__)

SELECT_COLUMNS = (
    Announcement.id,
    Announcement.title,
    Announcement.summary,
    Announcement.location,
    Announcement.posted_at,
    Announcement.announcement_type,
    Announcement.thumbnail_url,
)

async def fetch_latest_by_type(
    db: AsyncSession, a_type: AnnouncementType, limit: int
) -> list[AnnouncementItemResponse]:
    """
    공지사항/행사 타입별로 최신 데이터 N개를 조회하는 서비스 로직입니다.
    """
    logger.info("공지사항 조회 요청: type=%s, limit=%d", a_type.value, limit)

    stmt = (
        select(*SELECT_COLUMNS)
        .where(Announcement.announcement_type == a_type.value)
        .order_by(desc(Announcement.posted_at))
        .limit(limit)
    )
    rows = (await db.execute(stmt)).mappings().all()

    try:
        result = await db.execute(stmt)
        rows = result.mappings().all()
        logger.debug("DB 조회 완료: type=%s, 총 %d건 조회됨", a_type.value, len(rows))
    except SQLAlchemyError as e:
        # 예외를 로깅하고 500 에러로 변환
        logger.exception("DB 조회 중 오류 발생: type=%s", a_type.value)
        raise db_query_failed("데이터베이스 조회 중 오류가 발생했습니다.")

    # pydantic 모델로 변환하여 shape 고정
    items = [
        AnnouncementItemResponse(
            id = r.get("id"),
            title=r.get("title"),
            summary=r.get("summary"),
            location=r.get("location"),
            posted_at=r.get("posted_at"),
            announcement_type=r.get("announcement_type"),
            thumbnail_url=r.get("thumbnail_url"),
        )
        for r in rows
    ]

    logger.info(
        "공지사항 조회 성공: type=%s, 반환 개수=%d", a_type.value, len(items)
    )
    return items
