"""
커뮤니티 라우터 - 주제 관련
"""
import logging
from typing import List

from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from ...database import get_db
from ..schemas import TopicResponse
from ..services.topic_service import get_topics, get_topics_with_interest_count

# 로거 설정
logger = logging.getLogger(__name__)

router = APIRouter()

# Topic Endpoints

@router.get("/topics", status_code=status.HTTP_200_OK, response_model=List[TopicResponse])
async def get_topics_endpoint(db: AsyncSession = Depends(get_db)):
    """
    **역할**: 모든 주제 목록을 조회합니다.\n
    **사용처**: 게시글 작성 시 주제 선택 드롭다운 등에서 사용됩니다.\n
    **권한**: 없음 (공개)\n

    **Returns**:
    - `List[TopicResponse]`: 주제 목록.

    **Raises**:
    - 없음
    """
    logger.info("주제 목록 조회 API 호출")
    return await get_topics(db)


@router.get("/topics-interest", status_code=status.HTTP_200_OK, response_model=List[TopicResponse])
async def get_topics_interest_endpoint(db: AsyncSession = Depends(get_db)):
    """
    **역할**: 모든 주제 목록과 각 주제에 관심있는 사용자 수를 조회합니다.\n
    **사용처**: 주제 목록 표시 및 관심도 순 정렬 등에 사용됩니다.\n
    **권한**: 없음 (공개)\n

    **Returns**:
    - `List[TopicResponse]`: 주제 목록 (interest_count 포함).

    **Raises**:
    - 없음
    """
    logger.info("주제별 관심 사용자 수 포함 목록 조회 API 호출")
    return await get_topics_with_interest_count(db)