"""
키워드 관련 서비스 로직
"""
from __future__ import annotations

import logging
from typing import List

from sqlalchemy import select
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.ext.asyncio import AsyncSession

from .models import Keyword, Subscription
from .schemas import (
    KeywordItem,
    KeywordListResponse,
    KeywordSubscriptionSyncRequest,
    KeywordSubscriptionSyncResult,
)
from .exceptions import (
    KeywordNotFoundException,
    KeywordSubscriptionSaveException,
)

logger = logging.getLogger(__name__)


async def _fetch_all_keywords(db: AsyncSession) -> list[Keyword]:
    stmt = select(Keyword).order_by(Keyword.keyword.asc())
    result = await db.execute(stmt)
    return result.scalars().all()


def _build_keyword_list_response(
    keywords: list[Keyword], subscribed_keyword_ids: set[int]
) -> KeywordListResponse:
    return KeywordListResponse(
        keywords=[
            KeywordItem(
                id=keyword.id,
                keyword=keyword.keyword,
                is_active=keyword.id in subscribed_keyword_ids,
            )
            for keyword in keywords
        ]
    )


async def get_keyword_list_response(db: AsyncSession) -> KeywordListResponse:
    """
    등록 가능한 전체 키워드 목록을 조회하여 응답 스키마 형태로 반환한다.
    """
    keywords = await _fetch_all_keywords(db)
    logger.info("키워드 목록 조회: count=%d", len(keywords))
    return _build_keyword_list_response(keywords, set())


async def get_user_keyword_subscriptions(
    db: AsyncSession, user_id: int
) -> KeywordListResponse:
    """
    사용자가 구독 중인 키워드 목록을 조회하여 응답 스키마 형태로 반환한다.
    """
    logger.info("사용자 키워드 구독 목록 조회: user_id=%d", user_id)

    keywords = await _fetch_all_keywords(db)

    # 사용자가 구독 중인 키워드 ID 조회
    subscribed_stmt = select(Subscription.keyword_id).where(
        Subscription.user_id == user_id, Subscription.is_active.is_(True)
    )
    subscribed_result = await db.execute(subscribed_stmt)
    subscribed_keyword_ids = set(subscribed_result.scalars().all())

    logger.info(
        "사용자 키워드 구독 목록 조회 완료: user_id=%d, total=%d, subscribed=%d",
        user_id,
        len(keywords),
        len(subscribed_keyword_ids),
    )

    return _build_keyword_list_response(keywords, subscribed_keyword_ids)


async def update_keyword_subscriptions(
    db: AsyncSession, user_id: int, payload: KeywordSubscriptionSyncRequest
) -> KeywordSubscriptionSyncResult:
    """
    요청으로 전달된 키워드 ID 목록만 활성 상태로 유지하고, 나머지는 비활성화한다.
    """
    keyword_ids_in_request = list(dict.fromkeys(payload.keyword_ids))
    new_active_keyword_ids = set(keyword_ids_in_request)

    logger.info(
        "키워드 구독 상태 동기화 시작: user_id=%d, new_active_ids=%s",
        user_id,
        keyword_ids_in_request,
    )

    if new_active_keyword_ids:
        existing_keywords_stmt = select(Keyword.id).where(
            Keyword.id.in_(new_active_keyword_ids)
        )
        existing_keywords_result = await db.execute(existing_keywords_stmt)
        existing_keyword_ids = set(existing_keywords_result.scalars().all())

        missing_keyword_ids = list(new_active_keyword_ids - existing_keyword_ids)
        if missing_keyword_ids:
            raise KeywordNotFoundException(missing_keyword_ids)

    subscriptions_stmt = select(Subscription).where(Subscription.user_id == user_id)
    subscriptions_result = await db.execute(subscriptions_stmt)
    existing_subscriptions = {
        subscription.keyword_id: subscription
        for subscription in subscriptions_result.scalars().all()
    }

    existing_keyword_ids = set(existing_subscriptions.keys())
    existing_active_keyword_ids = {
        keyword_id
        for keyword_id, subscription in existing_subscriptions.items()
        if subscription.is_active
    }
    existing_inactive_keyword_ids = existing_keyword_ids - existing_active_keyword_ids

    keyword_ids_to_create = new_active_keyword_ids - existing_keyword_ids
    keyword_ids_to_activate = new_active_keyword_ids & existing_inactive_keyword_ids
    keyword_ids_to_deactivate = existing_active_keyword_ids - new_active_keyword_ids

    unchanged_active_keyword_ids = new_active_keyword_ids & existing_active_keyword_ids
    unchanged_inactive_keyword_ids = (
        existing_inactive_keyword_ids - new_active_keyword_ids
    )

    for keyword_id in keyword_ids_to_activate:
        existing_subscriptions[keyword_id].is_active = True

    for keyword_id in keyword_ids_to_deactivate:
        existing_subscriptions[keyword_id].is_active = False

    for keyword_id in keyword_ids_to_create:
        db.add(
            Subscription(
                user_id=user_id,
                keyword_id=keyword_id,
                is_active=True,
            )
        )

    activated_keyword_ids = [
        keyword_id
        for keyword_id in keyword_ids_in_request
        if keyword_id in keyword_ids_to_activate or keyword_id in keyword_ids_to_create
    ]
    deactivated_keyword_ids = sorted(keyword_ids_to_deactivate)
    unchanged_keyword_ids = sorted(
        unchanged_active_keyword_ids | unchanged_inactive_keyword_ids
    )

    try:
        await db.commit()
    except SQLAlchemyError as exc:
        await db.rollback()
        logger.exception(
            "키워드 구독 상태 동기화 중 오류 발생: user_id=%d, new_active_ids=%s",
            user_id,
            keyword_ids_in_request,
        )
        raise KeywordSubscriptionSaveException() from exc

    logger.info(
        "키워드 구독 상태 동기화 완료: user_id=%d, activated=%s, deactivated=%s, unchanged=%s",
        user_id,
        activated_keyword_ids,
        deactivated_keyword_ids,
        unchanged_keyword_ids,
    )

    return KeywordSubscriptionSyncResult(
        user_id=user_id,
        activated_keyword_ids=activated_keyword_ids,
        deactivated_keyword_ids=deactivated_keyword_ids,
        unchanged_keyword_ids=unchanged_keyword_ids,
        current_active_keyword_ids=keyword_ids_in_request,
    )

