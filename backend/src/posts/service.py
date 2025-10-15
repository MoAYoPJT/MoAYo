from __future__ import annotations
from typing import Sequence
from sqlalchemy.ext.asyncio import AsyncSession

from .schemas import PostOut
from sqlalchemy import select, desc
from .models import Post

# (설명)
# - 테스트에서는 get_db가 모킹되어 db.execute(...).scalars().all() 체인이
#   MagicMock으로 대체됩니다. 인자로 무엇을 넘기든 무방합니다.
# - 실제 DB 조회로 바꿀 땐 아래 주석의 select(Post) 코드로 교체하세요.

async def list_posts(db: AsyncSession) -> list[PostOut]:
    result = await db.execute(
        select(Post).order_by(desc(Post.created_at))
    )
    rows = result.scalars().all()
    return [PostOut.model_validate(r) for r in rows]

