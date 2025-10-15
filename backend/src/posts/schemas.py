# src/posts/schemas.py
from __future__ import annotations
from datetime import datetime
from pydantic import BaseModel, ConfigDict

class PostOut(BaseModel):
    """
    게시글 응답 스키마(최소).
    - TDD 기준: id, title, content, created_at 만 필수
    """
    id: int
    title: str
    content: str
    created_at: datetime | None = None

    # ORM 객체를 그대로 넣어도 직렬화되도록 허용
    model_config = ConfigDict(from_attributes=True)
