"""
커뮤니티 라우터 - 주제 관련
"""
import logging
from typing import List

from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from src.auth.dependencies import get_current_user
from src.auth.models import User
from ...database import get_db
from ..schemas import TopicResponse, TopicInterestSyncRequest, TopicInterestSyncResponse, TopicSimpleResponse
from ..services.topic_service import get_topics, get_topics_with_interest_count, update_topic_interests, get_user_topic_interests

# 로거 설정
logger = logging.getLogger(__name__)

router = APIRouter()

# Topic Endpoints

@router.get("/topics", status_code=status.HTTP_200_OK, response_model=List[TopicSimpleResponse])
async def get_topics_endpoint(db: AsyncSession = Depends(get_db)):
    """
    **역할**: 모든 주제 목록을 조회합니다.\n
    **사용처**: 게시글 작성 시 주제 선택 드롭다운 등에서 사용됩니다.\n
    **권한**: 없음 (공개)\n

    **Returns**:
    - `List[TopicSimpleResponse]`: 주제 목록.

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


@router.get(
    "/my-interest",
    response_model=List[TopicResponse],
    status_code=status.HTTP_200_OK,
    summary="사용자 관심 주제 목록 조회",
)
async def list_my_topic_interests(
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """
    **역할**: 현재 로그인한 사용자가 관심있는 주제 목록을 조회합니다.\n
    **권한**: 로그인 필요\n

    **Returns**:
    - `List[TopicResponse]`: 관심 주제 목록.
    """
    logger.info("사용자 관심 주제 목록 조회 시도: user_id=%d", current_user.id)
    return await get_user_topic_interests(db=db, user_id=current_user.id)


@router.patch(
    "/my-interest",
    response_model=TopicInterestSyncResponse,
    status_code=status.HTTP_200_OK,
    summary="사용자 관심 주제 동기화",
)
async def update_my_topic_interests(
    request: TopicInterestSyncRequest,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """
    **역할**: 현재 로그인한 사용자의 관심 주제 목록을 동기화합니다.\n
    **로직**: 요청으로 전달된 `topic_ids`만 활성 상태로 유지하고 나머지는 자동으로 비활성화합니다.\n
    **권한**: 로그인 필요\n

    **Returns**:
    - `TopicInterestSyncResponse`: 동기화된 관심 주제 ID 목록.

    **Raises**:
    - `TopicNotFoundException`: 요청에 포함된 주제 ID 중 유효하지 않은 ID가 있을 경우.
    """
    logger.info(
        "관심 주제 동기화 시도: user_id=%d, topic_ids=%s",
        current_user.id,
        request.topic_ids,
    )

    return await update_topic_interests(
        db=db, user_id=current_user.id, payload=request
    )