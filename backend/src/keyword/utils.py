"""
키워드 서비스에서 공용으로 사용하는 유틸리티 함수 모음.
"""
from __future__ import annotations

from typing import Iterable, Set

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from .models import Keyword
from .schemas import KeywordItem, KeywordListResponse


async def fetch_all_keywords(db: AsyncSession) -> list[Keyword]:
    """
    키워드 테이블에서 모든 키워드를 이름순으로 조회한다.
    """
    stmt = select(Keyword).order_by(Keyword.keyword.asc())
    result = await db.execute(stmt)
    return result.scalars().all()


def build_keyword_list_response(
    keywords: Iterable[Keyword], subscribed_keyword_ids: Set[int]
) -> KeywordListResponse:
    """
    키워드 목록과 사용자가 구독 중인 키워드 ID 집합을 받아
    KeywordListResponse 스키마로 변환한다.
    """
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

