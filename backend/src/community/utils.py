"""
커뮤니티 유틸리티 함수
"""
import logging

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, update, func

from src.auth.models import User

logger = logging.getLogger(__name__)


# 신뢰도 점수 증가 기준 (좋아요 수)
RELIABILITY_MILESTONES = [5, 10, 100, 500, 1000]


async def update_reliability_score_for_likes(
    db: AsyncSession,
    author_id: int,
    previous_likes_count: int,
    current_likes_count: int
) -> None:
    """
    좋아요 수에 따라 작성자의 신뢰도 점수를 업데이트합니다.
    
    좋아요 수가 10, 50, 100, 500, 1000에 도달했을 때 각각 1점씩 추가됩니다.
    중복 점수 증가를 방지하기 위해 이전 좋아요 수가 마일스톤보다 작고,
    현재 좋아요 수가 마일스톤과 같거나 클 때만 점수를 증가시킵니다.
    
    Args:
        db: 데이터베이스 세션
        author_id: 게시글/댓글 작성자 ID
        previous_likes_count: 이전 좋아요 수 (증가 전)
        current_likes_count: 현재 좋아요 수 (증가 후)
    """
    # 마일스톤에 도달했는지 확인
    # 이전 수가 마일스톤보다 작고, 현재 수가 마일스톤 이상일 때만 점수 증가
    for milestone in RELIABILITY_MILESTONES:
        if previous_likes_count < milestone <= current_likes_count:
            # 작성자 조회
            user_query = select(User).where(User.id == author_id)
            user_result = await db.execute(user_query)
            user = user_result.scalar_one_or_none()
            
            if user:
                # 신뢰도 점수 1점 증가 (최대 100으로 제한)
                await db.execute(
                    update(User)
                    .where(User.id == author_id)
                    .values(reliability_score=func.least(User.reliability_score + 1, 100))
                )
                await db.commit()
                
                # 업데이트된 점수 조회
                await db.refresh(user)
                
                logger.info(
                    f"신뢰도 점수 증가: user_id={author_id}, "
                    f"milestone={milestone}, "
                    f"previous={previous_likes_count}, "
                    f"current={current_likes_count}, "
                    f"new_score={user.reliability_score}"
                )
                # 한 번에 하나의 마일스톤만 처리 (현실적으로는 한 번의 좋아요로 여러 마일스톤을 넘을 수 없음)
                break

