"""
커뮤니티 서비스 로직 - 주제 관련
"""
from typing import List

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func, delete, insert, update, or_, and_, case

from ..models import Topic, TopicInterest
from ..schemas import TopicResponse, TopicInterestSyncRequest, TopicInterestSyncResponse, TopicSimpleResponse
from ..exceptions import TopicNotFoundException


# Topic Operations

async def get_topics(db: AsyncSession) -> List[TopicSimpleResponse]:
    """모든 주제 조회"""
    query = select(Topic).order_by(Topic.name)
    result = await db.execute(query)
    topics = result.scalars().all()

    return [TopicSimpleResponse(id=topic.id, name=topic.name) for topic in topics]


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
        .outerjoin(TopicInterest, and_(Topic.id == TopicInterest.topic_id, TopicInterest.is_active == True))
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

    # 2. 기존 관심 주제 상태 조회
    existing_interests_query = select(TopicInterest).where(TopicInterest.user_id == user_id)
    existing_interests_result = await db.execute(existing_interests_query)
    existing_interests = existing_interests_result.scalars().all()
    
    existing_topic_ids_map = {interest.topic_id: interest for interest in existing_interests}
    
    topics_to_deactivate = []
    topics_to_activate = []
    topics_to_insert = []

    # 3. 상태 변경 및 신규 추가 목록 분류
    for topic_id in topic_ids:
        if topic_id in existing_topic_ids_map:
            interest = existing_topic_ids_map[topic_id]
            if not interest.is_active:
                topics_to_activate.append(topic_id)
        else:
            topics_to_insert.append(topic_id)

    for topic_id, interest in existing_topic_ids_map.items():
        if topic_id not in topic_ids and interest.is_active:
            topics_to_deactivate.append(topic_id)

    # 4. 상태 변경 및 신규 추가 실행
    if topics_to_deactivate:
        deactivate_stmt = (
            update(TopicInterest)
            .where(TopicInterest.user_id == user_id, TopicInterest.topic_id.in_(topics_to_deactivate))
            .values(is_active=False)
        )
        await db.execute(deactivate_stmt)

    if topics_to_activate:
        activate_stmt = (
            update(TopicInterest)
            .where(TopicInterest.user_id == user_id, TopicInterest.topic_id.in_(topics_to_activate))
            .values(is_active=True)
        )
        await db.execute(activate_stmt)

    if topics_to_insert:
        insert_data = [
            {"topic_id": topic_id, "user_id": user_id, "is_active": True} for topic_id in topics_to_insert
        ]
        insert_stmt = insert(TopicInterest).values(insert_data)
        await db.execute(insert_stmt)

    await db.commit()

    # 5. 최종 활성 목록 반환
    final_active_ids = list(set(topic_ids))

    return TopicInterestSyncResponse(
        user_id=user_id,
        synced_topic_ids=final_active_ids,
    )


async def get_user_topic_interests(db: AsyncSession, user_id: int) -> List[TopicResponse]:
    """사용자가 관심있는 주제 목록을 조회 (관심 사용자 수 포함)"""
    
    # 1. 모든 주제의 활성 관심 사용자 수를 계산하는 서브쿼리
    total_interest_count_subquery = (
        select(
            TopicInterest.topic_id,
            func.count(TopicInterest.user_id).label("total_count")
        )
        .where(TopicInterest.is_active == True)
        .group_by(TopicInterest.topic_id)
        .subquery()
    )

    # 2. 현재 사용자가 관심있는 주제 목록을 조회하고, 서브쿼리를 조인하여 총 관심 사용자 수를 가져옴
    # SELECT t.id, t.name, COALESCE(sub.total_count, 0) as interest_count
    # FROM topics t
    # JOIN topic_interests ti ON t.id = ti.topic_id AND ti.user_id = :user_id AND ti.is_active = TRUE
    # LEFT JOIN total_interest_count_subquery sub ON t.id = sub.topic_id
    # ORDER BY t.name
    query = (
        select(
            Topic.id,
            Topic.name,
            func.coalesce(total_interest_count_subquery.c.total_count, 0).label("interest_count")
        )
        .join(TopicInterest, and_(Topic.id == TopicInterest.topic_id, TopicInterest.user_id == user_id, TopicInterest.is_active == True))
        .outerjoin(total_interest_count_subquery, Topic.id == total_interest_count_subquery.c.topic_id)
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