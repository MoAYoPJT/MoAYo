"""
GPU 서버용 키워드 분류 서비스
크롤링된 공지사항을 GPU 서버에서 키워드 분류하는 기능을 제공합니다.
"""

import logging
from typing import Optional
from sqlalchemy import select, update, MetaData, Table, Column, BigInteger
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.exc import SQLAlchemyError

from ..announcements.models import Announcement
from ..announcements.constants import AnnouncementStatus
from ..keyword.models import Keyword
from ..crawling.models import CrawlLog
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

            if auto_commit:
                await db.commit()

            if result.rowcount > 0:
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

    results = []
    success_count = 0
    failed_count = 0

    for item in classifications:
        announcement_id = item["announcement_id"]
        keyword_name = item["keyword"]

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

                # 크롤링 로그에 성공 기록
                try:
                    crawl_log = CrawlLog(
                        crawl_job_id=None,  # 분류 작업은 별도 job_id 없음
                        level="INFO",
                        message=f"키워드 분류 성공: announcement_id={announcement_id}, keyword={keyword_name}"
                    )
                    db.add(crawl_log)
                    await db.flush()
                except Exception as log_exc:
                    logger.warning("크롤링 로그 기록 실패: %s", log_exc)

            else:
                failed_count += 1
                message = f"공지사항 {announcement_id}의 상태 업데이트에 실패했습니다. (이미 처리되었거나 존재하지 않음)"

                # 크롤링 로그에 실패 기록
                try:
                    crawl_log = CrawlLog(
                        crawl_job_id=None,
                        level="WARNING",
                        message=f"키워드 분류 실패: announcement_id={announcement_id}, keyword={keyword_name}"
                    )
                    db.add(crawl_log)
                    await db.flush()
                except Exception as log_exc:
                    logger.warning("크롤링 로그 기록 실패: %s", log_exc)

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

            # 크롤링 로그에 에러 기록
            try:
                crawl_log = CrawlLog(
                    crawl_job_id=None,
                    level="ERROR",
                    message=f"키워드 분류 오류: announcement_id={announcement_id}, error={str(e)}"
                )
                db.add(crawl_log)
                await db.flush()
            except Exception as log_exc:
                logger.warning("크롤링 로그 기록 실패: %s", log_exc)

            results.append(
                BatchClassifyItemResponse(
                    announcement_id=announcement_id,
                    success=False,
                    message=error_message
                )
            )

    await db.commit()

    logger.info("배치 키워드 분류 완료: 성공=%d건, 실패=%d건, 전체=%d건", success_count, failed_count, len(classifications))

    return {
        "total": len(classifications),
        "success_count": success_count,
        "failed_count": failed_count,
        "results": results
    }

