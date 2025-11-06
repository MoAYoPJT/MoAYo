import logging
from sqlalchemy import select, desc, func, update
from sqlalchemy.orm import aliased
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.exc import SQLAlchemyError

from .models import Announcement, RegionCode
from .schemas import AnnouncementItemResponse, NoticeSearchItem, NoticeSearchResponse, PaginationMeta, AnnouncementDetailResponse, AttachmentResponse
from .constants import AnnouncementType
from .exceptions import db_query_failed, announcement_not_found

logger = logging.getLogger(__name__)

# ---- 공통 컬럼(목록용) ----
def select_columns_for_list():
    RC = aliased(RegionCode)
    return RC, (
        Announcement.id,
        Announcement.title,
        Announcement.summary,
        Announcement.location.label("region_code"),
        RC.region_name.label("location"),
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

    RC, SELECT_COLUMNS = select_columns_for_list()

    stmt = (
        select(*SELECT_COLUMNS)
        .outerjoin(RC, RC.region_code == Announcement.location)
        .where(Announcement.announcement_type == a_type.value)
        .order_by(desc(Announcement.posted_at))
        .limit(limit)
    )

    try:
        rows = (await db.execute(stmt)).mappings().all()
        logger.debug("DB 조회 완료: type=%s, 총 %d건", a_type.value, len(rows))
    except SQLAlchemyError:
        logger.exception("DB 조회 중 오류: type=%s", a_type.value)
        raise db_query_failed("데이터베이스 조회 중 오류가 발생했습니다.")

    # pydantic 모델로 변환하여 shape 고정
    items = [
        AnnouncementItemResponse(
            id = r.get("id"),
            title=r.get("title"),
            summary=r.get("summary"),
            location=r.get("location"),
            region_code=r.get("region_code"),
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


# ---- 공지 검색(NOTICE) ----
def select_columns_for_notice_search():
    RC = aliased(RegionCode)
    return RC, (
        Announcement.id,
        Announcement.title,
        Announcement.summary,
        Announcement.location.label("region_code"),
        RC.region_name.label("location"),
        Announcement.posted_at,
        Announcement.announcement_type,
        Announcement.thumbnail_url,
        Announcement.view_count,
    )

async def search_notice(
    db: AsyncSession,
    page: int,
    page_size: int,
) -> NoticeSearchResponse:
    """
    공지사항(NOTICE)만 페이지네이션으로 조회합니다.
    정렬: posted_at DESC
    """
    logger.info("공지 검색 요청: page=%d, page_size=%d", page, page_size)

    offset = (page - 1) * page_size

    # 총 개수 조회
    count_stmt = select(func.count()).where(
        Announcement.announcement_type == AnnouncementType.NOTICE.value
    )

    # 목록 조회 (필요 컬럼만 선택)
    RC, NOTICE_SELECT_COLUMNS = select_columns_for_notice_search()

    list_stmt = (
        select(*NOTICE_SELECT_COLUMNS)
        .outerjoin(RC, RC.region_code == Announcement.location)
        .where(Announcement.announcement_type == AnnouncementType.NOTICE.value)
        .order_by(desc(Announcement.posted_at))
        .limit(page_size)
        .offset(offset)
    )

    try:
        total = (await db.execute(count_stmt)).scalar_one()
        rows = (await db.execute(list_stmt)).mappings().all()
        logger.debug("공지 검색 결과: total=%d, returned=%d", total, len(rows))
    except SQLAlchemyError:
        logger.exception("공지 검색 중 DB 오류 발생: page=%d, page_size=%d", page, page_size)
        raise db_query_failed("공지 검색 중 데이터베이스 오류가 발생했습니다.")

    items = [
        NoticeSearchItem(
            id=r.get("id"),
            title=r.get("title"),
            summary=r.get("summary"),
            location=r.get("location"),
            region_code=r.get("region_code"),
            posted_at=r.get("posted_at"),
            announcement_type=r.get("announcement_type"),
            thumbnail_url=r.get("thumbnail_url"),
            view_count=r.get("view_count"),
        )
        for r in rows
    ]

    response = NoticeSearchResponse(
        items=items,
        meta=PaginationMeta(page=page, page_size=page_size, total=total),
    )

    logger.info("공지 검색 성공: page=%d, size=%d, total=%d", page, page_size, total)
    return response


# ---- 행사 검색(FESTIVAL) ----
def select_columns_for_festival_search():
    RC = aliased(RegionCode)
    return RC, (
        Announcement.id,
        Announcement.title,
        Announcement.summary,
        Announcement.location.label("region_code"),
        RC.region_name.label("location"),
        Announcement.posted_at,
        Announcement.announcement_type,
        Announcement.thumbnail_url,
        Announcement.view_count,
    )

async def search_festival(
    db: AsyncSession,
    page: int,
    page_size: int,
) -> NoticeSearchResponse:
    """
    행사(FESTIVAL)만 페이지네이션으로 조회합니다.
    정렬: posted_at DESC
    """
    logger.info("행사 검색 요청: page=%d, page_size=%d", page, page_size)

    offset = (page - 1) * page_size

    count_stmt = select(func.count()).where(
        Announcement.announcement_type == AnnouncementType.FESTIVAL.value
    )

    RC, FESTIVAL_SELECT_COLUMNS = select_columns_for_festival_search()

    list_stmt = (
        select(*FESTIVAL_SELECT_COLUMNS)
        .outerjoin(RC, RC.region_code == Announcement.location)
        .where(Announcement.announcement_type == AnnouncementType.FESTIVAL.value)
        .order_by(desc(Announcement.posted_at))
        .limit(page_size)
        .offset(offset)
    )

    try:
        total = (await db.execute(count_stmt)).scalar_one()
        rows = (await db.execute(list_stmt)).mappings().all()
        logger.debug("행사 검색 결과: total=%d, returned=%d", total, len(rows))
    except SQLAlchemyError:
        logger.exception("행사 검색 중 DB 오류 발생: page=%d, page_size=%d", page, page_size)
        raise db_query_failed("행사 검색 중 데이터베이스 오류가 발생했습니다.")

    items = [
        NoticeSearchItem(  # 스키마 재사용 (필드 동일)
            id=r.get("id"),
            title=r.get("title"),
            summary=r.get("summary"),
            location=r.get("location"),
            region_code=r.get("region_code"),
            posted_at=r.get("posted_at"),
            announcement_type=r.get("announcement_type"),
            thumbnail_url=r.get("thumbnail_url"),
            view_count=r.get("view_count"),
        )
        for r in rows
    ]

    response = NoticeSearchResponse(
        items=items,
        meta=PaginationMeta(page=page, page_size=page_size, total=total),
    )

    logger.info("행사 검색 성공: page=%d, size=%d, total=%d", page, page_size, total)
    return response


# ---- 상세 조회 ----
async def get_announcement_detail(
    db: AsyncSession, announcement_id: int
) -> AnnouncementDetailResponse:
    """
    단일 게시물을 id로 조회.
    - location: region_name으로 반환
    - region_code: Announcement.location을 그대로 반환
    - images: file_type이 image인 attachment의 file_url 목록
    - attachments: file_type이 image가 아닌 attachment들의 정보 (file_url, file_name)
    """
    logger.info("상세 조회 요청: announcement_id=%d", announcement_id)

    RC = aliased(RegionCode)

    # 1. 기본 정보 조회
    stmt = (
        select(
            Announcement.title,
            Announcement.content_text,
            Announcement.location.label("region_code"),
            RC.region_name.label("location"),
            Announcement.origin_url,
            Announcement.posted_at,
            Announcement.announcement_type,
            Announcement.view_count,
            Announcement.start_at,
            Announcement.end_at,
            Announcement.id,
        )
        .outerjoin(RC, RC.region_code == Announcement.location)
        .where(Announcement.id == announcement_id)
    )

    try:
        result = await db.execute(stmt)
        row = result.mappings().first()
        if not row:
            logger.warning("상세 조회 실패(미존재): announcement_id=%d", announcement_id)
            raise announcement_not_found()
    except SQLAlchemyError:
        logger.exception("상세 조회 중 DB 오류 발생: announcement_id=%d", announcement_id)
        raise db_query_failed("상세 정보 조회 중 데이터베이스 오류가 발생했습니다.")

    # 조회수 1 증가 시도
    view_count = row.get("view_count") or 0
    try:
        inc_stmt = (
            update(Announcement)
            .where(Announcement.id == announcement_id)
            .values(view_count=Announcement.view_count + 1)
            .returning(Announcement.view_count)
        )
        new_view_count = (await db.execute(inc_stmt)).scalar_one()
        await db.commit()
        logger.info("조회수 증가 성공: announcement_id=%d (%d -> %d)", announcement_id, view_count, new_view_count)
    except SQLAlchemyError:
        # 조회수 증가는 부가기능이므로 실패해도 상세 응답은 제공
        await db.rollback()
        new_view_count = view_count  # 실패 시 원래 조회수 사용
        logger.warning("조회수 증가 실패: announcement_id=%d (조회수 유지: %d)", announcement_id, view_count)

    # 타입에 따라 start/end 포함 여부 결정
    a_type = row.get("announcement_type")
    start_at = row.get("start_at") if a_type == AnnouncementType.FESTIVAL.value else None
    end_at = row.get("end_at") if a_type == AnnouncementType.FESTIVAL.value else None

        # 2. 첨부파일 정보 조회
    from .models import Attachment
    attachment_stmt = (
        select(Attachment)
        .where(Attachment.announcement_id == announcement_id)
        .order_by(Attachment.created_at)
    )

    try:
        attachment_result = await db.execute(attachment_stmt)
        attachments = attachment_result.scalars().all()
    except SQLAlchemyError as e:
        logger.exception("첨부파일 조회 실패: announcement_id=%d, error=%s", announcement_id, str(e))
        attachments = []

    # 이미지와 일반 첨부파일 분리
    images = [att.file_url for att in attachments if att.file_type == 'image']
    other_attachments = [
        {"file_url": att.file_url, "file_name": att.file_name}
        for att in attachments
        if att.file_type != 'image'
    ]

    resp = AnnouncementDetailResponse(
        title=row.get("title"),
        content_text=row.get("content_text"),
        location=row.get("location"),
        region_code=row.get("region_code"),
        origin_url=row.get("origin_url"),
        posted_at=row.get("posted_at"),
        announcement_type=a_type,
        view_count=new_view_count,  # 증가된 값 반영
        start_at=start_at,
        end_at=end_at,

        attachments=[AttachmentResponse(**att) for att in other_attachments],
        images=images,
    )

    logger.info("상세 조회 성공: announcement_id=%d, type=%s", announcement_id, a_type)
    return resp
