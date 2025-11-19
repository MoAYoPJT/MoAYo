"""
키워드 관련 이메일 서비스
"""
from __future__ import annotations

import html
import logging
import smtplib
import ssl
from collections import Counter
from datetime import datetime
from email.message import EmailMessage

from src.auth.config import SMTP_HOST, SMTP_PORT, SMTP_USER, SMTP_PASSWORD, FROM_EMAIL

logger = logging.getLogger(__name__)


def _send_html_email(to_email: str, subject: str, html_body: str) -> bool:
    """HTML 이메일 전송"""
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


# 이메일 템플릿 HTML 구조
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


def build_keyword_summary_rows(summary: Counter[str]) -> str:
    """
    키워드별 알림 개수를 HTML 테이블 행으로 변환합니다.
    """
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


def render_keyword_digest_email(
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
    """
    키워드 알림 이메일 HTML 본문을 렌더링합니다.
    """
    rows = build_keyword_summary_rows(keyword_summary)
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
