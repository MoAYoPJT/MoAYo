from __future__ import annotations
from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import BigInteger, Text, String, DateTime, text, Index, Integer, ForeignKey, CHAR

from src.db.base import Base

if TYPE_CHECKING:
    from src.admin.models import CrawlingSite
    from src.bookmark.models import Bookmark
    from src.keyword.models import Notification
    from src.community.models import Post

class RegionCode(Base):
    __tablename__ = "region_codes"
    region_code: Mapped[str] = mapped_column(CHAR(10), primary_key=True)
    region_name: Mapped[str] = mapped_column(String(100), nullable=False)

class Attachment(Base):
    __tablename__ = "attachments"

    attachment_id: Mapped[int] = mapped_column("attachment_id", BigInteger, primary_key=True)
    announcement_id: Mapped[int] = mapped_column(BigInteger, ForeignKey("announcements.id", ondelete="CASCADE"), nullable=False)
    file_url: Mapped[str] = mapped_column(Text, nullable=False)
    file_type: Mapped[str | None] = mapped_column(String(30), nullable=True)
    file_name: Mapped[str | None] = mapped_column(Text, nullable=True)
    local_path: Mapped[str | None] = mapped_column(Text, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=text("CURRENT_TIMESTAMP"))

    announcement: Mapped["Announcement"] = relationship("Announcement", back_populates="attachments")


class Announcement(Base):
    __tablename__ = "announcements"

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True, autoincrement=True)
    crawlsite_id: Mapped[int | None] = mapped_column(
        Integer,
        ForeignKey("crawling_sites.id", ondelete="SET NULL"),
        name="crawling_site_id",  # 데이터베이스 컬럼명과 일치시키기
        nullable=True,
        index=True,
        comment="크롤링 대상 사이트 ID"
    )

    origin_url: Mapped[str] = mapped_column(Text, nullable=False)
    title: Mapped[str | None] = mapped_column(Text)
    content_hash: Mapped[str | None] = mapped_column(Text)
    content_text: Mapped[str | None] = mapped_column(Text)
    summary: Mapped[str | None] = mapped_column(Text)
    location: Mapped[str] = mapped_column(
        CHAR(10),
        ForeignKey("region_codes.region_code", onupdate="CASCADE", ondelete="RESTRICT"),
        index=True,
        nullable=False,
    )
    thumbnail_url: Mapped[str | None] = mapped_column(Text)
    posted_at: Mapped["datetime | None"] = mapped_column(DateTime(timezone=True))
    start_at: Mapped["datetime | None"] = mapped_column(DateTime(timezone=True))
    end_at: Mapped["datetime | None"] = mapped_column(DateTime(timezone=True))
    announcement_type: Mapped[str] = mapped_column(String(20), nullable=False)
    status: Mapped[str | None] = mapped_column(String(20))
    view_count: Mapped[int | None] = mapped_column(BigInteger)

    created_at: Mapped["datetime"] = mapped_column(
        DateTime(timezone=True), server_default=text("CURRENT_TIMESTAMP"), nullable=False
    )
    updated_at: Mapped["datetime | None"] = mapped_column(
        DateTime(timezone=True), server_default=text("CURRENT_TIMESTAMP"),
        server_onupdate=text("CURRENT_TIMESTAMP")
    )

    # 관계
    crawling_site: Mapped["CrawlingSite | None"] = relationship(
        "CrawlingSite",
        back_populates="announcements",
        lazy="joined",
    )

    # Bookmark relationships
    bookmarks: Mapped[list["Bookmark"]] = relationship("Bookmark", back_populates="announcement", cascade="all, delete-orphan")

    # Attachment relationships
    attachments: Mapped[list["Attachment"]] = relationship("Attachment", back_populates="announcement", cascade="all, delete-orphan")

    # Notification relationships
    notifications: Mapped[list["Notification"]] = relationship("Notification", back_populates="announcement", cascade="all, delete-orphan")

    # Post relationships
    posts: Mapped[list["Post"]] = relationship("Post", back_populates="announcement", cascade="all, delete-orphan")

    region = relationship("RegionCode", lazy="joined", viewonly=True)

# 조회 최적화 인덱스
Index("ix_announcements_type_posted", Announcement.announcement_type, Announcement.posted_at.desc())
Index("ix_announcements_posted", Announcement.posted_at.desc())
Index("ix_announcements_crawlsite", Announcement.crawlsite_id)
