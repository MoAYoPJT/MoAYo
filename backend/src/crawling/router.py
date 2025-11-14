"""
크롤링 관련 API 라우터
"""

import logging

from fastapi import APIRouter, Depends, status, Query
from sqlalchemy.ext.asyncio import AsyncSession

from .service import run_crawling_test
from .schemas import (
    CrawlingTestRequest,
    CrawlingTestResponse,
    PendingAnnouncementResponse,
    PendingAnnouncementsListResponse,
    BatchClassifyRequest,
    BatchClassifyResponse,
)
from .classification_service import (
    get_pending_announcements,
    batch_classify_and_update_announcements,
)
from ..database import get_db

logger = logging.getLogger(__name__)

router = APIRouter()


@router.post("/test", response_model=CrawlingTestResponse, status_code=status.HTTP_200_OK)
async def test_crawling(
    test_request: CrawlingTestRequest,
    db: AsyncSession = Depends(get_db)
):
    """
    **역할**: 크롤링 테스트를 실행합니다 (인증 없이).\n
    **사용처**: 개발/테스트 환경에서 크롤링 기능을 테스트할 때 사용됩니다.\n
    **권한**: 인증 불필요 (테스트 전용)\n

    **주의사항**:
    - 로컬 도커 DB를 사용합니다.
    - 크롤링 실행은 시간이 걸릴 수 있습니다.
    - 프로덕션 환경에서는 사용하지 마세요.

    **Args**:
    - `test_request` (CrawlingTestRequest): 크롤링 테스트 요청 데이터.
      - `max_items_per_office` (Optional[int]): 각 사이트당 최대 크롤링 개수 (None이면 config 값 사용, 기본값: 20, 최대: 100).
      - `office_names` (Optional[List[str]]): 크롤링할 사이트 이름 리스트 (None이면 전체).

    **Returns**:
    - 크롤링 테스트 결과 딕셔너리.
      - `success` (bool): 성공 여부.
      - `message` (str): 결과 메시지.
      - `list_items` (Optional[int]): 목록 페이지에서 추출한 항목 수.
      - `detail_items` (Optional[int]): 상세 페이지에서 추출한 항목 수.
      - `sites` (Optional[List[str]]): 크롤링한 사이트 목록.
      - `error` (Optional[str]): 오류 메시지 (실패 시).

    **Raises**:
    - `HTTPException` (500): 크롤링 실행 중 오류 발생 시.
    """
    # max_items_per_office가 None이면 config 값 사용
    max_items = test_request.max_items_per_office
    if max_items is None:
        from .config import MAX_ITEMS_PER_OFFICE
        max_items = MAX_ITEMS_PER_OFFICE

    logger.info(f"크롤링 테스트 API 호출 (인증 없이): max_items={max_items}, offices={test_request.office_names}")

    result = await run_crawling_test(
        db=db,
        max_items_per_office=max_items,
        office_names=test_request.office_names,
        auto_save_to_db=test_request.auto_save_to_db
    )

    logger.info(f"크롤링 테스트 API 완료: success={result.get('success')}")
    return CrawlingTestResponse(**result)


# ---- GPU 서버용 API 엔드포인트 ----
@router.get(
    "/gpu/pending",
    response_model=PendingAnnouncementsListResponse,
    status_code=status.HTTP_200_OK,
    responses={
        200: {"description": "PENDING 상태인 공지사항 목록을 반환합니다."},
        500: {"description": "데이터베이스 조회 중 내부 서버 오류가 발생했습니다."},
    },
)
async def get_pending_announcements_endpoint(
    limit: int = Query(100, ge=1, le=500, description="조회할 최대 개수"),
    db: AsyncSession = Depends(get_db),
):
    """
    **역할**: PENDING 상태인 공지사항 목록을 조회합니다. (GPU 서버에서 키워드 분류용)
    **사용처**: GPU 서버에서 키워드 분류를 위해 PENDING 공지사항을 가져올 때 사용됩니다.
    **권한**: 없음 (인증 불필요 - 내부 서비스용)

    **Args**:
    - `limit` (int): 조회할 최대 개수 (기본값: 100, 최대: 500)

    **Returns**:
    - `PendingAnnouncementsListResponse`: PENDING 상태인 공지사항 목록
    """
    logger.info("[API 호출] GET /crawling/gpu/pending, limit=%d", limit)
    announcements = await get_pending_announcements(db, limit=limit)

    return PendingAnnouncementsListResponse(
        announcements=[
            PendingAnnouncementResponse(
                id=ann["id"],
                title=ann["title"],
                content_text=ann.get("content_text"),
                summary=ann.get("summary"),
            )
            for ann in announcements
        ],
        total=len(announcements),
    )


@router.post(
    "/gpu/classify",
    response_model=BatchClassifyResponse,
    status_code=status.HTTP_200_OK,
    responses={
        200: {"description": "배치 키워드 분류 및 상태 업데이트가 완료되었습니다."},
        500: {"description": "데이터베이스 업데이트 중 내부 서버 오류가 발생했습니다."},
    },
)
async def batch_classify_announcements_endpoint(
    request: BatchClassifyRequest = ...,
    db: AsyncSession = Depends(get_db),
):
    """
    **역할**: 여러 공지사항에 키워드를 연결하고 상태를 PUBLISHED로 업데이트합니다 (배치 처리).
    **사용처**: GPU 서버에서 여러 공지사항의 키워드 분류를 완료한 후 한 번에 호출합니다.
    **권한**: 없음 (인증 불필요 - 내부 서비스용)

    **Args**:
    - `request` (BatchClassifyRequest): 배치 분류 요청
      - `classifications` (List[BatchClassifyItem]): 분류 요청 목록
        - `announcement_id` (int): 공지사항 ID
        - `keyword` (str): 분류된 키워드 (카테고리)

    **Returns**:
    - `BatchClassifyResponse`: 배치 처리 결과
    """
    logger.info(
        "[API 호출] POST /crawling/gpu/classify, 총 %d건",
        len(request.classifications),
    )

    # 딕셔너리 리스트로 변환
    classifications = [
        {"announcement_id": item.announcement_id, "keyword": item.keyword}
        for item in request.classifications
    ]

    result = await batch_classify_and_update_announcements(
        db=db,
        classifications=classifications,
    )

    return BatchClassifyResponse(
        total=result["total"],
        success_count=result["success_count"],
        failed_count=result["failed_count"],
        results=result["results"],
    )

