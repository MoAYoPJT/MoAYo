"""
북마크 모델
"""
from __future__ import annotations
from datetime import datetime
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import BigInteger, DateTime, ForeignKey, func
from typing import TYPE_CHECKING

from src.auth.models import Base

if TYPE_CHECKING:
    # 타입 체크시에만 임포트(순환 참조 방지)
    from src.auth.models import User
    from src.announcements.models import Announcement


class Bookmark(Base):
    """
    북마크 모델
    사용자와 공지사항의 N:M 관계를 나타내는 교차 엔터티
    """
    __tablename__ = "bookmarks"
    
    # Composite Primary Key
    user_id: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey("users.id", ondelete="CASCADE"),
        primary_key=True,
        nullable=False,
        comment="사용자 ID"
    )
    
    announcement_id: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey("announcements.id", ondelete="CASCADE"),
        primary_key=True,
        nullable=False,
        comment="공지사항 ID"
    )
    
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
        comment="북마크 생성 시각"
    )
    
    # Relationships
    user: Mapped["User"] = relationship(
        "User",
        back_populates="bookmarks"
    )
    
    announcement: Mapped["Announcement"] = relationship(
        "Announcement",
        back_populates="bookmarks"
    )
    
    def __repr__(self):
        return f"<Bookmark(user_id={self.user_id}, announcement_id={self.announcement_id})>"

