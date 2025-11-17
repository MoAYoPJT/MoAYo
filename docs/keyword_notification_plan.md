# 키워드 알림 및 이메일 연계 설계

## 1. 목표

- GPU 키워드 분류 완료 시, 해당 키워드를 구독한 사용자에게 **앱 알림 + 이메일 요약**을 자동으로 전송한다.
- 사용자마다 하루/배치당 **이메일 1통**만 보내고, 대표 공지 + 키워드별 건수 요약을 포함한다.

---

## 2. 데이터 구조

| 테이블                  | 용도                    | 주요 컬럼                                                                     |
| ----------------------- | ----------------------- | ----------------------------------------------------------------------------- |
| `subscriptions`         | 사용자-키워드 구독 관계 | `user_id`, `keyword_id`, `is_active`                                          |
| `notification_queue`    | 알림 큐                 | `user_id`, `announcement_id`, `keyword_id`, `status`, `created_at`, `sent_at` |
| `announcement_keywords` | 공지-키워드 매핑        | `announcement_id`, `keyword_id`                                               |

`notification_queue`는 현재 비어 있으나, `status` (pending/sent/read)와 `sent_at` 컬럼이 있어 큐 및 이력 관리에 적합하다.

### 2-1. `status` 의미 정의

- `pending`: 생성되었으나 사용자가 아직 확인하지 않은 알림 (디폴트 상태)
- `sent`: 이메일·푸시 등 특정 채널로 발송 완료(선택적, 현재 이메일 파이프라인에서는 사용하지 않음)
- `read`: 사용자가 앱에서 읽음 처리한 알림

---

## 3. 전체 플로우

1. **GPU 분류 단계**

   - `/gpu/classify` 응답을 수신하는 즉시, 다음 두 용도로 동일한 리스트를 구성한다.
     - **알림 큐용 데이터**: `notification_queue`에 저장
     - **이메일용 데이터**: 사용자별 알림 묶음(대표 공지, 키워드별 건수 등)으로 재가공
   - 로직:
     1. `keyword_id` 기준으로 `subscriptions`에서 `is_active=True`인 사용자 목록 조회
     2. **관심 지역 매칭**: 사용자 `User.location`과 공지 `Announcement.location`(region_code)이 같은 사용자만 유지
     3. 각 사용자마다 `notification_queue`에 레코드 삽입 (`status='pending'`)  
        (→ 앱 알림 조회용 데이터)
     4. 동시에 “사용자별 알림 묶음” 리스트를 메모리/임시 테이블에 보관하거나 메시지 큐로 전달  
        (→ 이메일 전송 시 동일 데이터를 재사용)

2. **앱 알림 조회**

   - 기존 `/notifications/notifications` API를 그대로 사용.
   - 새로 생성된 pending 알림도 즉시 조회 가능.

3. **이메일 전송 배치**

   - GPU 분류 응답에서 생성한 “사용자별 알림 묶음” 또는 `notification_queue` 기준으로 `status='pending'` 데이터를 사용자별로 집계 (`sent_at IS NULL` 조건으로 중복 전송 방지).
   - 사용자 단위 처리:
     - 모든 pending 알림을 모아 대표 공지 1건 + “키워드별 건수 요약” 생성
     - 아래 템플릿으로 이메일 전송
     - 이메일은 **일회성 안내**로만 사용하며, `notification_queue`의 `status`는 변경하지 않음. 대신 각 알림의 `sent_at`만 채워 중복 발송을 막는다.
       - (즉, 앱 알림은 계속 `pending → read` 흐름을 유지)

4. **읽음 처리**
   - 사용자가 앱에서 알림을 확인하면 기존 API로 `status='read'` 처리.

---

## 4. 이메일 템플릿 (요약)

- 헤더: “{{userName}}님, 구독 키워드 새 소식이 있어요”
- 대표 공지:
  - 키워드 배지 (`#{{primaryKeywordName}}`)
  - 제목/게시일/링크 버튼
- 키워드별 요약 테이블:
  - `#문화 : 2건`, `#행사 : 1건` …
  - 총 건수: `총 {{totalCount}}건`
- CTA: “알림 전체 확인하기” 버튼
- 푸터: 구독 설정 변경 링크, 자동 발송 안내

치환 변수:
| 변수 | 설명 |
| --- | --- |
| `{{userName}}` | 사용자 이름 (없으면 생략) |
| `{{primaryKeywordName}}` | 대표 공지의 키워드 |
| `{{primaryAnnouncementTitle}}`, `{{primaryAnnouncementDate}}`, `{{primaryAnnouncementLink}}` | 대표 공지 정보 |
| `{{keywordSummary}}` | `[{ keywordName, count }, ...]` |
| `{{totalCount}}` | 전체 신규 알림 수 |
| `{{notificationPageLink}}` | 알림 페이지 링크 |
| `{{keywordSettingsLink}}` | 키워드 구독 설정 링크 |

### 4-1. HTML 템플릿 전문

```html
<!DOCTYPE html>
<html lang="ko">
  <head>
    <meta charset="UTF-8" />
    <title>구독 키워드 새 알림</title>
  </head>
  <body
    style="margin:0;padding:0;background-color:#f5f6f8;font-family:'Apple SD Gothic Neo',sans-serif;"
  >
    <table role="presentation" cellpadding="0" cellspacing="0" width="100%">
      <tr>
        <td align="center" style="padding:32px 16px;">
          <table
            role="presentation"
            cellpadding="0"
            cellspacing="0"
            width="600"
            style="max-width:600px;background:#ffffff;border-radius:12px;overflow:hidden;box-shadow:0 10px 25px rgba(15,23,42,0.08);"
          >
            <tr>
              <td style="background:#1f4dff;color:#ffffff;padding:24px 32px;">
                <p
                  style="margin:0 0 6px;font-size:14px;letter-spacing:0.1em;opacity:0.7;"
                >
                  KEYWORD ALERT
                </p>
                <h1 style="margin:0;font-size:22px;font-weight:700;">
                  {{userName}}님, 구독 키워드 새 소식이 있어요!
                </h1>
                <p style="margin:10px 0 0;font-size:14px;opacity:0.85;">
                  지금 확인해 보세요.
                </p>
              </td>
            </tr>
            <tr>
              <td style="padding:28px 32px 12px;">
                <p style="margin:0 0 12px;color:#6b7280;font-size:14px;">
                  대표 공지
                </p>
                <table
                  role="presentation"
                  width="100%"
                  style="border:1px solid #e5e7eb;border-radius:12px;"
                >
                  <tr>
                    <td style="padding:22px;">
                      <span
                        style="display:inline-block;margin-bottom:10px;padding:4px 10px;border-radius:999px;font-size:12px;font-weight:600;background:#eef2ff;color:#312e81;"
                      >
                        #{{primaryKeywordName}}
                      </span>
                      <p
                        style="margin:0 0 10px;font-size:18px;font-weight:600;color:#111827;"
                      >
                        {{primaryAnnouncementTitle}}
                      </p>
                      <p style="margin:0 0 18px;font-size:14px;color:#6b7280;">
                        게시일 {{primaryAnnouncementDate}}
                      </p>
                      <a
                        href="{{primaryAnnouncementLink}}"
                        style="display:inline-block;padding:12px 24px;background:#1f4dff;color:#fff;text-decoration:none;border-radius:8px;font-weight:600;"
                        >자세히 보기</a
                      >
                    </td>
                  </tr>
                </table>
              </td>
            </tr>
            <tr>
              <td style="padding:0 32px 24px;">
                <p style="margin:20px 0 10px;font-size:14px;color:#4b5563;">
                  키워드별 신규 공지
                </p>
                <table
                  role="presentation"
                  width="100%"
                  style="border-collapse:collapse;"
                >
                  {{#each keywordSummary}}
                  <tr>
                    <td style="padding:10px 0;border-bottom:1px solid #f3f4f6;">
                      <strong style="color:#111827;">#{{keywordName}}</strong>
                    </td>
                    <td
                      style="padding:10px 0;border-bottom:1px solid #f3f4f6;text-align:right;color:#1f4dff;font-weight:600;"
                    >
                      {{count}}건
                    </td>
                  </tr>
                  {{/each}}
                </table>
                <p style="margin:12px 0 0;font-size:13px;color:#9ca3af;">
                  총 {{totalCount}}건의 알림이 등록되었습니다.
                </p>
              </td>
            </tr>
            <tr>
              <td style="padding:0 32px 32px;">
                <a
                  href="{{notificationPageLink}}"
                  style="display:block;width:100%;text-align:center;background:#111827;color:#ffffff;text-decoration:none;padding:14px 0;border-radius:10px;font-size:16px;font-weight:600;"
                  >알림 전체 확인하기</a
                >
              </td>
            </tr>
            <tr>
              <td
                style="background:#f9fafb;padding:24px 32px;text-align:center;font-size:12px;color:#9ca3af;"
              >
                <p style="margin:0 0 8px;">
                  이 메일은 구독 키워드 알림 설정에 따라 자동 발송되었습니다.
                </p>
                <p style="margin:0;">
                  키워드 구독 설정 변경:
                  <a
                    href="{{keywordSettingsLink}}"
                    style="color:#1f4dff;text-decoration:none;"
                    >바로가기</a
                  >
                </p>
                <p style="margin:14px 0 0;">
                  © {{currentYear}} 서비스 이름. All rights reserved.
                </p>
              </td>
            </tr>
          </table>
        </td>
      </tr>
    </table>
  </body>
</html>
```

---

## 5. 구현 체크리스트

- [x] GPU 서비스에서 알림 생성 유틸 추가 (`notification_queue` 삽입)
- [ ] 이메일 배치/백그라운드 작업자 구현 (사용자별 pending 묶음 처리)
- [x] SMTP 환경변수/전송 설정 확인
- [x] 이메일 템플릿 적용 및 변수 치환
- [ ] (선택) 이메일 채널에서도 `status='sent'` 시나리오가 필요하면 추가
- [ ] 실패 재시도 전략(선택)
- [x] 앱 알림 조회/읽음 API는 기존 그대로 사용

---

## 6. 향후 확장 아이디어

- 알림 채널 구분 컬럼 추가 (앱/이메일/푸시 등)
- 이메일 발송 빈도 설정 (즉시/일 1회 요약)
- 다국어 지원, 구독 해지(옵트아웃) 링크 포함
- 알림 우선순위/배치 기준 커스터마이징

---

## 7. 이메일 배치 함수 설계

- 함수 이름(예시): `send_pending_keyword_notifications`
- 입력 파라미터
  - `announcement_base_url`: 공지 상세 링크 기본 경로 (예: `https://app/notice`)
  - `notification_page_url`: 알림함 링크
  - `keyword_settings_url`: 키워드 설정 링크
  - `lookback_minutes`: 최근 알림 조회 범위 (기본 30분)
- 처리 순서
  1. `notification_queue`에서 `status='pending'`, `created_at >= now - lookback_minutes` 조건으로 조회
  2. `User.email_opt_in=True`이고 이메일 주소가 있는 사용자만 필터
  3. 사용자별로 알림을 묶어 대표 공지(최신) + 키워드별 건수 요약 생성
  4. 템플릿 입력값
     - `primaryKeywordName`, `primaryAnnouncementTitle`, `primaryAnnouncementDate`, `primaryAnnouncementLink`
     - `keywordSummary` (Counter)
     - `totalCount`, `additionalCount`
  5. SMTP로 HTML 이메일 발송
  6. 실패 시 로그만 남기고, 재시도 로직은 배치 스케줄러에서 처리
- 반환값 예시: `{"processed_users": X, "emails_sent": Y, "notifications_included": Z}`

---

## 8. 환경 변수

| 변수                             | 설명                           | 예시                                        |
| -------------------------------- | ------------------------------ | ------------------------------------------- |
| `ANNOUNCEMENT_BASE_URL`          | 공지 상세 페이지 기본 URL      | `https://app.example.com/notice`            |
| `NOTIFICATION_PAGE_URL`          | 알림함 링크                    | `https://app.example.com/notifications`     |
| `KEYWORD_SETTINGS_URL`           | 키워드 구독 설정 링크          | `https://app.example.com/settings/keywords` |
| `KEYWORD_EMAIL_LOOKBACK_MINUTES` | 이메일 대상 알림 조회 범위(분) | `30`                                        |
| `SMTP_HOST/PORT/USER/PASSWORD`   | 이메일 발송 계정 설정          | `smtp.gmail.com` / `587` / ...              |
| `FROM_EMAIL`                     | 발신자 표시 이름/주소          | `Karrot <noreply@domain.com>`               |
