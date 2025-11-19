import logging
from typing import Optional

from fastapi import APIRouter, Depends, status, Query, Path
from sqlalchemy.ext.asyncio import AsyncSession

from src.database import get_db
from src.auth.dependencies import get_optional_user
from src.auth.models import User
from src.admin.dependencies import get_admin_user
from .schemas import (
    MainAnnouncementsResponse,
    NoticeSearchResponse,
    AnnouncementDetailResponse,
    AnnouncementSearchResponse,
)
from .service import (
    fetch_latest_by_type,
    get_notice,
    get_festival,
    get_announcement_detail,
    search_announcements,
    delete_announcement,
)
from .constants import (
    AnnouncementType,
    AnnouncementSearchType,
    AnnouncementSortType,
    MAIN_LIMIT,
    DEFAULT_PAGE_SIZE,
    MAX_PAGE_SIZE,
)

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
async def get_main_announcements(
    db: AsyncSession = Depends(get_db),
    region: str | None = Query(None, description="지역명 (예: '서울특별시 성동구')")
):
    """
    **역할**: 메인 페이지용으로 최신 공지(NOTICE) 10건과 행사(FESTIVAL) 10건을 조회하여 반환합니다.\n
    **사용처**: 메인 페이지에서 최신 공지사항과 행사 정보를 표시할 때 사용됩니다.\n
    **권한**: 없음 (인증 불필요)\n

    **Args**:
    - `region` (str, optional): 지역명 필터 (예: '서울특별시 성동구').

    **Returns**:
    - `MainAnnouncementsResponse`: `notices`(공지 10건)와 `festivals`(행사 10건)를 포함한 응답 객체.
    """
    notices = await fetch_latest_by_type(db, AnnouncementType.NOTICE, MAIN_LIMIT, region)
    festivals = await fetch_latest_by_type(db, AnnouncementType.FESTIVAL, MAIN_LIMIT, region)

    logger.info(
        "[API 성공] /announcements/main - 공지 %d개, 행사 %d개 반환",
        len(notices),
        len(festivals),
    )

    return MainAnnouncementsResponse(notices=notices, festivals=festivals)


@router.get(
    "/notice",
    response_model=NoticeSearchResponse,
    status_code=status.HTTP_200_OK,
    responses={
        200: {"description": "공지사항(NOTICE) 목록을 페이지네이션으로 반환합니다."},
        500: {"description": "데이터베이스 조회 중 내부 서버 오류가 발생했습니다."},
    },
)
async def search_notice_endpoint(
    page: int = Query(1, ge=1, description="조회할 페이지(1부터)"),
    page_size: int = Query(DEFAULT_PAGE_SIZE, ge=1, le=MAX_PAGE_SIZE, description="페이지 크기"),
    region: str | None = Query(None, description="지역명 (예: '서울특별시 성동구')"),
    db: AsyncSession = Depends(get_db),
):
    """
    **역할**: 공지사항(NOTICE) 목록을 페이지네이션으로 조회합니다.\n
    **사용처**: 사용자 또는 관리자가 공지사항 목록을 검색하고 페이지별로 확인할 때 사용됩니다.\n
    **권한**: 없음 (인증 불필요)\n

    **Args**:
    - `page` (int, optional): 조회할 페이지 번호 (1부터 시작). 기본값은 1입니다.
    - `page_size` (int, optional): 페이지당 반환할 항목의 수. 기본값은 10이며, 최대 50까지 가능합니다.
    - `region` (str, optional): 지역명 필터 (예: '서울특별시 성동구').

    **Returns**:
    - `NoticeSearchResponse`: 조회된 공지사항 목록 (`items`)과 페이지네이션 메타데이터 (`meta`)를 포함하는 응답 객체.
    """
    logger.info("[API 호출] /search/notice page=%d, size=%d, region=%s", page, page_size, region)
    return await get_notice(db=db, page=page, page_size=page_size, region_name=region)


@router.get(
    "/festival",
    response_model=NoticeSearchResponse,  # 스키마 재사용
    status_code=status.HTTP_200_OK,
    responses={
        200: {"description": "행사(FESTIVAL) 목록을 페이지네이션으로 반환합니다."},
        500: {"description": "데이터베이스 조회 중 내부 서버 오류가 발생했습니다."},
    },
)
async def search_festival_endpoint(
    page: int = Query(1, ge=1, description="조회할 페이지(1부터)"),
    page_size: int = Query(DEFAULT_PAGE_SIZE, ge=1, le=MAX_PAGE_SIZE, description="페이지 크기"),
    region: str | None = Query(None, description="지역명 (예: '서울특별시 성동구')"),
    db: AsyncSession = Depends(get_db),
):
    """
    **역할**: 행사(FESTIVAL) 목록을 페이지네이션으로 조회합니다.\n
    **사용처**: 사용자 또는 관리자가 행사 목록을 검색하고 페이지별로 확인할 때 사용됩니다.\n
    **권한**: 없음 (인증 불필요)\n

    **Args**:
    - `page` (int, optional): 조회할 페이지 번호 (1부터 시작). 기본값은 1입니다.
    - `page_size` (int, optional): 페이지당 반환할 항목의 수. 기본값은 10이며, 최대 50까지 가능합니다.
    - `region` (str, optional): 지역명 필터 (예: '서울특별시 성동구').

    **Returns**:
    - `NoticeSearchResponse`: 조회된 행사 목록 (`items`)과 페이지네이션 메타데이터 (`meta`)를 포함하는 응답 객체.
    """
    logger.info("[API 호출] /search/festival page=%d, size=%d, region=%s", page, page_size, region)
    return await get_festival(db=db, page=page, page_size=page_size, region_name=region)


@router.get(
    "/search",
    response_model=AnnouncementSearchResponse,
    summary="공지·행사 검색",
    responses={
        200: {"description": "검색 조건과 정렬 옵션을 적용한 공지·행사 목록을 반환합니다."}
    },
)
async def search_announcements_endpoint(
    find: str | None = Query(None, min_length=0, max_length=100, description="검색어"),
    search_type: AnnouncementSearchType = AnnouncementSearchType.TITLE_AND_CONTENT,
    sort_by: AnnouncementSortType = AnnouncementSortType.RECENT,
    page: int = Query(1, ge=1),
    page_size: int = Query(DEFAULT_PAGE_SIZE, ge=1, le=MAX_PAGE_SIZE),
    keyword_ids: list[int] | None = Query(
        None, description="필터링할 키워드 ID. 여러 개 선택 시 반복 지정"
    ),
    announcement_type: AnnouncementType | None = Query(
        None, description="공지사항 타입 필터 (NOTICE: 공지만, FESTIVAL: 행사만, None: 전체)"
    ),
    region: str | None = Query(None, description="지역명 (예: '서울특별시 성동구')"),
    db: AsyncSession = Depends(get_db),
):
    """
    검색어/키워드 필터와 정렬 옵션을 조합해 공지·행사 목록을 조회합니다.

    **파라미터 설명:**
    - `find` (str, optional): 검색어. 비워두면 검색어 필터는 적용되지 않고 다른 필터만 적용됩니다.
    - `search_type` (AnnouncementSearchType): 검색할 필드 유형.
      - `title`: 제목만 검색
      - `content`: 본문만 검색
      - `title_content`: 제목 또는 본문 검색 (기본값)
      - `origin_url`: 원본 URL 검색
    - `sort_by` (AnnouncementSortType): 정렬 기준.
      - `recent`: 최신순 (기본값, 게시일 내림차순)
      - `popular`: 조회수순 (최근 1년 이내 게시물만 대상, 조회수 내림차순 → 게시일 내림차순)
    - `page` (int): 조회할 페이지 번호 (1부터 시작, 기본값: 1)
    - `page_size` (int): 페이지당 반환할 항목의 수 (기본값: 10, 최대: 50)
    - `keyword_ids` (List[int], optional): 필터링할 키워드 ID 목록. 여러 개 선택 시 `keyword_ids=1&keyword_ids=2`와 같이 반복 지정합니다.
    - `announcement_type` (AnnouncementType, optional): 공지사항 타입 필터.
      - `None` 또는 파라미터 생략: 전체 (공지 + 행사)
      - `NOTICE`: 공지사항만 필터링
      - `FESTIVAL`: 행사만 필터링
    - `region` (str, optional): 지역명 필터 (예: '서울특별시 성동구')

    **사용 예시:**
    - 전체 검색: `/api/announcements/search?find=축제`
    - 공지만 검색: `/api/announcements/search?find=축제&announcement_type=NOTICE`
    - 행사만 검색: `/api/announcements/search?find=축제&announcement_type=FESTIVAL`
    - 타입 필터만 (검색어 없이): `/api/announcements/search?announcement_type=FESTIVAL`
    - 지역 필터: `/api/announcements/search?find=축제&region=서울특별시 성동구`
    """
    find_value = find.strip() if find else ""
    return await search_announcements(
        db=db,
        find=find_value,
        search_type=search_type,
        sort_by=sort_by,
        page=page,
        page_size=page_size,
        keyword_ids=keyword_ids,
        announcement_type=announcement_type,
        region=region,
    )


@router.get(
    "/{announcement_id}",
    response_model=AnnouncementDetailResponse,
    status_code=status.HTTP_200_OK,
    responses={
        200: {"description": "단일 게시물 상세 정보를 반환합니다."},
        404: {"description": "요청한 게시물을 찾을 수 없습니다."},
        500: {"description": "데이터베이스 조회 중 내부 서버 오류가 발생했습니다."},
    },
)
async def get_announcement_detail_endpoint(
    announcement_id: int = Path(..., ge=1, description="조회할 게시물 ID"),
    current_user: Optional[User] = Depends(get_optional_user),
    db: AsyncSession = Depends(get_db),
):
    """
    **역할**: 특정 공지사항의 상세 정보를 조회합니다.\n
    **사용처**: 사용자가 특정 공지사항 또는 행사의 상세 내용을 확인할 때 사용됩니다.\n
    **권한**: 선택적 인증 (로그인 여부에 따라 북마크 정보 포함)\n

    **Args**:
    - `announcement_id` (int): 조회할 게시물 ID.
    - `current_user` (Optional[User]): 현재 로그인한 사용자 정보 (선택 사항).

    **Returns**:
    - `AnnouncementDetailResponse`: 요청한 게시물 상세 정보.
        - `announcement_type`이 `FESTIVAL`일 경우에만 `start_at`, `end_at`이 포함됩니다.
        - 로그인한 사용자인 경우 `is_bookmarked` 필드가 포함됩니다.
    """
    user_id = current_user.id if current_user else None
    logger.info("[API 호출] GET /announcements/%s, user_id=%s", announcement_id, user_id)
    return await get_announcement_detail(db=db, announcement_id=announcement_id, user_id=user_id)


@router.delete(
    "/{announcement_id}",
    status_code=status.HTTP_200_OK,
    summary="공지/행사 삭제",
    responses={
        200: {"description": "공지/행사가 성공적으로 삭제되었습니다."},
        404: {"description": "요청한 공지/행사를 찾을 수 없습니다."},
        403: {"description": "관리자 권한이 필요합니다."},
        401: {"description": "인증 토큰이 없거나 유효하지 않습니다."},
    },
)
async def delete_announcement_endpoint(
    announcement_id: int = Path(..., ge=1, description="삭제할 공지/행사 ID"),
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_admin_user),
):
    """
    **역할**: 특정 공지/행사를 삭제합니다.\n
    **사용처**: 관리자 대시보드에서 공지/행사를 삭제할 때 사용됩니다.\n
    **권한**: 관리자만 (Bearer Token 필요, role='admin')\n

    **Args**:
    - `announcement_id` (int): 삭제할 공지/행사 ID.

    **Returns**:
    - `dict`: 삭제 결과 메시지.

    **Raises**:
    - `HTTPException` (404): 해당 ID의 공지/행사를 찾을 수 없는 경우.
    - `HTTPException` (403): 관리자 권한이 없는 경우.
    - `HTTPException` (401): 인증 토큰이 없거나 유효하지 않은 경우.
    """
    logger.info("[API 호출] DELETE /announcements/%s, admin_user_id=%s", announcement_id, current_user.id)
    return await delete_announcement(db=db, announcement_id=announcement_id)

