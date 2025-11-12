"""
커뮤니티 서비스 로직 - 주제 관련
"""
from typing import List

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from ..models import Topic
from ..schemas import TopicResponse


# Topic Operations

async def get_topics(db: AsyncSession) -> List[TopicResponse]:
    """모든 주제 조회"""
    query = select(Topic).order_by(Topic.name)
    result = await db.execute(query)
    topics = result.scalars().all()

    return [TopicResponse(id=topic.id, name=topic.name) for topic in topics]