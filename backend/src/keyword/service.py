"""
키워드 관련 서비스 로직
"""
from __future__ import annotations

import logging
from typing import List

import html
import smtplib
import ssl
from collections import Counter, defaultdict
from datetime import datetime, timedelta, timezone
from email.message import EmailMessage

from sqlalchemy import func, select, update
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.ext.asyncio import AsyncSession

from .models import Keyword, Notification, Subscription
from .schemas import (
    KeywordListResponse,
    KeywordSubscriptionSyncRequest,
    KeywordSubscriptionSyncResponse,
    NotificationItem,
    NotificationListResponse,
    NotificationMarkReadRequest,
    NotificationMarkReadResult,
)
from .utils import build_keyword_list_response, fetch_all_keywords
from .exceptions import (
    KeywordNotFoundException,
    KeywordSubscriptionSaveException,
    NotificationAccessDeniedException,
    NotificationIdsRequiredException,
    NotificationMarkReadException,
    NotificationNotFoundException,
)
from src.announcements.models import Announcement
from src.auth.models import User
from src.auth.config import SMTP_HOST, SMTP_PORT, SMTP_USER, SMTP_PASSWORD, FROM_EMAIL
from src.announcements.service import resolve_region_names_for_filter

logger = logging.getLogger(__name__)


KEYWORD_DIGEST_TEMPLATE = """<!DOCTYPE html>
<html lang="ko">
  <head>
    <meta charset="UTF-8" />
    <title>구독 키워드 새 알림</title>
  </head>
  <body style="margin:0;padding:0;background-color:#f4f6f8;font-family:'Apple SD Gothic Neo',sans-serif;">
    <table role="presentation" cellpadding="0" cellspacing="0" width="100%">
      <tr>
        <td align="center" style="padding:32px 16px;">
          <table role="presentation" cellpadding="0" cellspacing="0" width="640" style="max-width:640px;background:#ffffff;border-radius:20px;overflow:hidden;border:1px solid #eef0f4;">
            <tr>
              <td style="padding:36px 44px 28px;">
                <p style="margin:0 0 12px;font-size:12px;letter-spacing:0.3em;color:#ff6600;font-weight:600;">MOAYO ALERT</p>
                <h1 style="margin:0;font-size:24px;font-weight:700;color:#0f172a;">{user_name}님, 구독 키워드 새 소식이 있어요!</h1>
                <p style="margin:12px 0 0;font-size:15px;color:#475467;">모아요에서 엄선한 최신 소식을 지금 확인해 보세요.</p>
              </td>
            </tr>
            <tr>
              <td style="padding:0 44px;">
                <div style="height:1px;background:linear-gradient(90deg,#ffe1cc 0%,rgba(255,225,204,0) 80%);"></div>
              </td>
            </tr>
            <tr>
              <td style="padding:28px 32px 12px;">
                <p style="margin:0 0 12px;color:#ff6600;font-size:14px;font-weight:600;">대표 공지</p>
                <table role="presentation" width="100%" style="border:1px solid #f7d5bf;border-radius:16px;background:#fffdfb;">
                  <tr>
                    <td style="padding:24px;">
                      <span style="display:inline-block;margin-bottom:12px;padding:6px 12px;border-radius:999px;font-size:12px;font-weight:600;background:#fff2ec;color:#b93901;">#{primary_keyword_name}</span>
                      <p style="margin:0 0 10px;font-size:20px;font-weight:600;color:#101828;">{primary_announcement_title}</p>
                      <p style="margin:0 0 18px;font-size:14px;color:#667085;">게시일 {primary_announcement_date}</p>
                      <a href="{primary_announcement_link}" style="display:inline-block;padding:12px 26px;background:#ff6600;color:#fff;text-decoration:none;border-radius:10px;font-weight:600;">자세히 보기</a>
                      {additional_text}
                    </td>
                  </tr>
                </table>
              </td>
            </tr>
            <tr>
              <td style="padding:0 32px 24px;">
                <p style="margin:20px 0 10px;font-size:14px;color:#475467;font-weight:600;">키워드별 신규 공지</p>
                <table role="presentation" width="100%" style="border-collapse:collapse;">
                  {keyword_summary_rows}
                </table>
                <p style="margin:12px 0 0;font-size:13px;color:#98a2b3;">총 {total_count}건의 알림이 등록되었습니다.</p>
              </td>
            </tr>
            <tr>
              <td style="padding:0 32px 32px;">
                <a href="{notification_page_link}" style="display:block;width:100%;text-align:center;background:#ff6600;color:#ffffff;text-decoration:none;padding:14px 0;border-radius:12px;font-size:16px;font-weight:600;">알림 전체 확인하기</a>
              </td>
            </tr>
            <tr>
              <td style="background:#f8f9fb;padding:24px 32px;text-align:center;font-size:12px;color:#98a2b3;">
                <p style="margin:0 0 8px;">이 메일은 구독 키워드 알림 설정에 따라 자동 발송되었습니다.</p>
                <p style="margin:0;">키워드 구독 설정 변경: <a href="{keyword_settings_link}" style="color:#ff6600;text-decoration:none;font-weight:600;">바로가기</a></p>
                <p style="margin:14px 0 0;">© {current_year} 모아요. All rights reserved.</p>
              </td>
            </tr>
          </table>
        </td>
      </tr>
    </table>
  </body>
</html>
"""


def _build_keyword_summary_rows(summary: Counter[str]) -> str:
    if not summary:
        return """
        <tr>
          <td style="padding:10px 0;border-bottom:1px solid #f3f4f6;color:#6b7280;">
            새로 등록된 키워드 알림이 1건뿐입니다.
          </td>
          <td style="padding:10px 0;border-bottom:1px solid #f3f4f6;text-align:right;color:#ff6600;font-weight:600;">
            1건
          </td>
        </tr>
        """

    rows = []
    for keyword, count in summary.items():
        rows.append(
            f"""
        <tr>
          <td style="padding:10px 0;border-bottom:1px solid #f3f4f6;">
            <strong style="color:#111827;">#{html.escape(keyword)}</strong>
          </td>
          <td style="padding:10px 0;border-bottom:1px solid #f3f4f6;text-align:right;color:#ff6600;font-weight:600;">
            {count}건
          </td>
        </tr>
        """
        )
    return "\n".join(rows)


def _render_keyword_digest_email(
    user_name: str,
    primary_keyword_name: str,
    primary_title: str,
    primary_date: str,
    primary_link: str,
    keyword_summary: Counter[str],
    total_count: int,
    additional_count: int,
    notification_page_link: str,
    keyword_settings_link: str,
) -> str:
    rows = _build_keyword_summary_rows(keyword_summary)
    additional_text = ""
    if additional_count > 0:
        additional_text = (
            f'<p style="margin:16px 0 0;font-size:14px;color:#4b5563;">외 <strong>{additional_count}</strong>건의 관련 공지가 더 있습니다.</p>'
        )

    return KEYWORD_DIGEST_TEMPLATE.format(
        user_name=user_name or "회원",
        primary_keyword_name=html.escape(primary_keyword_name),
        primary_announcement_title=html.escape(primary_title),
        primary_announcement_date=primary_date,
        primary_announcement_link=primary_link,
        additional_text=additional_text,
        keyword_summary_rows=rows,
        total_count=total_count,
        notification_page_link=notification_page_link,
        keyword_settings_link=keyword_settings_link,
        current_year=datetime.now().year,
    )


def _send_html_email(to_email: str, subject: str, html_body: str) -> bool:
    if not (SMTP_HOST and SMTP_USER and SMTP_PASSWORD):
        logger.warning("SMTP 설정이 없어 이메일 전송을 건너뜁니다. to=%s", to_email)
        return False

    msg = EmailMessage()
    msg["Subject"] = subject
    msg["From"] = FROM_EMAIL or SMTP_USER
    msg["To"] = to_email
    msg.set_content("HTML 이메일을 확인해 주세요.")
    msg.add_alternative(html_body, subtype="html")

    try:
        context = ssl.create_default_context()
        with smtplib.SMTP(SMTP_HOST, SMTP_PORT, timeout=10) as server:
            server.starttls(context=context)
            server.login(SMTP_USER, SMTP_PASSWORD)
            server.send_message(msg)
        return True
    except Exception as exc:
        logger.exception("이메일 전송 실패: to=%s, error=%s", to_email, exc)
        return False


async def get_keyword_list_response(db: AsyncSession) -> KeywordListResponse:
    """
    등록 가능한 전체 키워드 목록을 조회하여 응답 스키마 형태로 반환한다.
    """
    keywords = await fetch_all_keywords(db)
    logger.info("키워드 목록 조회: count=%d", len(keywords))
    return build_keyword_list_response(keywords, set())


async def get_user_keyword_subscriptions(
    db: AsyncSession, user_id: int
) -> KeywordListResponse:
    """
    사용자가 구독 중인 키워드 목록을 조회하여 응답 스키마 형태로 반환한다.
    """
    logger.info("사용자 키워드 구독 목록 조회: user_id=%d", user_id)

    keywords = await fetch_all_keywords(db)

    # 사용자가 구독 중인 키워드 ID 조회
    subscribed_stmt = select(Subscription.keyword_id).where(
        Subscription.user_id == user_id, Subscription.is_active.is_(True)
    )
    subscribed_result = await db.execute(subscribed_stmt)
    subscribed_keyword_ids = set(subscribed_result.scalars().all())

    logger.info(
        "사용자 키워드 구독 목록 조회 완료: user_id=%d, total=%d, subscribed=%d",
        user_id,
        len(keywords),
        len(subscribed_keyword_ids),
    )

    return build_keyword_list_response(keywords, subscribed_keyword_ids)


async def update_keyword_subscriptions(
    db: AsyncSession, user_id: int, payload: KeywordSubscriptionSyncRequest
) -> KeywordSubscriptionSyncResponse:
    """
    요청으로 전달된 키워드 ID 목록만 활성 상태로 유지하고, 나머지는 비활성화한다.
    """
    keyword_ids_in_request = list(dict.fromkeys(payload.keyword_ids))
    new_active_keyword_ids = set(keyword_ids_in_request)

    logger.info(
        "키워드 구독 상태 동기화 시작: user_id=%d, new_active_ids=%s",
        user_id,
        keyword_ids_in_request,
    )

    if new_active_keyword_ids:
        existing_keywords_stmt = select(Keyword.id).where(
            Keyword.id.in_(new_active_keyword_ids)
        )
        existing_keywords_result = await db.execute(existing_keywords_stmt)
        existing_keyword_ids = set(existing_keywords_result.scalars().all())

        missing_keyword_ids = list(new_active_keyword_ids - existing_keyword_ids)
        if missing_keyword_ids:
            raise KeywordNotFoundException(missing_keyword_ids)

    subscriptions_stmt = select(Subscription).where(Subscription.user_id == user_id)
    subscriptions_result = await db.execute(subscriptions_stmt)
    existing_subscriptions = {
        subscription.keyword_id: subscription
        for subscription in subscriptions_result.scalars().all()
    }

    existing_keyword_ids = set(existing_subscriptions.keys())
    existing_active_keyword_ids = {
        keyword_id
        for keyword_id, subscription in existing_subscriptions.items()
        if subscription.is_active
    }

    keyword_ids_to_create = new_active_keyword_ids - existing_keyword_ids
    keyword_ids_to_activate = new_active_keyword_ids & (
        existing_keyword_ids - existing_active_keyword_ids
    )
    keyword_ids_to_deactivate = existing_active_keyword_ids - new_active_keyword_ids

    for keyword_id in keyword_ids_to_activate:
        existing_subscriptions[keyword_id].is_active = True

    for keyword_id in keyword_ids_to_deactivate:
        existing_subscriptions[keyword_id].is_active = False

    for keyword_id in keyword_ids_to_create:
        db.add(
            Subscription(
                user_id=user_id,
                keyword_id=keyword_id,
                is_active=True,
            )
        )

    try:
        await db.commit()
    except SQLAlchemyError as exc:
        await db.rollback()
        logger.exception(
            "키워드 구독 상태 동기화 중 오류 발생: user_id=%d, new_active_ids=%s",
            user_id,
            keyword_ids_in_request,
        )
        raise KeywordSubscriptionSaveException() from exc

    logger.info(
        "키워드 구독 상태 동기화 완료: user_id=%d, active_count=%d",
        user_id,
        len(new_active_keyword_ids),
    )

    return KeywordSubscriptionSyncResponse(
        message="키워드 구독 상태를 성공적으로 업데이트했습니다.",
    )


async def get_user_notifications(
    db: AsyncSession, user_id: int
) -> NotificationListResponse:
    """
    사용자의 알림 목록을 조회하여 응답 스키마 형태로 반환한다.
    """
    from sqlalchemy import select
    from sqlalchemy.orm import joinedload

    logger.info("사용자 알림 목록 조회: user_id=%d", user_id)

    try:
        stmt = (
            select(Notification)
            .options(
                joinedload(Notification.announcement),
                joinedload(Notification.keyword),
            )
            .where(Notification.user_id == user_id)
            .order_by(Notification.created_at.desc())
        )

        result = await db.execute(stmt)
        notifications = result.unique().scalars().all()

        logger.info(
            "사용자 알림 목록 조회 완료: user_id=%d, count=%d",
            user_id,
            len(notifications),
        )

        return NotificationListResponse(
            notifications=[
                NotificationItem(
                    id=notification.id,
                    announcement_id=notification.announcement_id,
                    keyword_id=notification.keyword_id,
                    status=notification.status,
                    created_at=notification.created_at,
                    sent_at=notification.sent_at,
                    announcement_title=notification.announcement.title if notification.announcement else None,
                    keyword_name=notification.keyword.keyword if notification.keyword else None,
                )
                for notification in notifications
            ]
        )
    except SQLAlchemyError as exc:
        logger.exception("사용자 알림 목록 조회 중 오류 발생: user_id=%d", user_id)
        # For read operations, we can return empty list instead of raising exception
        return NotificationListResponse(notifications=[])


async def mark_notifications_as_read(
    db: AsyncSession, user_id: int, payload: NotificationMarkReadRequest
) -> NotificationMarkReadResult:
    """
    사용자의 알림을 읽음 처리한다.
    """
    notification_ids = list(dict.fromkeys(payload.notification_ids))  # 중복 제거 + 순서 보존
    if not notification_ids:
        raise NotificationIdsRequiredException()

    logger.info("알림 읽음 처리 시작: user_id=%d, notification_ids=%s", user_id, notification_ids)

    # 요청된 알림 ID가 존재하는지 확인
    existing_stmt = select(Notification.id).where(Notification.id.in_(notification_ids))
    existing_result = await db.execute(existing_stmt)
    existing_ids = set(existing_result.scalars().all())

    missing_ids = [nid for nid in notification_ids if nid not in existing_ids]
    if missing_ids:
        raise NotificationNotFoundException(missing_ids)

    # 사용자가 접근할 수 있는 알림인지 확인
    user_accessible_stmt = select(Notification.id).where(
        Notification.id.in_(notification_ids), Notification.user_id == user_id
    )
    user_accessible_result = await db.execute(user_accessible_stmt)
    accessible_ids = set(user_accessible_result.scalars().all())

    inaccessible_ids = [nid for nid in notification_ids if nid not in accessible_ids]
    if inaccessible_ids:
        raise NotificationAccessDeniedException(inaccessible_ids)

    # 읽음 처리 (pending 상태인 것만)
    update_stmt = (
        update(Notification)
        .where(
            Notification.id.in_(notification_ids),
            Notification.user_id == user_id,
            Notification.status == "pending",
        )
        .values(status="read", sent_at=func.now())
    )

    try:
        await db.execute(update_stmt)
        await db.commit()
    except SQLAlchemyError as exc:
        await db.rollback()
        logger.exception(
            "알림 읽음 처리 중 오류 발생: user_id=%d, notification_ids=%s",
            user_id,
            notification_ids,
        )
        raise NotificationMarkReadException() from exc

    # 실제로 업데이트된 알림 ID 확인 (읽음 처리된 것들)
    select_stmt = select(Notification.id).where(
        Notification.id.in_(notification_ids),
        Notification.user_id == user_id,
        Notification.status == "read",
    )
    result = await db.execute(select_stmt)
    marked_ids = result.scalars().all()

    logger.info(
        "알림 읽음 처리 완료: user_id=%d, requested=%d, marked=%d",
        user_id,
        len(notification_ids),
        len(marked_ids),
    )

    return NotificationMarkReadResult(marked_notification_ids=list(marked_ids))


async def create_notifications_for_keyword(
    db: AsyncSession,
    announcement_id: int,
    keyword_id: int,
) -> int:
    """
    사용자 관심 지역과 키워드가 모두 일치하는 경우 notification_queue에 레코드를 생성한다.

    Returns:
        생성된 알림 수
    """
    announcement = await db.get(Announcement, announcement_id)
    if not announcement:
        logger.warning(
            "알림 생성 실패: announcement가 존재하지 않습니다 (announcement_id=%d)",
            announcement_id,
        )
        return 0

    region_code = announcement.location

    subscriber_stmt = (
        select(User.id, User.location)
        .join(Subscription, Subscription.user_id == User.id)
        .where(
            Subscription.keyword_id == keyword_id,
            Subscription.is_active.is_(True),
        )
    )

    subscriber_result = await db.execute(subscriber_stmt)
    subscriber_rows = subscriber_result.all()

    matching_user_ids: set[int] = set()
    ann_region = (region_code or "").strip()

    for user_id, user_region in subscriber_rows:
        candidates = resolve_region_names_for_filter(user_region) or []

        for candidate in candidates:
            cand = (candidate or "").strip()
            if not cand or not ann_region:
                continue

            if (
                ann_region == cand
                or ann_region.startswith(cand)
                or cand.startswith(ann_region)
            ):
                matching_user_ids.add(user_id)
                break

    if not matching_user_ids:
        logger.info(
            "알림 대상 없음: keyword_id=%d, region=%s",
            keyword_id,
            region_code,
        )
        return 0

    existing_stmt = select(Notification.user_id).where(
        Notification.announcement_id == announcement_id,
        Notification.user_id.in_(matching_user_ids),
    )
    existing_result = await db.execute(existing_stmt)
    existing_user_ids = set(existing_result.scalars().all())

    notifications: list[Notification] = []
    for user_id in matching_user_ids:
        if user_id in existing_user_ids:
            continue
        notifications.append(
            Notification(
                user_id=user_id,
                announcement_id=announcement_id,
                keyword_id=keyword_id,
                status="pending",
            )
        )

    if not notifications:
        logger.info(
            "모든 대상에게 이미 알림이 존재: announcement_id=%d, keyword_id=%d",
            announcement_id,
            keyword_id,
        )
        return 0

    db.add_all(notifications)
    await db.flush()

    created_count = len(notifications)
    logger.info(
        "알림 생성 완료: announcement_id=%d, keyword_id=%d, count=%d",
        announcement_id,
        keyword_id,
        created_count,
    )
    return created_count


async def send_pending_keyword_notifications(
    db: AsyncSession,
    announcement_base_url: str,
    notification_page_url: str,
    keyword_settings_url: str,
    lookback_minutes: int = 30,
) -> dict:
    """
    최근 생성된 알림을 사용자별로 묶어 이메일 템플릿 형태로 전송한다.
    """
    cutoff = datetime.now(timezone.utc) - timedelta(minutes=lookback_minutes)

    stmt = (
        select(Notification, User, Announcement, Keyword)
        .join(User, Notification.user_id == User.id)
        .join(Announcement, Notification.announcement_id == Announcement.id)
        .join(Keyword, Notification.keyword_id == Keyword.id)
        .where(
            Notification.created_at >= cutoff,
            Notification.status == "pending",
            Notification.sent_at.is_(None),
            User.email_opt_in.is_(True),
            User.email.is_not(None),
        )
    )

    result = await db.execute(stmt)
    rows = result.all()

    notifications_by_user: dict[int, list] = defaultdict(list)
    user_map: dict[int, User] = {}

    for notification, user, announcement, keyword in rows:
        user_map[user.id] = user
        notifications_by_user[user.id].append(
            {
                "notification": notification,
                "announcement": announcement,
                "keyword": keyword,
            }
        )

    if not notifications_by_user:
        return {"processed_users": 0, "emails_sent": 0, "notifications_included": 0}

    emails_sent = 0
    total_notifications = 0
    processed_users = len(notifications_by_user)

    notifications_marked: list[Notification] = []

    for user_id, items in notifications_by_user.items():
        user = user_map[user_id]
        user_notifications = sorted(
            items, key=lambda entry: entry["notification"].created_at, reverse=True
        )

        total_count = len(user_notifications)
        total_notifications += total_count

        primary = user_notifications[0]
        announcement = primary["announcement"]
        keyword = primary["keyword"]

        posted_at = announcement.posted_at or primary["notification"].created_at
        primary_date = posted_at.strftime("%Y-%m-%d") if posted_at else "-"

        announcement_link = f"{announcement_base_url.rstrip('/')}/{announcement.id}"

        keyword_summary = Counter(
            entry["keyword"].keyword for entry in user_notifications
        )
        additional_count = max(total_count - 1, 0)

        html_body = _render_keyword_digest_email(
            user_name=user.username or user.email,
            primary_keyword_name=keyword.keyword,
            primary_title=announcement.title or "제목 없음",
            primary_date=primary_date,
            primary_link=announcement_link,
            keyword_summary=keyword_summary,
            total_count=total_count,
            additional_count=additional_count,
            notification_page_link=notification_page_url,
            keyword_settings_link=keyword_settings_url,
        )

        subject_suffix = f" 외 {additional_count}건" if additional_count > 0 else ""
        subject = f"[모아요] '{keyword.keyword}' 키워드 새 알림{subject_suffix}"

        if _send_html_email(user.email, subject, html_body):
            emails_sent += 1
            now_ts = datetime.now(timezone.utc)
            for entry in user_notifications:
                entry["notification"].sent_at = now_ts
                notifications_marked.append(entry["notification"])
        else:
            logger.warning("이메일 전송 실패로 해당 사용자 건을 유지합니다: user_id=%d", user_id)

    if notifications_marked:
        await db.flush()
        await db.commit()

    return {
        "processed_users": processed_users,
        "emails_sent": emails_sent,
        "notifications_included": total_notifications,
    }


