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


