from __future__ import annotations
from datetime import datetime
from sqlalchemy import BigInteger, Text, String, DateTime
from sqlalchemy.orm import Mapped, mapped_column

# 공용 Base를 재사용 (auth.models에 선언되어 있다고 하셨습니다)
from src.auth.models import Base

class Post(Base):
    __tablename__ = "posts"

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True, autoincrement=True)
    user_id: Mapped[int | None] = mapped_column(BigInteger, nullable=True)
    title: Mapped[str] = mapped_column(String(200), nullable=False)
    content: Mapped[str | None] = mapped_column(Text, nullable=True)
    created_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    updated_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
