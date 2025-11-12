"""
커뮤니티 서비스 로직 - 주제 관련
"""
from typing import List

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func, delete, insert

from ..models import Topic, TopicInterest
from ..schemas import TopicResponse, TopicInterestSyncRequest, TopicInterestSyncResponse
from ..exceptions import TopicNotFoundException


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


async def update_topic_interests(
    db: AsyncSession, user_id: int, payload: TopicInterestSyncRequest
) -> TopicInterestSyncResponse:
    """
    사용자의 관심 주제 목록을 동기화합니다.
    요청으로 전달된 topic_ids만 활성 상태로 유지하고 나머지는 자동으로 비활성화합니다.
    """
    topic_ids = payload.topic_ids

    # 1. 유효한 주제 ID인지 확인
    if topic_ids:
        query = select(Topic.id).where(Topic.id.in_(topic_ids))
        result = await db.execute(query)
        existing_topic_ids = result.scalars().all()

        if len(existing_topic_ids) != len(topic_ids):
            # 존재하지 않는 주제 ID가 포함된 경우
            non_existent_ids = list(set(topic_ids) - set(existing_topic_ids))
            raise TopicNotFoundException(topic_id=non_existent_ids[0])

    # 2. 기존 관심 주제 모두 삭제
    delete_stmt = delete(TopicInterest).where(TopicInterest.user_id == user_id)
    await db.execute(delete_stmt)

    # 3. 새로운 관심 주제 추가
    if topic_ids:
        insert_data = [
            {"topic_id": topic_id, "user_id": user_id} for topic_id in topic_ids
        ]
        insert_stmt = insert(TopicInterest).values(insert_data)
        await db.execute(insert_stmt)

    await db.commit()

    return TopicInterestSyncResponse(
        user_id=user_id,
        synced_topic_ids=topic_ids,
    )