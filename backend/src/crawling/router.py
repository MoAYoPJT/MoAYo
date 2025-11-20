"""
크롤링 관련 API 라우터
"""

import logging

from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from typing import Dict
from .service import run_crawling_test
from .schemas import (
    CrawlingTestRequest,
    CrawlingTestResponse,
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


@router.post("/test/festival", response_model=Dict)
async def test_festival_crawling(
    db: AsyncSession = Depends(get_db)
):
    """
    축제 크롤링 테스트 엔드포인트
    
    실행 시간: 약 1-2분 (max_pages=1)
    """
    from .scheduler_service import crawl_all_festivals_integrated

    result = await crawl_all_festivals_integrated(db)
    return result

