"""
키워드 관련 라우터
"""
from __future__ import annotations

import logging
from typing import Optional

from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from src.auth.dependencies import get_current_user
from src.auth.models import User
from src.database import get_db

from . import schemas, service
from .service import get_user_notifications, mark_notifications_as_read

logger = logging.getLogger(__name__)

router = APIRouter()

@router.get(
    "/keywords/subscriptions",
    response_model=schemas.KeywordListResponse,
    status_code=status.HTTP_200_OK,
    summary="사용자 구독 키워드 목록 조회",
)
async def list_my_keywords(
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """
    현재 로그인한 사용자가 구독한 키워드 목록을 조회합니다.
    """
    return await service.get_user_keyword_subscriptions(
        db=db, user_id=current_user.id
    )


@router.patch(
    "/keywords/subscriptions",
    response_model=schemas.KeywordSubscriptionSyncResponse,
    status_code=status.HTTP_200_OK,
    summary="사용자 키워드 구독 상태 동기화",
)
async def update_keyword_subscriptions(
    request: schemas.KeywordSubscriptionSyncRequest,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """
    요청으로 전달된 키워드 ID만 활성 상태로 유지하고 나머지는 자동으로 비활성화합니다.
    존재하지 않는 키워드 ID가 포함된 경우 요청은 실패합니다.
    """
    logger.info(
        "키워드 구독 상태 동기화 시도: user_id=%d, keyword_ids=%s",
        current_user.id,
        request.keyword_ids,
    )

    return await service.update_keyword_subscriptions(
        db=db, user_id=current_user.id, payload=request
    )


@router.get(
    "/notifications",
    response_model=schemas.NotificationListResponse,
    status_code=status.HTTP_200_OK,
    summary="사용자 알림 목록 조회",
)
async def list_notifications(
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """
    현재 로그인한 사용자의 알림 목록을 조회합니다.
    """
    return await service.get_user_notifications(db=db, user_id=current_user.id)


@router.post(
    "/notifications/mark-read",
    response_model=schemas.NotificationMarkReadResult,
    status_code=status.HTTP_200_OK,
    summary="알림 읽음 처리",
)
async def mark_notifications_read(
    request: schemas.NotificationMarkReadRequest,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """
    사용자의 알림을 읽음 처리합니다.
    요청에 포함된 알림 ID는 사용자의 알림이어야 하며, 중복 ID는 무시됩니다.
    """
    logger.info(
        "알림 읽음 처리 시도: user_id=%d, notification_ids=%s",
        current_user.id,
        request.notification_ids,
    )

    return await service.mark_notifications_as_read(
        db=db, user_id=current_user.id, payload=request
    )



