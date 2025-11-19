import logging
from typing import Optional, Sequence, List

from sqlalchemy import (
    BigInteger,
    Column,
    MetaData,
    Table,
    and_,
    text,
    desc,
    func,
    or_,
    select,
    update,
    delete,
)
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.exc import SQLAlchemyError

from .models import Announcement
from .schemas import (
    AnnouncementItemResponse,
    AnnouncementSearchResponse,
    NoticeSearchItem,
    NoticeSearchResponse,
    PaginationMeta,
    AnnouncementDetailResponse,
    AttachmentResponse,
)
from .constants import (
    AnnouncementType,
    AnnouncementSearchType,
    AnnouncementSortType,
    AnnouncementStatus,
)
from .exceptions import db_query_failed, announcement_not_found

logger = logging.getLogger(__name__)

_metadata = MetaData()
announcement_keywords_table = Table(
    "announcement_keywords",
    _metadata,
    Column("announcement_id", BigInteger),
    Column("keyword_id", BigInteger),
)


def resolve_region_names_for_filter(region_name: Optional[str]) -> Optional[List[str]]:
    """
    사용자 프로필에 저장된 지역명을 기반으로
    공지 조회에 사용할 location 후보 리스트를 생성합니다.

    예)
        "서울특별시 성동구" -> ["서울특별시", "서울특별시 성동구"]
        "경기도 안양시"     -> ["경기도", "경기도 안양시"]
        "부산광역시"        -> ["부산광역시"]

    Args:
        region_name: 사용자 프로필에 저장된 지역명 (상위 + 하위)

    Returns:
        - 필터에 사용할 location 문자열 리스트
        - region_name 이 None/빈 문자열이면 None
    """
    if not region_name:
        return None

    name = region_name.strip()
    if not name:
        return None

    parts = name.split()  # 공백 기준으로 토큰 분리

    # 토큰이 하나인 경우: 상위 행정구역만 있음 (예: "부산광역시")
    if len(parts) == 1:
        return [name]

    # 최소 2개 이상인 경우: 첫 토큰 = 상위, 전체 문자열 = 상위+하위
    top_level = parts[0]                  # 예: "서울특별시", "경기도"
    full = name                           # 예: "서울특별시 성동구", "경기도 안양시"

    # 혹시 모를 중복 제거용 set
    candidates = []
    for v in (top_level, full):
        if v not in candidates:
            candidates.append(v)

    return candidates


# ---- 공통 컬럼(목록용) ----
def select_columns_for_list():
    """
    공지/행사 목록 공통 컬럼 조회용 헬퍼.
    """
    return (
        Announcement.id,
        Announcement.title,
        Announcement.summary,
        Announcement.location.label("location"),
        Announcement.posted_at,
        Announcement.announcement_type,
        Announcement.thumbnail_url,
        Announcement.start_at,
        Announcement.end_at,
    )


def _build_search_filter(find: str, search_type: AnnouncementSearchType):
    """
    검색어와 검색 타입에 따라 필터 조건을 생성합니다.
    Args:
        find: 검색어
        search_type: 검색할 필드 유형
    Returns:
        SQLAlchemy 필터 조건
    """
    pattern = f"%{find}%"

    if search_type == AnnouncementSearchType.TITLE:
        return Announcement.title.ilike(pattern)

    if search_type == AnnouncementSearchType.CONTENT:
        return Announcement.content_text.ilike(pattern)

    # 기본: 제목 + 본문 검색
    return or_(
        Announcement.title.ilike(pattern),
        Announcement.content_text.ilike(pattern),
    )

async def fetch_latest_by_type(
    db: AsyncSession,
    a_type: AnnouncementType,
    limit: int,
    region_name: str | None = None,
) -> list[AnnouncementItemResponse]:
    """
    공지사항/행사 타입별로 최신 데이터 N개를 조회하는 서비스 로직입니다.

    Args:
        db: 데이터베이스 세션
        a_type: 공지사항 타입 (NOTICE 또는 FESTIVAL)
        limit: 조회할 개수
        region_name: 지역명 (선택사항, 예: '서울특별시 성동구' 등)
                     => Announcement.location 에 저장된 값과 동일한 문자열 기준으로 필터링
    """
    logger.info(
        "공지사항 조회 요청: type=%s, limit=%d, region=%s",
        a_type.value,
        limit,
        region_name,
    )

    # region_code, RegionCode 조인 없이 location 만 사용
    SELECT_COLUMNS = select_columns_for_list()

    # 🔸 지역 필터 후보 생성
    region_candidates = resolve_region_names_for_filter(region_name)

    stmt = (
        select(*SELECT_COLUMNS)
        .where(Announcement.announcement_type == a_type.value)
        .where(Announcement.status == AnnouncementStatus.PUBLISHED.value)  # PUBLISHED만 조회
    )

    if region_candidates:
        stmt = stmt.where(Announcement.location.in_(region_candidates))

    # 정렬: 축제는 start_at 기준, 공지는 posted_at 기준
    if a_type == AnnouncementType.FESTIVAL:
        # start_at이 NULL이면 posted_at 사용
        stmt = stmt.order_by(desc(func.coalesce(Announcement.start_at, Announcement.posted_at))).limit(limit)
    else:
        stmt = stmt.order_by(desc(Announcement.posted_at)).limit(limit)

    try:
        rows = (await db.execute(stmt)).mappings().all()
        logger.debug("DB 조회 완료: type=%s, 총 %d건", a_type.value, len(rows))
    except SQLAlchemyError:
        logger.exception("DB 조회 중 오류: type=%s", a_type.value)
        raise db_query_failed("데이터베이스 조회 중 오류가 발생했습니다.")

    # pydantic 모델로 변환하여 shape 고정
    items = [
        AnnouncementItemResponse(
            id=r.get("id"),
            title=r.get("title"),
            summary=r.get("summary"),
            location=r.get("location"),
            posted_at=r.get("posted_at"),
            announcement_type=r.get("announcement_type"),
            thumbnail_url=r.get("thumbnail_url"),
            start_at=r.get("start_at") if r.get("announcement_type") == AnnouncementType.FESTIVAL.value else None,
            end_at=r.get("end_at") if r.get("announcement_type") == AnnouncementType.FESTIVAL.value else None,
        )
        for r in rows
    ]

    logger.info(
        "공지사항 조회 성공: type=%s, 반환 개수=%d", a_type.value, len(items)
    )
    return items


async def search_announcements(
    db: AsyncSession,
    find: str,
    search_type: AnnouncementSearchType,
    sort_by: AnnouncementSortType,
    page: int,
    page_size: int,
    keyword_ids: Optional[Sequence[int]] = None,
    announcement_type: Optional[AnnouncementType] = None,
    region: Optional[str] = None,
) -> AnnouncementSearchResponse:
    """
    제목/본문/출처 조건에 따라 공지/행사 게시물을 검색한다.
    Args:
        db: 데이터베이스 세션
        find: 검색어 (빈 문자열이면 검색어 필터 미적용)
        search_type: 검색할 필드 유형 (title, content, title_content, origin_url)
        sort_by: 정렬 기준 (recent: 최신순, popular: 조회수순)
        page: 페이지 번호 (1부터 시작)
        page_size: 페이지당 항목 수
        keyword_ids: 필터링할 키워드 ID 목록 (선택사항)
        announcement_type: 공지사항 타입 필터 (선택사항)
            - None: 전체 (공지 + 행사)
            - AnnouncementType.NOTICE: 공지사항만
            - AnnouncementType.FESTIVAL: 행사만
        region: 지역명 필터 (선택사항, 예: '서울특별시 성동구')
    Returns:
        AnnouncementSearchResponse: 검색 결과와 페이지네이션 메타데이터
    """
    find = find.strip()
    normalized_keyword_ids: Optional[list[int]] = None
    if keyword_ids:
        normalized_keyword_ids = list(dict.fromkeys(int(kid) for kid in keyword_ids))
        if not normalized_keyword_ids:
            normalized_keyword_ids = None

    logger.info(
        "공지/행사 검색 요청: find=%s, search_type=%s, sort_by=%s, page=%d, size=%d, keyword_ids=%s, announcement_type=%s, region=%s",
        find,
        search_type.value,
        sort_by.value,
        page,
        page_size,
        normalized_keyword_ids,
        announcement_type.value if announcement_type else None,
        region,
    )

    filter_conditions = []

    # PUBLISHED 상태만 조회
    filter_conditions.append(Announcement.status == AnnouncementStatus.PUBLISHED.value)

    if find:
        filter_conditions.append(_build_search_filter(find, search_type))

    if sort_by == AnnouncementSortType.POPULAR:
        recent_year_filter = Announcement.posted_at >= func.now() - text("INTERVAL '1 year'")
        filter_conditions.append(recent_year_filter)

    # announcement_type 필터링 조건 추가
    if announcement_type:
        filter_conditions.append(Announcement.announcement_type == announcement_type.value)

    # 지역 필터링 조건 추가 (상위/하위 지역 모두 포함)
    region_candidates = resolve_region_names_for_filter(region)
    if region_candidates:
        filter_conditions.append(Announcement.location.in_(region_candidates))

    # 키워드 필터링 조건 추가
    if normalized_keyword_ids:
        keyword_filtered_announcements = (
            select(announcement_keywords_table.c.announcement_id)
            .where(
                announcement_keywords_table.c.keyword_id.in_(normalized_keyword_ids)
            )
            .distinct()
        )
        filter_conditions.append(Announcement.id.in_(keyword_filtered_announcements))

    combined_filter = and_(*filter_conditions) if filter_conditions else and_()
    offset = (page - 1) * page_size

    count_stmt = select(func.count()).select_from(Announcement).where(combined_filter)

    if sort_by == AnnouncementSortType.POPULAR:
        order_columns = [desc(Announcement.view_count), desc(Announcement.posted_at)]
    else:
        # 최신순 정렬: 축제는 start_at 기준, 공지는 posted_at 기준
        if announcement_type == AnnouncementType.FESTIVAL:
            # start_at이 NULL이면 posted_at 사용
            order_columns = [desc(func.coalesce(Announcement.start_at, Announcement.posted_at))]
        elif announcement_type == AnnouncementType.NOTICE:
            order_columns = [desc(Announcement.posted_at)]
        else:
            # 전체 조회 시: 축제는 start_at, 공지는 posted_at 기준
            # CASE WHEN을 사용하여 타입별로 다른 컬럼 정렬
            order_columns = [
                desc(
                    func.case(
                        (Announcement.announcement_type == AnnouncementType.FESTIVAL.value,
                         func.coalesce(Announcement.start_at, Announcement.posted_at)),
                        else_=Announcement.posted_at
                    )
                )
            ]

    SELECT_COLUMNS = select_columns_for_list()
    list_stmt = (
        select(*SELECT_COLUMNS)
        .where(combined_filter)
        .order_by(*order_columns)
        .offset(offset)
        .limit(page_size)
    )

    try:
        total = (await db.execute(count_stmt)).scalar_one()
        rows = (await db.execute(list_stmt)).mappings().all()
    except SQLAlchemyError as exc:
        logger.exception(
            "공지/행사 검색 중 DB 오류 발생: find=%s, search_type=%s",
            find,
            search_type.value,
        )
        raise db_query_failed("검색 중 데이터베이스 오류가 발생했습니다.") from exc

    items = [
        AnnouncementItemResponse(
            id=row.get("id"),
            title=row.get("title"),
            summary=row.get("summary"),
            location=row.get("location"),
            posted_at=row.get("posted_at"),
            announcement_type=row.get("announcement_type"),
            thumbnail_url=row.get("thumbnail_url"),
            start_at=row.get("start_at") if row.get("announcement_type") == AnnouncementType.FESTIVAL.value else None,
            end_at=row.get("end_at") if row.get("announcement_type") == AnnouncementType.FESTIVAL.value else None,
        )
        for row in rows
    ]

    logger.info(
        "공지/행사 검색 성공: find=%s, type=%s, returned=%d, total=%d",
        find,
        search_type.value,
        len(items),
        total,
    )

    return AnnouncementSearchResponse(
        find=find,
        search_type=search_type,
        keyword_ids=normalized_keyword_ids,
        sort_by=sort_by,
        meta=PaginationMeta(page=page, page_size=page_size, total=total),
        items=items,
    )


# ---- 공지 조회(NOTICE) ----
def select_columns_for_notice_get():
    """
    공지사항(NOTICE) 목록 조회용 공통 컬럼 선택.

    region_code / RegionCode 조인 없이,
    Announcement.location 컬럼을 그대로 location 으로 노출합니다.
    """
    return (
        Announcement.id,
        Announcement.title,
        Announcement.summary,
        Announcement.location.label("location"),
        Announcement.posted_at,
        Announcement.announcement_type,
        Announcement.thumbnail_url,
        Announcement.view_count,
    )


async def get_notice(
    db: AsyncSession,
    page: int,
    page_size: int,
    region_name: str | None = None,
) -> NoticeSearchResponse:
    """
    공지사항(NOTICE)만 페이지네이션으로 조회합니다.
    정렬: posted_at DESC

    Args:
        db: 데이터베이스 세션
        page: 페이지 번호
        page_size: 페이지 크기
        region_name: 지역명 (선택사항, 예: '서울특별시 성동구')
                    => Announcement.location 에 저장된 값과 동일한 문자열 기준으로 필터링
    """
    logger.info(
        "공지 조회 요청: page=%d, page_size=%d, region=%s",
        page,
        page_size,
        region_name,
    )

    offset = (page - 1) * page_size

    # 🔸 지역 필터 후보 생성
    region_candidates = resolve_region_names_for_filter(region_name)

    # 총 개수 조회 (지역 필터 포함)
    count_stmt = select(func.count()).where(
        Announcement.announcement_type == AnnouncementType.NOTICE.value
    ).where(Announcement.status == AnnouncementStatus.PUBLISHED.value)  # PUBLISHED만 조회

    if region_candidates:
        count_stmt = count_stmt.where(Announcement.location.in_(region_candidates))


    # 목록 조회 (필요 컬럼만 선택, RegionCode 조인 없음)
    NOTICE_SELECT_COLUMNS = select_columns_for_notice_get()

    list_stmt = (
        select(*NOTICE_SELECT_COLUMNS)
        .where(Announcement.announcement_type == AnnouncementType.NOTICE.value)
        .where(Announcement.status == AnnouncementStatus.PUBLISHED.value)  # PUBLISHED만 조회
    )
    if region_candidates:
        list_stmt = list_stmt.where(Announcement.location.in_(region_candidates))

    list_stmt = (
        list_stmt.order_by(desc(Announcement.posted_at))
        .limit(page_size)
        .offset(offset)
    )

    try:
        total = (await db.execute(count_stmt)).scalar_one()
        rows = (await db.execute(list_stmt)).mappings().all()
        logger.debug("공지 조회 결과: total=%d, returned=%d", total, len(rows))
    except SQLAlchemyError:
        logger.exception(
            "공지 조회 중 DB 오류 발생: page=%d, page_size=%d", page, page_size
        )
        raise db_query_failed("공지 조회 중 데이터베이스 오류가 발생했습니다.")

    items = [
        NoticeSearchItem(
            id=r.get("id"),
            title=r.get("title"),
            summary=r.get("summary"),
            location=r.get("location"),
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

    logger.info(
        "공지 조회 성공: page=%d, size=%d, total=%d", page, page_size, total
    )
    return response


# ---- 행사 조회(FESTIVAL) ----
def select_columns_for_festival_get():
    """
    행사(FESTIVAL) 목록 조회용 공통 컬럼 선택.

    region_code / RegionCode 조인 없이,
    Announcement.location 컬럼을 그대로 location 으로 노출합니다.
    """
    return (
        Announcement.id,
        Announcement.title,
        Announcement.summary,
        Announcement.location.label("location"),
        Announcement.posted_at,
        Announcement.announcement_type,
        Announcement.thumbnail_url,
        Announcement.view_count,
        Announcement.start_at,
        Announcement.end_at,
    )


async def get_festival(
    db: AsyncSession,
    page: int,
    page_size: int,
    region_name: str | None = None,
) -> NoticeSearchResponse:
    """
    행사(FESTIVAL)만 페이지네이션으로 조회합니다.
    정렬: start_at DESC (start_at이 NULL이면 posted_at 사용)

    Args:
        db: 데이터베이스 세션
        page: 페이지 번호
        page_size: 페이지 크기
        region_name: 지역명 (선택사항, 예: '서울특별시 성동구')
                    => Announcement.location 에 저장된 값과 동일한 문자열 기준으로 필터링
    """
    logger.info(
        "행사 조회 요청: page=%d, page_size=%d, region=%s",
        page,
        page_size,
        region_name,
    )

    offset = (page - 1) * page_size

    # 🔸 지역 필터 후보 생성
    region_candidates = resolve_region_names_for_filter(region_name)

    # 총 개수 조회
    count_stmt = select(func.count()).where(
        Announcement.announcement_type == AnnouncementType.FESTIVAL.value
    ).where(Announcement.status == AnnouncementStatus.PUBLISHED.value)  # PUBLISHED만 조회
    if region_candidates:
        count_stmt = count_stmt.where(Announcement.location.in_(region_candidates))

    FESTIVAL_SELECT_COLUMNS = select_columns_for_festival_get()

    list_stmt = (
        select(*FESTIVAL_SELECT_COLUMNS)
        .where(Announcement.announcement_type == AnnouncementType.FESTIVAL.value)
        .where(Announcement.status == AnnouncementStatus.PUBLISHED.value)  # PUBLISHED만 조회
    )
    if region_candidates:
        list_stmt = list_stmt.where(Announcement.location.in_(region_candidates))

    # 정렬: 축제는 start_at 기준 (start_at이 NULL이면 posted_at 사용)
    list_stmt = (
        list_stmt.order_by(desc(func.coalesce(Announcement.start_at, Announcement.posted_at)))
        .limit(page_size)
        .offset(offset)
    )

    try:
        total = (await db.execute(count_stmt)).scalar_one()
        rows = (await db.execute(list_stmt)).mappings().all()
        logger.debug("행사 조회 결과: total=%d, returned=%d", total, len(rows))
    except SQLAlchemyError:
        logger.exception(
            "행사 조회 중 DB 오류 발생: page=%d, page_size=%d", page, page_size
        )
        raise db_query_failed("행사 조회 중 데이터베이스 오류가 발생했습니다.")

    items = [
        NoticeSearchItem(  # 스키마 재사용
            id=r.get("id"),
            title=r.get("title"),
            summary=r.get("summary"),
            location=r.get("location"),
            # region_name / region_code 사용 안 함
            posted_at=r.get("posted_at"),
            announcement_type=r.get("announcement_type"),
            thumbnail_url=r.get("thumbnail_url"),
            view_count=r.get("view_count"),
            start_at=r.get("start_at"),  # FESTIVAL이므로 항상 포함
            end_at=r.get("end_at"),  # FESTIVAL이므로 항상 포함
        )
        for r in rows
    ]

    response = NoticeSearchResponse(
        items=items,
        meta=PaginationMeta(page=page, page_size=page_size, total=total),
    )

    logger.info(
        "행사 조회 성공: page=%d, size=%d, total=%d", page, page_size, total
    )
    return response


# ---- 상세 조회 ----
async def get_announcement_detail(
    db: AsyncSession, announcement_id: int, user_id: Optional[int] = None
) -> AnnouncementDetailResponse:
    """
    단일 게시물을 id로 조회.
    - location: Announcement.location 값을 그대로 반환
    - images: file_type이 image인 attachment의 file_url 목록
    - attachments: file_type이 image가 아닌 attachment들의 정보 (file_url, file_name)
    - is_bookmarked: 로그인한 사용자의 북마크 여부 (user_id가 제공된 경우)

    Args:
        db: 데이터베이스 세션
        announcement_id: 공지사항 ID
        user_id: 사용자 ID (선택사항, 로그인한 경우에만 제공)
    """
    logger.info("상세 조회 요청: announcement_id=%d, user_id=%s", announcement_id, user_id)

    # RegionCode / region_code 사용 제거
    # RC = aliased(RegionCode)

    # 1. 기본 정보 조회
    stmt = (
        select(
            Announcement.title,
            Announcement.content_text,
            Announcement.location.label("location"),  # 코드 대신 location 하나만 사용
            Announcement.origin_url,
            Announcement.posted_at,
            Announcement.announcement_type,
            Announcement.view_count,
            Announcement.start_at,
            Announcement.end_at,
            Announcement.id,
        )
        .where(Announcement.id == announcement_id)
        .where(Announcement.status == AnnouncementStatus.PUBLISHED.value)  # PUBLISHED만 조회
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
        logger.info(
            "조회수 증가 성공: announcement_id=%d (%d -> %d)",
            announcement_id,
            view_count,
            new_view_count,
        )
    except SQLAlchemyError:
        # 조회수 증가는 부가기능이므로 실패해도 상세 응답은 제공
        await db.rollback()
        new_view_count = view_count  # 실패 시 원래 조회수 사용
        logger.warning(
            "조회수 증가 실패: announcement_id=%d (조회수 유지: %d)",
            announcement_id,
            view_count,
        )

    # 타입에 따라 start/end 포함 여부 결정
    a_type = row.get("announcement_type")
    start_at = (
        row.get("start_at") if a_type == AnnouncementType.FESTIVAL.value else None
    )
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
        logger.exception(
            "첨부파일 조회 실패: announcement_id=%d, error=%s",
            announcement_id,
            str(e),
        )
        attachments = []

    # 이미지와 일반 첨부파일 분리
    images = [att.file_url for att in attachments if att.file_type == "image"]
    other_attachments = [
        {"file_url": att.file_url, "file_name": att.file_name}
        for att in attachments
        if att.file_type != "image"
    ]

    # 북마크 여부 확인
    # 로그인 안된 경우: False, 로그인된 경우: 실제 북마크 상태 확인
    if user_id is not None:
        try:
            from src.bookmark.service import get_bookmark

            bookmark = await get_bookmark(db, user_id, announcement_id)
            is_bookmarked = bookmark is not None
        except Exception as e:
            logger.warning(
                f"북마크 확인 실패: user_id={user_id}, announcement_id={announcement_id} - {str(e)}"
            )
            is_bookmarked = False  # 실패 시 False로 설정
    else:
        is_bookmarked = False  # 로그인 안된 경우 False

    resp = AnnouncementDetailResponse(
        title=row.get("title"),
        content_text=row.get("content_text"),
        location=row.get("location"),
        origin_url=row.get("origin_url"),
        posted_at=row.get("posted_at"),
        announcement_type=a_type,
        view_count=new_view_count,  # 증가된 값 반영
        start_at=start_at,
        end_at=end_at,
        is_bookmarked=is_bookmarked,
        attachments=[AttachmentResponse(**att) for att in other_attachments],
        images=images,
    )

    logger.info(
        "상세 조회 성공: announcement_id=%d, type=%s, is_bookmarked=%s",
        announcement_id,
        a_type,
        is_bookmarked,
    )
    return resp


async def delete_announcement(
    db: AsyncSession,
    announcement_id: int
) -> dict:
    """
    공지/행사 삭제 (관리자 전용)
    
    Args:
        db: 데이터베이스 세션
        announcement_id: 삭제할 공지/행사 ID
    
    Returns:
        dict: 삭제 결과 메시지
    
    Raises:
        announcement_not_found: 공지/행사를 찾을 수 없는 경우
        db_query_failed: 데이터베이스 오류
    """
    logger.info(f"공지/행사 삭제 시도: announcement_id={announcement_id}")
    
    # 공지/행사 존재 확인
    announcement_query = select(Announcement).where(Announcement.id == announcement_id)
    announcement_result = await db.execute(announcement_query)
    announcement = announcement_result.scalar_one_or_none()
    
    if not announcement:
        raise announcement_not_found(f"공지/행사를 찾을 수 없습니다. (ID: {announcement_id})")
    
    try:
        # 삭제 실행
        await db.execute(delete(Announcement).where(Announcement.id == announcement_id))
        await db.commit()
        
        logger.info(f"공지/행사 삭제 성공: announcement_id={announcement_id}")
        return {"message": "공지/행사가 성공적으로 삭제되었습니다."}
    except SQLAlchemyError as exc:
        await db.rollback()
        logger.exception(f"공지/행사 삭제 중 DB 오류 발생: announcement_id={announcement_id}")
        raise db_query_failed("삭제 중 데이터베이스 오류가 발생했습니다.") from exc
