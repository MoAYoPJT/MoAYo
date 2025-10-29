from sqlalchemy import Column, Integer, String, Boolean, DateTime, Text, JSON, ForeignKey
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.sql import func
from sqlalchemy.orm import Mapped, relationship
from src.auth.models import Base

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    # 타입 체크시에만 임포트(순환 참조 방지)
    from src.announcements.models import Announcement

class SourceSite(Base):
    """출처 사이트 모델 (SourceSite)"""
    __tablename__ = "source_sites"
    
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    name = Column(String(255), nullable=False, comment="사이트 표시명")
    base_url = Column(Text, nullable=False, comment="목록 기준 URL")
    region_code = Column(String(50), nullable=True, comment="지자체/동/면/읍 코드")
    crawl_rule_json = Column(JSONB, nullable=True, comment="크롤링 규칙 JSON")
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False, comment="생성 시각")
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), nullable=False, comment="수정 시각")

    # 관계
    crawling_sites: Mapped[list["CrawlingSite"]] = relationship(
        "CrawlingSite",
        back_populates="source_site",
        cascade="all, delete-orphan",
        lazy="selectin",
    )

    def __repr__(self):
        return f"<SourceSite(id={self.id}, name='{self.name}', base_url='{self.base_url}')>"


class CrawlingSite(Base):
    """크롤링 대상 사이트 모델 (CrawlingSite)"""
    __tablename__ = "crawling_sites"
    
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    crawlsite_url = Column(Text, nullable=False, comment="크롤링 대상 URL")
    crawlsite_name = Column(Text, nullable=False, comment="크롤링 대상 이름")
    is_active = Column(Boolean, default=True, nullable=False, comment="수집 활성 여부")
    site_id = Column(Integer, ForeignKey("source_sites.id", ondelete="CASCADE"), nullable=False, comment="출처 사이트 ID")
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False, comment="생성 시각")
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), nullable=False, comment="수정 시각")
    
    # 관계
    source_site: Mapped["SourceSite"] = relationship(
        "SourceSite",
        back_populates="crawling_sites",
        lazy="selectin"
    )
    
    announcements: Mapped[list["Announcement"]] = relationship(
        "Announcement",
        back_populates="crawling_site",
        cascade="all, delete-orphan",
        lazy="selectin",
    )

    def __repr__(self):
        return f"<CrawlingSite(id={self.id}, crawlsite_name='{self.crawlsite_name}', crawlsite_url='{self.crawlsite_url}')>"
