from sqlalchemy import Column, Integer, String, Boolean, DateTime, Text, JSON
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.sql import func
from sqlalchemy.orm import Mapped, relationship
from src.auth.models import Base

class SourceSite(Base):
    """크롤링 사이트 모델"""
    __tablename__ = "source_sites"
    
    site_id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    name = Column(String(200), nullable=False, comment="사이트 표시명")
    base_url = Column(Text, nullable=False, comment="목록 기준 URL")
    description = Column(Text, nullable=True, comment="사이트 설명")
    region_code = Column(String(50), nullable=True, comment="지자체/동/면/읍 코드")
    is_active = Column(Boolean, default=True, nullable=False, comment="수집 활성 여부")
    url_tags = Column(JSONB, nullable=True, comment="URL 태그 목록")
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False, comment="생성 시각")
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), nullable=False, comment="수정 시각")
    
    announcements: Mapped[list["Announcement"]] = relationship(back_populates="site")

    def __repr__(self):
        return f"<SourceSite(site_id={self.site_id}, name='{self.name}', base_url='{self.base_url}')>"
