"""
키워드 관련 서비스 로직
"""
from __future__ import annotations

import logging
from typing import Iterable, List

from sqlalchemy import select
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.ext.asyncio import AsyncSession

from .models import Keyword, Subscription
from .schemas import (
    KeywordItem,
    KeywordListResponse,
    KeywordSubscribeRequest,
    KeywordSubscribeResult,
)
from .exceptions import (
    KeywordIdsRequiredException,
    KeywordNotFoundException,
    KeywordSubscriptionSaveException,
)

logger = logging.getLogger(__name__)


async def get_keyword_list_response(db: AsyncSession) -> KeywordListResponse:
    """
    등록 가능한 전체 키워드 목록을 조회하여 응답 스키마 형태로 반환한다.
    """
    stmt = select(Keyword).order_by(Keyword.keyword.asc())
    result = await db.execute(stmt)
    keywords = result.scalars().all()

    logger.info("키워드 목록 조회: count=%d", len(keywords))
    return KeywordListResponse(
        keywords=[
            KeywordItem(id=keyword.id, keyword=keyword.keyword, is_subscribed=False)
            for keyword in keywords
        ]
    )


async def get_user_keyword_subscriptions(
    db: AsyncSession, user_id: int
) -> KeywordListResponse:
    """
    사용자가 구독 중인 키워드 목록을 조회하여 응답 스키마 형태로 반환한다.
    """
    logger.info("사용자 키워드 구독 목록 조회: user_id=%d", user_id)

    # 전체 키워드 조회
    all_keywords_stmt = select(Keyword).order_by(Keyword.keyword.asc())
    all_keywords_result = await db.execute(all_keywords_stmt)
    all_keywords = all_keywords_result.scalars().all()

    # 사용자가 구독 중인 키워드 ID 조회
    subscribed_stmt = select(Subscription.keyword_id).where(
        Subscription.user_id == user_id
    )
    subscribed_result = await db.execute(subscribed_stmt)
    subscribed_keyword_ids = set(subscribed_result.scalars().all())

    logger.info(
        "사용자 키워드 구독 목록 조회 완료: user_id=%d, total=%d, subscribed=%d",
        user_id,
        len(all_keywords),
        len(subscribed_keyword_ids),
    )

    return KeywordListResponse(
        keywords=[
            KeywordItem(
                id=keyword.id,
                keyword=keyword.keyword,
                is_subscribed=keyword.id in subscribed_keyword_ids,
            )
            for keyword in all_keywords
        ]
    )


async def subscribe_keywords(
    db: AsyncSession, user_id: int, payload: KeywordSubscribeRequest
) -> KeywordSubscribeResult:
    """
    사용자가 선택한 키워드를 구독 목록에 추가한다.
    """
    keyword_ids = list(dict.fromkeys(payload.keyword_ids))  # 중복 제거 + 순서 보존
    if not keyword_ids:
        raise KeywordIdsRequiredException()

    logger.info("키워드 구독 등록 시작: user_id=%d, keyword_ids=%s", user_id, keyword_ids)

    # 키워드 존재 여부 검증
    existing_keywords_stmt = select(Keyword.id).where(Keyword.id.in_(keyword_ids))
    existing_keywords_result = await db.execute(existing_keywords_stmt)
    existing_keyword_ids = set(existing_keywords_result.scalars().all())

    missing_keyword_ids = [kid for kid in keyword_ids if kid not in existing_keyword_ids]
    if missing_keyword_ids:
        raise KeywordNotFoundException(missing_keyword_ids)

    # 이미 구독 중인 키워드 확인
    existing_subscriptions_stmt = select(Subscription.keyword_id).where(
        Subscription.user_id == user_id, Subscription.keyword_id.in_(keyword_ids)
    )
    existing_subscriptions_result = await db.execute(existing_subscriptions_stmt)
    already_subscribed_ids = set(existing_subscriptions_result.scalars().all())

    new_keyword_ids: List[int] = [
        kid for kid in keyword_ids if kid not in already_subscribed_ids
    ]

    # 새 구독 저장
    for keyword_id in new_keyword_ids:
        db.add(Subscription(user_id=user_id, keyword_id=keyword_id))

    try:
        await db.commit()
    except SQLAlchemyError as exc:
        await db.rollback()
        logger.exception(
            "키워드 구독 저장 중 오류 발생: user_id=%d, keyword_ids=%s",
            user_id,
            keyword_ids,
        )
        raise KeywordSubscriptionSaveException() from exc

    logger.info(
        "키워드 구독 등록 완료: user_id=%d, created=%s, already=%s",
        user_id,
        new_keyword_ids,
        list(already_subscribed_ids),
    )

    return KeywordSubscribeResult(
        user_id=user_id,
        subscribed_keyword_ids=new_keyword_ids,
        already_subscribed_keyword_ids=list(already_subscribed_ids),
    )

