"""
커뮤니티 서비스 로직 - 주제 관련
"""
from typing import List

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func

from ..models import Topic
from ..schemas import TopicResponse


# Topic Operations

async def get_topics(db: AsyncSession) -> List[TopicResponse]:
    """모든 주제 조회"""
    query = select(Topic).order_by(Topic.name)
    result = await db.execute(query)
    topics = result.scalars().all()

    return [TopicResponse(id=topic.id, name=topic.name, interest_count=0) for topic in topics]


async def get_topics_with_interest_count(db: AsyncSession) -> List[TopicResponse]:
    """모든 주제와 각 주제에 관심있는 사용자 수를 조회"""
    from ..models import TopicInterest

    # SELECT t.id, t.name, count(ti.user_id) as interest_count
    # FROM topics t
    # LEFT JOIN topic_interests ti ON t.id = ti.topic_id
    # GROUP BY t.id, t.name
    # ORDER BY t.name
    query = (
        select(
            Topic.id,
            Topic.name,
            func.count(TopicInterest.user_id).label("interest_count")
        )
        .outerjoin(TopicInterest, Topic.id == TopicInterest.topic_id)
        .group_by(Topic.id, Topic.name)
        .order_by(Topic.name)
    )
    
    result = await db.execute(query)
    topics_data = result.all()

    return [
        TopicResponse(
            id=data.id,
            name=data.name,
            interest_count=data.interest_count
        )
        for data in topics_data
    ]