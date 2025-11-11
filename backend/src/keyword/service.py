"""
키워드 관련 서비스 로직
"""
from __future__ import annotations

import logging
from typing import Iterable, List

from sqlalchemy import select, update, func
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.ext.asyncio import AsyncSession

from .models import Keyword, Notification, Subscription
from .schemas import (
    KeywordItem,
    KeywordListResponse,
    KeywordSubscribeRequest,
    KeywordSubscribeResult,
    NotificationItem,
    NotificationListResponse,
    NotificationMarkReadRequest,
    NotificationMarkReadResult,
)
from .exceptions import (
    KeywordIdsRequiredException,
    KeywordNotFoundException,
    KeywordSubscriptionSaveException,
    NotificationAccessDeniedException,
    NotificationIdsRequiredException,
    NotificationMarkReadException,
    NotificationNotFoundException,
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


async def get_user_notifications(
    db: AsyncSession, user_id: int
) -> NotificationListResponse:
    """
    사용자의 알림 목록을 조회하여 응답 스키마 형태로 반환한다.
    """
    from sqlalchemy import select
    from sqlalchemy.orm import joinedload

    logger.info("사용자 알림 목록 조회: user_id=%d", user_id)

    try:
        stmt = (
            select(Notification)
            .options(
                joinedload(Notification.announcement),
                joinedload(Notification.keyword),
            )
            .where(Notification.user_id == user_id)
            .order_by(Notification.created_at.desc())
        )

        result = await db.execute(stmt)
        notifications = result.unique().scalars().all()

        logger.info(
            "사용자 알림 목록 조회 완료: user_id=%d, count=%d",
            user_id,
            len(notifications),
        )

        return NotificationListResponse(
            notifications=[
                NotificationItem(
                    id=notification.id,
                    announcement_id=notification.announcement_id,
                    keyword_id=notification.keyword_id,
                    status=notification.status,
                    created_at=notification.created_at,
                    sent_at=notification.sent_at,
                    announcement_title=notification.announcement.title if notification.announcement else None,
                    keyword_name=notification.keyword.keyword if notification.keyword else None,
                )
                for notification in notifications
            ]
        )
    except SQLAlchemyError as exc:
        logger.exception("사용자 알림 목록 조회 중 오류 발생: user_id=%d", user_id)
        # For read operations, we can return empty list instead of raising exception
        return NotificationListResponse(notifications=[])


async def mark_notifications_as_read(
    db: AsyncSession, user_id: int, payload: NotificationMarkReadRequest
) -> NotificationMarkReadResult:
    """
    사용자의 알림을 읽음 처리한다.
    """
    notification_ids = list(dict.fromkeys(payload.notification_ids))  # 중복 제거 + 순서 보존
    if not notification_ids:
        raise NotificationIdsRequiredException()

    logger.info("알림 읽음 처리 시작: user_id=%d, notification_ids=%s", user_id, notification_ids)

    # 요청된 알림 ID가 존재하는지 확인
    existing_stmt = select(Notification.id).where(Notification.id.in_(notification_ids))
    existing_result = await db.execute(existing_stmt)
    existing_ids = set(existing_result.scalars().all())

    missing_ids = [nid for nid in notification_ids if nid not in existing_ids]
    if missing_ids:
        raise NotificationNotFoundException(missing_ids)

    # 사용자가 접근할 수 있는 알림인지 확인
    user_accessible_stmt = select(Notification.id).where(
        Notification.id.in_(notification_ids), Notification.user_id == user_id
    )
    user_accessible_result = await db.execute(user_accessible_stmt)
    accessible_ids = set(user_accessible_result.scalars().all())

    inaccessible_ids = [nid for nid in notification_ids if nid not in accessible_ids]
    if inaccessible_ids:
        raise NotificationAccessDeniedException(inaccessible_ids)

    # 읽음 처리 (pending 상태인 것만)
    update_stmt = (
        update(Notification)
        .where(
            Notification.id.in_(notification_ids),
            Notification.user_id == user_id,
            Notification.status == "pending",
        )
        .values(status="read", sent_at=func.now())
    )

    try:
        await db.execute(update_stmt)
        await db.commit()
    except SQLAlchemyError as exc:
        await db.rollback()
        logger.exception(
            "알림 읽음 처리 중 오류 발생: user_id=%d, notification_ids=%s",
            user_id,
            notification_ids,
        )
        raise NotificationMarkReadException() from exc

    # 실제로 업데이트된 알림 ID 확인 (읽음 처리된 것들)
    select_stmt = select(Notification.id).where(
        Notification.id.in_(notification_ids),
        Notification.user_id == user_id,
        Notification.status == "read",
    )
    result = await db.execute(select_stmt)
    marked_ids = result.scalars().all()

    logger.info(
        "알림 읽음 처리 완료: user_id=%d, requested=%d, marked=%d",
        user_id,
        len(notification_ids),
        len(marked_ids),
    )

    return NotificationMarkReadResult(marked_notification_ids=list(marked_ids))


