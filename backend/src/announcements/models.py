from __future__ import annotations
from datetime import datetime
from sqlalchemy import BigInteger, Text, String, DateTime, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

# 프로젝트 공용 Base 재사용
from src.auth.models import Base

class SourceSite(Base):
    __tablename__ = "source_sites"

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String(255), nullable=False)

    # 역참조
    announcements: Mapped[list["Announcement"]] = relationship(
        back_populates="site", cascade="save-update, merge", lazy="selectin"
    )

class Announcement(Base):
    __tablename__ = "announcements"

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True, autoincrement=True)
    site_id: Mapped[int | None] = mapped_column(
        BigInteger, ForeignKey("source_sites.id", ondelete="SET NULL"), nullable=True
    )
    title: Mapped[str | None] = mapped_column(Text, nullable=True)
    content_text: Mapped[str | None] = mapped_column(Text, nullable=True)
    posted_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)

    # 관계
    site: Mapped[SourceSite | None] = relationship(back_populates="announcements", lazy="joined")
