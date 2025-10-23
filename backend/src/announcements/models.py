from __future__ import annotations
from datetime import datetime
from sqlalchemy import BigInteger, Text, String, DateTime, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.auth.models import Base
from src.admin.models import SourceSite # Import SourceSite from admin models

class Announcement(Base):
    __tablename__ = "announcements"

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True, autoincrement=True)
    site_id: Mapped[int | None] = mapped_column(
        # BigInteger, ForeignKey("source_sites.site_id", ondelete="SET NULL"), nullable=True
        BigInteger, ForeignKey("source_sites.id", ondelete="SET NULL"), nullable=True
    )
    title: Mapped[str | None] = mapped_column(Text, nullable=True)
    content_text: Mapped[str | None] = mapped_column(Text, nullable=True)
    posted_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)

    # 관계
    site: Mapped[SourceSite | None] = relationship(back_populates="announcements", lazy="joined")
