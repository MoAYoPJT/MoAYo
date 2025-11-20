"""
커뮤니티 라우터 - 주제 관련
"""
import logging
import asyncio
import json
from typing import List

from fastapi import APIRouter, Depends, status
from fastapi.responses import StreamingResponse
from sqlalchemy.ext.asyncio import AsyncSession

from src.auth.dependencies import get_current_user
from src.auth.models import User
from ...database import get_db, async_session
from ..schemas import TopicResponse, TopicInterestSyncRequest, TopicInterestSyncResponse, TopicSimpleResponse
from ..services.topic_service import get_topics, get_topics_with_interest_count, update_topic_interests, get_user_topic_interests, get_hot_topics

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

#Hot topic
@router.get("/hot-topics/stream")
async def stream_hot_topics(
    update_interval: int = 3600  # 기본 60분(3600초)마다 업데이트
):
    """
    SSE를 통해 실시간으로 핫토픽 순위를 스트리밍

    **주의**: SSE는 요청을 오래 유지하므로, DB 세션을 무한 루프 내부에서 유지하면 안 됩니다.
    매 루프마다 새 세션을 열고 닫아야 합니다.
    """
    async def event_generator():
        """SSE 이벤트 생성기"""
        try:
            while True:
                # 매 루프마다 새 세션을 열고 닫기 (세션을 오래 유지하지 않음)
                # 이렇게 하면 SSE의 무한 루프 내부에서 세션이 오래 유지되지 않아
                # "another operation is in progress" 오류를 방지할 수 있습니다.
                success = False

                try:
                    # 새 세션 생성 및 사용
                    # async with가 자동으로 세션을 닫고 연결을 풀로 반환함
                    async with async_session() as db:
                        # 핫토픽 데이터 조회
                        hot_topics = await get_hot_topics(db, days=7, limit=5)

                        # JSON 형식으로 데이터 전송
                        data = hot_topics.model_dump_json()
                        yield f"data: {data}\n\n"
                        success = True

                except Exception as db_error:
                    # DB 조회 오류 발생 시
                    logger.error(f"핫토픽 데이터 조회 오류: {db_error}", exc_info=True)
                    error_data = json.dumps({"error": f"데이터 조회 실패: {str(db_error)}"})
                    yield f"data: {error_data}\n\n"
                    # 오류 발생 시 연결이 정리될 시간을 주기 위해 짧은 대기
                    await asyncio.sleep(1)

                # 지정된 간격만큼 대기 (세션은 이미 닫힌 상태)
                await asyncio.sleep(update_interval)

        except asyncio.CancelledError:
            logger.info("핫토픽 SSE 스트림 종료")
            raise
        except Exception as e:
            logger.error(f"핫토픽 SSE 스트림 오류: {e}", exc_info=True)
            error_data = json.dumps({"error": str(e)})
            yield f"data: {error_data}\n\n"

    return StreamingResponse(
        event_generator(),
        media_type="text/event-stream",
        headers={
            "Cache-Control": "no-cache",
            "Connection": "keep-alive",
            "X-Accel-Buffering": "no"
        }
    )
