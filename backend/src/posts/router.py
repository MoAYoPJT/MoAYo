# src/posts/router.py
from __future__ import annotations
from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from src.database import get_db
from .schemas import PostOut
from .service import list_posts

router = APIRouter()

@router.get("/", response_model=list[PostOut])
async def get_posts(db: AsyncSession = Depends(get_db)) -> list[PostOut]:
    """
    전체 공지 조회(임시: posts 더미 데이터 반환).
    - 공개 엔드포인트
    - TDD 기준 스키마에 맞춰 최소 필드만 리턴
    """
    return await list_posts(db)
