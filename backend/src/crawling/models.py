"""
크롤링 작업 및 로그 모델
"""

from sqlalchemy import Column, Integer, BigInteger, String, Text, DateTime, ForeignKey, func
from sqlalchemy.orm import Mapped, mapped_column, relationship
from datetime import datetime

from src.db.base import Base


class CrawlJob(Base):
    """크롤링 작업 모델"""
    __tablename__ = "crawl_jobs"
    
    id: Mapped[int] = mapped_column(BigInteger, primary_key=True, autoincrement=True)
    crawling_site_id: Mapped[int | None] = mapped_column(
        Integer,
        ForeignKey("crawling_sites.id", ondelete="SET NULL"),
        nullable=True,
        index=True,
        comment="크롤링 대상 사이트 ID"
    )
    started_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        comment="크롤링 시작 시각"
    )
    ended_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True,
        comment="크롤링 종료 시각"
    )
    announcements_added: Mapped[int] = mapped_column(
        Integer,
        default=0,
        nullable=False,
        comment="추가된 공지사항 수"
    )
    announcements_updated: Mapped[int] = mapped_column(
        Integer,
        default=0,
        nullable=False,
        comment="업데이트된 공지사항 수"
    )
    status: Mapped[str] = mapped_column(
        String(20),
        default="running",
        nullable=False,
        index=True,
        comment="작업 상태 (running, success, failed)"
    )
    error_message: Mapped[str | None] = mapped_column(
        Text,
        nullable=True,
        comment="오류 메시지"
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
        comment="생성 시각"
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False,
        comment="수정 시각"
    )
    
    # 관계
    logs: Mapped[list["CrawlLog"]] = relationship(
        "CrawlLog",
        back_populates="crawl_job",
        cascade="all, delete-orphan",
        lazy="selectin"
    )
    
    def __repr__(self):
        return f"<CrawlJob(id={self.id}, status='{self.status}', started_at={self.started_at})>"


class CrawlLog(Base):
    """크롤링 로그 모델"""
    __tablename__ = "crawl_logs"
    
    id: Mapped[int] = mapped_column(BigInteger, primary_key=True, autoincrement=True)
    crawl_job_id: Mapped[int | None] = mapped_column(
        BigInteger,
        ForeignKey("crawl_jobs.id", ondelete="CASCADE"),
        nullable=True,
        index=True,
        comment="크롤링 작업 ID"
    )
    level: Mapped[str | None] = mapped_column(
        String(10),
        nullable=True,
        index=True,
        comment="로그 레벨 (INFO, WARNING, ERROR, DEBUG)"
    )
    message: Mapped[str] = mapped_column(
        Text,
        nullable=False,
        comment="로그 메시지"
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
        index=True,
        comment="생성 시각"
    )
    
    # 관계
    crawl_job: Mapped["CrawlJob | None"] = relationship(
        "CrawlJob",
        back_populates="logs",
        lazy="joined"
    )
    
    def __repr__(self):
        return f"<CrawlLog(id={self.id}, level='{self.level}', message='{self.message[:50]}...')>"

