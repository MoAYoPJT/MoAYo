"""
크롤링 작업 및 로그 관리 모듈
크롤링 실행 시 crawl_jobs와 crawl_logs에 기록합니다.
"""

import logging
from datetime import datetime
from typing import Optional, Dict, Any, List, Tuple
from contextlib import asynccontextmanager

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from .models import CrawlJob, CrawlLog

logger = logging.getLogger(__name__)


class CrawlJobLogger:
    """크롤링 작업 로거"""

    def __init__(self, db: AsyncSession, crawling_site_id: Optional[int] = None):
        """
        Args:
            db: 데이터베이스 세션
            crawling_site_id: 크롤링 대상 사이트 ID (None이면 전체 크롤링)
        """
        self.db = db
        self.crawling_site_id = crawling_site_id
        self.crawl_job: Optional[CrawlJob] = None
        self.log_buffer: List[Tuple[str, str]] = []  # (level, message) 튜플 리스트

    async def start_job(self) -> CrawlJob:
        """
        크롤링 작업 시작

        Returns:
            생성된 CrawlJob 객체
        """
        self.crawl_job = CrawlJob(
            crawling_site_id=self.crawling_site_id,
            started_at=datetime.now(),
            status="running",
            announcements_added=0,
            announcements_updated=0
        )
        self.db.add(self.crawl_job)
        await self.db.flush()  # ID 생성

        # 로그 버퍼 초기화
        self.log_buffer = []

        # 시작 로그를 버퍼에 추가 (즉시 DB에 저장하지 않음)
        self.log_buffer.append(("INFO", f"크롤링 작업 시작 (job_id: {self.crawl_job.id})"))
        logger.info(f"크롤링 작업 시작: job_id={self.crawl_job.id}, crawling_site_id={self.crawling_site_id}")

        return self.crawl_job

    async def log(self, level: str, message: str) -> None:
        """
        로그 기록 (메모리에만 저장, 작업 종료 시 한 번에 저장)

        Args:
            level: 로그 레벨 (INFO, WARNING, ERROR, DEBUG)
            message: 로그 메시지
        """
        if not self.crawl_job:
            # 작업이 시작되지 않았으면 일반 로거만 사용
            getattr(logger, level.lower(), logger.info)(message)
            return

        # 로그를 버퍼에 추가 (즉시 DB에 저장하지 않음)
        self.log_buffer.append((level.upper(), message))

        # 일반 로거에는 즉시 기록
        getattr(logger, level.lower(), logger.info)(message)

    async def update_stats(
        self,
        announcements_added: Optional[int] = None,
        announcements_updated: Optional[int] = None
    ) -> None:
        """
        통계 업데이트

        Args:
            announcements_added: 추가된 공지사항 수
            announcements_updated: 업데이트된 공지사항 수
        """
        if not self.crawl_job:
            return

        if announcements_added is not None:
            self.crawl_job.announcements_added = announcements_added
        if announcements_updated is not None:
            self.crawl_job.announcements_updated = announcements_updated

        await self.db.flush()

    async def finish_job(
        self,
        status: str = "success",
        error_message: Optional[str] = None,
        announcements_added: Optional[int] = None,
        announcements_updated: Optional[int] = None
    ) -> None:
        """
        크롤링 작업 종료

        Args:
            status: 작업 상태 (success, failed)
            error_message: 오류 메시지 (실패 시)
            announcements_added: 추가된 공지사항 수
            announcements_updated: 업데이트된 공지사항 수
        """
        if not self.crawl_job:
            return

        self.crawl_job.ended_at = datetime.now()
        self.crawl_job.status = status

        if error_message:
            self.crawl_job.error_message = error_message

        if announcements_added is not None:
            self.crawl_job.announcements_added = announcements_added
        if announcements_updated is not None:
            self.crawl_job.announcements_updated = announcements_updated

        # 종료 로그를 버퍼에 추가
        self.log_buffer.append(("INFO", f"크롤링 작업 종료: status={status}, added={self.crawl_job.announcements_added}, updated={self.crawl_job.announcements_updated}"))

        # 모든 로그를 하나의 메시지로 통합
        if self.log_buffer:
            # 가장 높은 레벨 결정 (ERROR > WARNING > INFO > DEBUG)
            level_priority = {"ERROR": 3, "WARNING": 2, "INFO": 1, "DEBUG": 0}
            max_level = max(self.log_buffer, key=lambda x: level_priority.get(x[0], 0))[0]

            # 모든 로그 메시지를 하나로 합치기
            combined_messages = []
            for level, message in self.log_buffer:
                combined_messages.append(f"[{level}] {message}")

            combined_message = "\n".join(combined_messages)

            # 하나의 로그로 저장
            crawl_log = CrawlLog(
                crawl_job_id=self.crawl_job.id,
                level=max_level,
                message=combined_message
            )
            self.db.add(crawl_log)

        logger.info(f"크롤링 작업 종료: job_id={self.crawl_job.id}, status={status}")

    async def fail_job(self, error_message: str) -> None:
        """
        크롤링 작업 실패 처리

        Args:
            error_message: 오류 메시지
        """
        # 실패 로그를 버퍼에 추가
        self.log_buffer.append(("ERROR", f"크롤링 작업 실패: {error_message}"))
        await self.finish_job(status="failed", error_message=error_message)


@asynccontextmanager
async def crawl_job_context(
    db: AsyncSession,
    crawling_site_id: Optional[int] = None
):
    """
    크롤링 작업 컨텍스트 매니저

    사용 예:
        async with crawl_job_context(db, crawling_site_id=1) as job_logger:
            await job_logger.log("INFO", "크롤링 시작")
            # 크롤링 작업 수행
            await job_logger.update_stats(announcements_added=10)

    Args:
        db: 데이터베이스 세션
        crawling_site_id: 크롤링 대상 사이트 ID

    Yields:
        CrawlJobLogger 인스턴스
    """
    job_logger = CrawlJobLogger(db, crawling_site_id)

    try:
        await job_logger.start_job()
        yield job_logger
        await job_logger.finish_job(status="success")
        await db.commit()
    except Exception as e:
        error_msg = str(e)
        await job_logger.fail_job(error_msg)
        await db.commit()
        raise


async def create_multi_site_job(
    db: AsyncSession,
    site_count: int
) -> CrawlJobLogger:
    """
    여러 사이트를 크롤링하는 작업 생성 (crawling_site_id=None)

    Args:
        db: 데이터베이스 세션
        site_count: 크롤링할 사이트 수

    Returns:
        CrawlJobLogger 인스턴스
    """
    job_logger = CrawlJobLogger(db, crawling_site_id=None)
    await job_logger.start_job()
    await job_logger.log("INFO", f"다중 사이트 크롤링 시작: {site_count}개 사이트")
    return job_logger

