"""
GPU 라우터 모듈
GPU 서버에서 사용하는 API 엔드포인트를 제공합니다.
"""
import logging
from fastapi import APIRouter, Depends, status, Query
from sqlalchemy.ext.asyncio import AsyncSession

from .dependencies import verify_api_key
from .service import (
    get_pending_announcements,
    batch_classify_and_update_announcements,
)
from .schemas import (
    PendingAnnouncementResponse,
    PendingAnnouncementsListResponse,
    BatchClassifyRequest,
    BatchClassifyResponse,
)
from ..database import get_db

# 로거 설정
logger = logging.getLogger(__name__)

router = APIRouter()


@router.get(
    "/pending",
    response_model=PendingAnnouncementsListResponse,
    status_code=status.HTTP_200_OK,
    responses={
        200: {"description": "PENDING 상태인 공지사항 목록을 반환합니다."},
        401: {"description": "API Key 인증 실패"},
        500: {"description": "데이터베이스 조회 중 내부 서버 오류가 발생했습니다."},
    },
)
async def get_pending_announcements_endpoint(
    limit: int = Query(100, ge=1, le=500, description="조회할 최대 개수"),
    db: AsyncSession = Depends(get_db),
    api_key: str = Depends(verify_api_key),
):
    """
    **역할**: PENDING 상태인 공지사항 목록을 조회합니다. (GPU 서버에서 키워드 분류용)
    **사용처**: GPU 서버에서 키워드 분류를 위해 PENDING 공지사항을 가져올 때 사용됩니다.
    **권한**: API Key 인증 필요 (GPU 서버만 접근 가능)

    **Args**:
    - `limit` (int): 조회할 최대 개수 (기본값: 100, 최대: 500)

    **Returns**:
    - `PendingAnnouncementsListResponse`: PENDING 상태인 공지사항 목록
    """
    logger.info("[GPU API 호출] GET /gpu/pending, limit=%d", limit)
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
    "/classify",
    response_model=BatchClassifyResponse,
    status_code=status.HTTP_200_OK,
    responses={
        200: {"description": "배치 키워드 분류 및 상태 업데이트가 완료되었습니다."},
        401: {"description": "API Key 인증 실패"},
        500: {"description": "데이터베이스 업데이트 중 내부 서버 오류가 발생했습니다."},
    },
)
async def batch_classify_announcements_endpoint(
    request: BatchClassifyRequest = ...,
    db: AsyncSession = Depends(get_db),
    api_key: str = Depends(verify_api_key),
):
    """
    **역할**: 여러 공지사항에 키워드를 연결하고 상태를 PUBLISHED로 업데이트합니다 (배치 처리).
    **사용처**: GPU 서버에서 여러 공지사항의 키워드 분류를 완료한 후 한 번에 호출합니다.
    **권한**: API Key 인증 필요 (GPU 서버만 접근 가능)

    **Args**:
    - `request` (BatchClassifyRequest): 배치 분류 요청
      - `classifications` (List[BatchClassifyItem]): 분류 요청 목록
        - `announcement_id` (int): 공지사항 ID
        - `keyword` (str): 분류된 키워드 (카테고리)

    **Returns**:
    - `BatchClassifyResponse`: 배치 처리 결과
    """
    logger.info(
        "[GPU API 호출] POST /gpu/classify, 총 %d건",
        len(request.classifications),
    )

    # 딕셔너리 리스트로 변환
    classifications = [
        {
            "announcement_id": item.announcement_id,
            "keyword": item.keyword,
            "title": item.title  # 제목도 함께 전달
        }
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
