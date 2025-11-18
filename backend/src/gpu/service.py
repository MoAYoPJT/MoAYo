"""
GPU 서버용 키워드 분류 서비스
크롤링된 공지사항을 GPU 서버에서 키워드 분류하는 기능을 제공합니다.
"""

import logging
from datetime import datetime
from typing import Optional
from sqlalchemy import select, update, MetaData, Table, Column, BigInteger
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.exc import SQLAlchemyError

from ..announcements.models import Announcement
from ..announcements.constants import AnnouncementStatus
from ..keyword.models import Keyword
from ..keyword.service import (
    create_notifications_for_keyword,
    send_pending_keyword_notifications,
)
from .config import (
    API_KEY,
    ANNOUNCEMENT_BASE_URL,
    NOTIFICATION_PAGE_URL,
    KEYWORD_SETTINGS_URL,
    KEYWORD_EMAIL_LOOKBACK_MINUTES,
)
from ..crawling.models import CrawlJob, CrawlLog
from .schemas import BatchClassifyItemResponse
from ..announcements.exceptions import db_query_failed

logger = logging.getLogger(__name__)

_metadata = MetaData()
announcement_keywords_table = Table(
    "announcement_keywords",
    _metadata,
    Column("announcement_id", BigInteger),
    Column("keyword_id", BigInteger),
)


# ---- PENDING 공지사항 조회 (GPU 서버용) ----
async def get_pending_announcements(
    db: AsyncSession, limit: int = 100
) -> list[dict]:
    """
    PENDING 상태인 공지사항을 조회합니다. (GPU 서버에서 키워드 분류용)

    Args:
        db: 데이터베이스 세션
        limit: 조회할 최대 개수

    Returns:
        list[dict]: PENDING 상태인 공지사항 목록 (id, title, content_text 포함)
    """
    logger.info("PENDING 공지사항 조회 요청: limit=%d", limit)

    try:
        stmt = (
            select(
                Announcement.id,
                Announcement.title,
                Announcement.content_text,
                Announcement.summary,
            )
            .where(Announcement.status == AnnouncementStatus.PENDING.value)
            .order_by(Announcement.created_at.asc())  # 오래된 것부터 처리
            .limit(limit)
        )

        rows = (await db.execute(stmt)).mappings().all()

        result = [
            {
                "id": row.get("id"),
                "title": row.get("title") or "",
                "content_text": row.get("content_text") or "",
                "summary": row.get("summary") or "",
            }
            for row in rows
        ]

        logger.info("PENDING 공지사항 조회 완료: %d건", len(result))
        return result

    except SQLAlchemyError as exc:
        logger.exception("PENDING 공지사항 조회 중 DB 오류 발생")
        raise db_query_failed("PENDING 공지사항 조회 중 데이터베이스 오류가 발생했습니다.") from exc


# ---- 키워드 분류 및 상태 업데이트 (GPU 서버용) ----
async def classify_and_update_announcement(
    db: AsyncSession,
    announcement_id: int,
    keyword_name: str,
    auto_commit: bool = True
) -> bool:
    """
    공지사항에 키워드를 연결하고 상태를 PUBLISHED로 업데이트합니다.

    Args:
        db: 데이터베이스 세션
        announcement_id: 공지사항 ID
        keyword_name: 키워드 이름 (카테고리, keywords 테이블에 이미 존재해야 함)
        auto_commit: 자동 커밋 여부 (기본값: True)

    Returns:
        bool: 성공 여부
    """
    logger.info("키워드 분류 및 상태 업데이트: announcement_id=%d, keyword=%s", announcement_id, keyword_name)

    try:
        # 1. 키워드 ID 조회 (키워드는 이미 DB에 존재해야 함)
        keyword_stmt = select(Keyword).where(Keyword.keyword == keyword_name)
        keyword_result = await db.execute(keyword_stmt)
        keyword = keyword_result.scalar_one_or_none()

        if not keyword:
            logger.error("키워드를 찾을 수 없음: %s (keywords 테이블에 존재하지 않음)", keyword_name)
            return False

        logger.info("키워드 조회 성공: %s (ID: %d)", keyword_name, keyword.id)

        # 2. 공지사항-키워드 연결 확인 (중계 테이블)
        existing_link = await db.execute(
            select(announcement_keywords_table)
            .where(announcement_keywords_table.c.announcement_id == announcement_id)
            .where(announcement_keywords_table.c.keyword_id == keyword.id)
        )

        keyword_inserted = False
        if not existing_link.first():
            # 연결이 없으면 중계 테이블에 삽입
            await db.execute(
                announcement_keywords_table.insert().values(
                    announcement_id=announcement_id,
                    keyword_id=keyword.id
                )
            )
            keyword_inserted = True
            logger.info("중계 테이블에 키워드 연결 삽입: announcement_id=%d, keyword_id=%d", announcement_id, keyword.id)
        else:
            logger.info("이미 키워드가 연결되어 있음: announcement_id=%d, keyword_id=%d", announcement_id, keyword.id)

        # 3. 키워드 삽입 후 상태 업데이트 (PENDING -> PUBLISHED)
        # 키워드가 성공적으로 삽입된 경우에만 PUBLISHED로 변경
        if keyword_inserted:
            update_stmt = (
                update(Announcement)
                .where(Announcement.id == announcement_id)
                .where(Announcement.status == AnnouncementStatus.PENDING.value)
                .values(status=AnnouncementStatus.PUBLISHED.value)
            )

            result = await db.execute(update_stmt)

            status_updated = result.rowcount > 0

            created_notifications = await create_notifications_for_keyword(
                db=db,
                announcement_id=announcement_id,
                keyword_id=keyword.id,
            )
            logger.info(
                "알림 생성 결과: announcement_id=%d, keyword_id=%d, created=%d",
                announcement_id,
                keyword.id,
                created_notifications,
            )

            if auto_commit:
                await db.commit()

            if status_updated:
                logger.info("상태 업데이트 성공: announcement_id=%d", announcement_id)
                return True
            else:
                logger.warning("상태 업데이트 실패(조건 불일치): announcement_id=%d", announcement_id)
                return False
        else:
            # 키워드가 이미 연결되어 있으면 PUBLISHED로 변경하지 않음
            logger.info("키워드가 이미 연결되어 있음. 상태는 변경하지 않음: announcement_id=%d", announcement_id)
            if auto_commit:
                await db.commit()
            return False

    except SQLAlchemyError as exc:
        logger.exception("키워드 분류 및 상태 업데이트 중 DB 오류 발생: announcement_id=%d", announcement_id)
        if auto_commit:
            await db.rollback()
        raise db_query_failed("키워드 분류 및 상태 업데이트 중 데이터베이스 오류가 발생했습니다.") from exc


# ---- 배치 키워드 분류 및 상태 업데이트 (GPU 서버용) ----
async def batch_classify_and_update_announcements(
    db: AsyncSession,
    classifications: list[dict]  # [{"announcement_id": int, "keyword": str}, ...]
) -> dict:
    """
    여러 공지사항에 키워드를 연결하고 상태를 PUBLISHED로 업데이트합니다 (배치 처리).

    Args:
        db: 데이터베이스 세션
        classifications: 분류 요청 목록 [{"announcement_id": int, "keyword": str}, ...]

    Returns:
        dict: 처리 결과 {"total": int, "success_count": int, "failed_count": int, "results": [...]}
    """
    logger.info("배치 키워드 분류 시작: 총 %d건", len(classifications))

    # 키워드 분류 작업 생성
    crawl_job = CrawlJob(
        crawling_site_id=None,  # 키워드 분류 작업은 사이트와 무관
        started_at=datetime.now(),
        status="running",
        announcements_added=0,
        announcements_updated=0
    )
    db.add(crawl_job)
    await db.flush()  # ID 생성

    # 로그 버퍼 (작업 종료 시 하나로 통합)
    log_buffer = []  # (level, message) 튜플 리스트

    results = []
    success_count = 0
    failed_count = 0

    for item in classifications:
        announcement_id = item["announcement_id"]
        keyword_name = item["keyword"]
        title = item.get("title")  # GPU 서버에서 전송한 제목 사용 (없으면 None)

        try:
            success = await classify_and_update_announcement(
                db=db,
                announcement_id=announcement_id,
                keyword_name=keyword_name,
                auto_commit=False  # 배치 처리이므로 자동 commit 비활성화
            )

            if success:
                success_count += 1
                message = f"공지사항 {announcement_id}의 키워드 분류 및 상태 업데이트가 완료되었습니다."
                # 로그 버퍼에 추가 (제목만 표시)
                if title:
                    log_buffer.append(("INFO", f"키워드 분류 성공: title=\"{title}\", keyword={keyword_name}"))
                else:
                    log_buffer.append(("INFO", f"키워드 분류 성공: title=\"(제목 없음)\", keyword={keyword_name}"))

            else:
                failed_count += 1
                message = f"공지사항 {announcement_id}의 상태 업데이트에 실패했습니다. (이미 처리되었거나 존재하지 않음)"
                # 로그 버퍼에 추가 (제목만 표시)
                if title:
                    log_buffer.append(("WARNING", f"키워드 분류 실패: title=\"{title}\", keyword={keyword_name}"))
                else:
                    log_buffer.append(("WARNING", f"키워드 분류 실패: title=\"(제목 없음)\", keyword={keyword_name}"))

            results.append(
                BatchClassifyItemResponse(
                    announcement_id=announcement_id,
                    success=success,
                    message=message
                )
            )

        except Exception as e:
            failed_count += 1
            error_message = f"공지사항 {announcement_id} 처리 중 오류 발생: {str(e)}"
            logger.exception("배치 처리 중 오류: announcement_id=%d", announcement_id)
            # 로그 버퍼에 추가 (제목만 표시)
            if title:
                log_buffer.append(("ERROR", f"키워드 분류 오류: title=\"{title}\", error={str(e)}"))
            else:
                log_buffer.append(("ERROR", f"키워드 분류 오류: title=\"(제목 없음)\", error={str(e)}"))

            results.append(
                BatchClassifyItemResponse(
                    announcement_id=announcement_id,
                    success=False,
                    message=error_message
                )
            )

    # 작업 상태 결정 (실패가 있으면 failed, 없으면 success)
    job_status = "failed" if failed_count > 0 else "success"
    crawl_job.status = job_status
    crawl_job.ended_at = datetime.now()

    # 모든 로그를 하나의 메시지로 통합하여 저장
    if log_buffer:
        try:
            # 가장 높은 레벨 결정 (ERROR > WARNING > INFO > DEBUG)
            level_priority = {"ERROR": 3, "WARNING": 2, "INFO": 1, "DEBUG": 0}
            max_level = max(log_buffer, key=lambda x: level_priority.get(x[0], 0))[0]

            # 모든 로그 메시지를 하나로 합치기
            combined_messages = []
            combined_messages.append(f"[INFO] 배치 키워드 분류 시작: 총 {len(classifications)}건")
            for level, message in log_buffer:
                combined_messages.append(f"[{level}] {message}")
            combined_messages.append(f"[INFO] 배치 키워드 분류 완료: 성공={success_count}건, 실패={failed_count}건, 전체={len(classifications)}건")

            combined_message = "\n".join(combined_messages)

            # 하나의 로그로 저장
            crawl_log = CrawlLog(
                crawl_job_id=crawl_job.id,
                level=max_level,
                message=combined_message
            )
            db.add(crawl_log)
        except Exception as log_exc:
            logger.warning("크롤링 로그 기록 실패: %s", log_exc)
    else:
        # 로그 버퍼가 비어있어도 기본 로그 생성
        try:
            combined_message = f"[INFO] 배치 키워드 분류 시작: 총 {len(classifications)}건\n[INFO] 배치 키워드 분류 완료: 성공={success_count}건, 실패={failed_count}건, 전체={len(classifications)}건"
            crawl_log = CrawlLog(
                crawl_job_id=crawl_job.id,
                level="INFO",
                message=combined_message
            )
            db.add(crawl_log)
        except Exception as log_exc:
            logger.warning("크롤링 로그 기록 실패: %s", log_exc)

    await db.commit()

    email_result = None
    if (
        ANNOUNCEMENT_BASE_URL
        and NOTIFICATION_PAGE_URL
        and KEYWORD_SETTINGS_URL
    ):
        try:
            email_result = await send_pending_keyword_notifications(
                db=db,
                announcement_base_url=ANNOUNCEMENT_BASE_URL,
                notification_page_url=NOTIFICATION_PAGE_URL,
                keyword_settings_url=KEYWORD_SETTINGS_URL,
                lookback_minutes=KEYWORD_EMAIL_LOOKBACK_MINUTES,
            )
            logger.info(
                "키워드 이메일 전송 완료: %s",
                email_result,
            )
        except Exception as exc:
            logger.warning("키워드 이메일 전송 실패: %s", exc, exc_info=True)
    else:
        logger.info(
            "키워드 이메일 전송 스킵: ANNOUNCEMENT_BASE_URL/NOTIFICATION_PAGE_URL/KEYWORD_SETTINGS_URL 미설정"
        )

    logger.info(
        "배치 키워드 분류 완료: 성공=%d건, 실패=%d건, 전체=%d건",
        success_count,
        failed_count,
        len(classifications),
    )

    return {
        "total": len(classifications),
        "success_count": success_count,
        "failed_count": failed_count,
        "results": results,
        "email": email_result,
    }

