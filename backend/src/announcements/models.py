from __future__ import annotations
from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import BigInteger, Text, String, DateTime, text, Index, Integer, ForeignKey

from src.db.base import Base

<<<<<<< HEAD
=======
if TYPE_CHECKING:
    # 타입 체크시에만 임포트(순환 참조 방지)
<<<<<<< HEAD
    from src.admin.models import SourceSite, CrawlingSite

=======
    from src.admin.models import SourceSite
    from src.bookmark.models import Bookmark
>>>>>>> develop

>>>>>>> fe4950b2fa26fe73729d8f7acd9a54776a86a4c5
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
    location: Mapped[str | None] = mapped_column(String(50))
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

<<<<<<< HEAD
    # 관계
    crawling_site: Mapped["CrawlingSite | None"] = relationship(
        "CrawlingSite",
=======
    site: Mapped["SourceSite | None"] = relationship(
        "SourceSite",
>>>>>>> develop
        back_populates="announcements",
        lazy="joined",
    )
    
    # Bookmark relationships
    bookmarks: Mapped[list["Bookmark"]] = relationship("Bookmark", back_populates="announcement", cascade="all, delete-orphan")

# 조회 최적화 인덱스
Index("ix_announcements_type_posted", Announcement.announcement_type, Announcement.posted_at.desc())
Index("ix_announcements_posted", Announcement.posted_at.desc())
Index("ix_announcements_crawlsite", Announcement.crawlsite_id)
