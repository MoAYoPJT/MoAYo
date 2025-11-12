# 이메일 인증 및 회원가입 플로우

## 개요
사용자가 이메일의 확인 링크를 클릭하여 인증을 완료하는 **토큰 기반** 2단계 회원가입 프로세스입니다.
기존의 6자리 코드 입력 방식에서 개선되어, 사용자 경험이 더욱 간편해졌습니다.

## 프로세스 흐름

### 1단계: 이메일 인증 준비

#### 1-1. 이메일 중복 확인
먼저 이메일이 이미 가입되어 있는지 확인합니다.

```
GET /api/auth/email/check?email=user@example.com

Response (200):
{
  "available": true   // true: 사용 가능, false: 이미 가입됨
}
```

**동작:**
- 데이터베이스에서 이메일 중복 확인
- 이미 가입된 이메일이면 `available: false` 반환
- 새로운 이메일이면 `available: true` 반환

**프론트엔드 처리:**
```typescript
// SignupStep1.tsx
const emailCheckResult = await checkEmail(email);
if (!emailCheckResult.available) {
  setEmailError('이미 가입된 이메일입니다');
  return;
}
// 이후 인증 링크 요청 진행
```

---

#### 1-2. 이메일 입력 및 인증 링크 요청
이메일이 새로운 이메일인 경우에만 인증 링크를 요청합니다.

```
POST /api/auth/email/send-code
Content-Type: application/json

{
  "email": "user@example.com"
}

Response (200):
{
  "message": "Verification link sent"
}
```

**동작:**
- 이전 인증 상태 정리: Redis에서 `verified_email:{email}` 키 삭제
- UUID 토큰 생성
- Redis에 저장: `email_verif_token:{token}` = `{email}` (5분 유효)
- 이메일로 확인 링크 전송 (확인 링크에 토큰 포함)
  - base_url은 요청 헤더로부터 자동 추출 (예: http://localhost:8000 또는 https://api.example.com)
  - 링크 형식: `{base_url}/api/auth/email/confirm/{token}`
  - 예: `http://localhost:8000/api/auth/email/confirm/550e8400-e29b-41d4-a716-446655440000`

---

### 1-3. 사용자가 이메일 링크 클릭
사용자는 이메일에서 확인 링크를 클릭합니다.

```
사용자 클릭 경로:
이메일 -> [확인 버튼 클릭] -> http://localhost:8000/api/auth/email/confirm/550e8400-e29b-41d4-a716-446655440000
```

**동작:**
- 링크 클릭 시 백엔드의 `/api/auth/email/confirm/{token}` 엔드포인트로 접근
- Redis에서 토큰 조회: `email_verif_token:{token}`
- 토큰에 해당하는 이메일 추출
- 토큰 키 삭제: `email_verif_token:{token}` 제거
- Redis에 인증 완료 플래그 저장: `verified_email:{email}` = `1` (5분 유효)
- **HTML 성공 페이지 반환** (자동 리다이렉트 없음)
  - 사용자는 메시지를 읽고 수동으로 회원가입 페이지로 돌아감
  - 또는 LocalStorage에 저장된 verified_email로 이전 창의 Sign1 컴포넌트가 자동 업데이트

**응답 (200 OK):**
```html
<!DOCTYPE html>
<html lang="ko">
<head>
    <meta charset="UTF-8">
    <title>이메일 인증 완료</title>
    <style>
        /* ... 스타일 ... */
    </style>
</head>
<body>
    <div class="container">
        <div class="success-icon">✓</div>
        <h1>이메일 인증 완료!</h1>
        <p class="message">이메일 인증이 성공적으로 완료되었습니다.</p>
        <div class="email-display">user@example.com</div>
        <p class="instruction">회원가입 페이지가 자동으로 업데이트됩니다.</p>
        <div class="footer">
            <p>이 창을 닫고 회원가입을 계속 진행해주세요.</p>
        </div>
    </div>
</body>
</html>
```

**에러 응답 (400):**
```html
<!DOCTYPE html>
<html lang="ko">
<head>
    <meta charset="UTF-8">
    <title>이메일 인증 실패</title>
    <style>
        /* ... 스타일 ... */
    </style>
</head>
<body>
    <div class="container">
        <div class="error-icon">✕</div>
        <h1>이메일 인증 실패</h1>
        <p class="message">죄송합니다. 이메일 인증에 실패했습니다.</p>
        <div class="error-details">
            <strong>오류 정보:</strong><br>
            토큰이 유효하지 않거나 만료되었을 수 있습니다.<br>
            다시 인증 메일을 요청해주세요.
        </div>
    </div>
</body>
</html>
```

---

### 1-4. SSE로 실시간 인증 상태 감시
프론트엔드는 백그라운드에서 SSE 연결을 유지하여 인증 완료를 실시간으로 감시합니다.
(모달과 독립적으로 작동하므로 모달을 닫아도 인증 대기는 계속됨)

```javascript
// 프론트엔드 React 예시 (SignupStep1.tsx)
useEffect(() => {
  // emailWaitingForVerification이 설정된 경우에만 SSE 연결
  if (!emailWaitingForVerification) {
    return;
  }

  console.log('SSE 연결 시작:', emailWaitingForVerification);

  const eventSource = new EventSource(
    `/api/auth/email/verify-sse/${encodeURIComponent(emailWaitingForVerification)}`
  );

  eventSource.onmessage = (event) => {
    try {
      const data = JSON.parse(event.data);
      console.log('SSE 메시지 수신:', data);
      
      if (data.type === 'email_verified') {
        console.log('이메일 인증 완료 신호 수신');
        setIsEmailVerified(true);
        setEmailWaitingForVerification(null);  // 인증 대기 상태 해제
        setIsEmailVerificationModalOpen(false);  // 모달 닫기
        localStorage.setItem('verified_email', emailWaitingForVerification);
        eventSource.close();
      }
    } catch (error) {
      console.error('SSE 메시지 파싱 오류:', error, event.data);
    }
  };

  eventSource.onerror = (error) => {
    console.error('SSE 연결 오류:', error);
    eventSource.close();
  };

  // 컴포넌트 언마운트 또는 emailWaitingForVerification 해제 시 연결 종료
  return () => {
    console.log('SSE 연결 종료');
    eventSource.close();
  };
}, [emailWaitingForVerification]);  // ← 모달 상태가 아닌 검증 대기 상태에 의존
```

**API:**
```
GET /api/auth/email/verify-sse/{email}

Response (200 OK - Server-Sent Events):
event: message
data: {"type": "heartbeat", "timestamp": "2025-11-12T10:00:00Z"}

...

event: message
data: {"type": "email_verified", "email": "user@example.com", "message": "Email verified successfully"}
```

**SSE 메시지 타입:**
- `heartbeat`: 연결 유지 신호 (30초마다 전송)
- `email_verified`: 인증 완료 신호
- `timeout`: 인증 대기 타임아웃 (300초 후)

**동작:**
- 최대 5분(300초) 동안 대기
- 1초마다 Redis에서 인증 상태 확인 (`verified_email:{email}`)
- 인증 완료 시 `email_verified` 이벤트 발송
- 30초마다 `heartbeat` 전송 (연결 유지)
- 모달과 무관하게 SSE는 계속 대기 (사용자가 실수로 모달을 닫아도 인증 대기 계속)

---

### 2단계: 회원가입 진행

#### 2-1. 이메일 필드 자동 채우기
인증 완료 후 LocalStorage에 저장된 이메일이 회원가입 Step1에 자동으로 채워집니다.

```typescript
// SignupStep1.tsx
useEffect(() => {
  const verifiedEmail = localStorage.getItem('verified_email');
  if (verifiedEmail) {
    setEmail(verifiedEmail);
    setIsEmailVerified(true);  // 로컬스토리지에 있으면 이미 인증됨
  }
}, []);
```

**UI 변화:**
- 이메일 필드: 비활성화 (읽기 전용)
- 인증 버튼: "인증완료"로 변경되고 비활성화
- 사용자는 다른 정보 입력 진행 가능

---

#### 2-2. 회원가입 폼 제출
Step1 → Step2 → Step3을 거쳐 최종 제출합니다.

**Step1: 기본 정보**
- 이메일 (비활성화, 이미 인증됨)
- 비밀번호
- 비밀번호 확인

**Step2: 프로필 설정**
- 자기소개 (bio)
- 이메일 수신 동의 (email_opt_in)
- 프로필 이미지 (선택사항)

**Step3: 위치 설정**
- 관심 지역 (province + district)

**최종 제출:**
```
POST /api/auth/register
Content-Type: multipart/form-data

form-data:
- username: "john_doe"
- email: "user@example.com"
- password: "SecurePassword123"
- confirmPassword: "SecurePassword123"
- email_opt_in: true
- bio: "Hello, I'm John"
- location: "Seoul Gangnam-gu"
- profile_image: <file> (선택사항)
```

**프론트엔드 전송 처리 (index.tsx):**
```typescript
const formDataToSend = new FormData();
formDataToSend.append('username', finalData.username);
formDataToSend.append('email', finalData.email);
formDataToSend.append('password', finalData.password);
formDataToSend.append('confirmPassword', finalData.password);
formDataToSend.append('email_opt_in', String(finalData.emailAlarm));
formDataToSend.append('bio', finalData.bio || '');
formDataToSend.append(
  'location',  // ← region이 아닌 location 사용
  formatRegionForAPI(finalData.province, finalData.district)
);

if (finalData.profileImageFile) {
  formDataToSend.append('profile_image', finalData.profileImageFile);
}

const response = await registerUser(formDataToSend);
```

**동작:**
1. 모든 필수 필드 유효성 검증
2. 사용자 이름 중복 확인 (Step1에서 이미 확인)
3. 이메일 인증 상태 확인 (`verified_email:{email}` 존재 여부)
   - 없으면 403 Forbidden - "이메일 인증이 필요합니다."
4. 데이터베이스에 사용자 생성
5. 프로필 이미지 업로드 (있으면)
6. 인증된 이메일 키 삭제 (`verified_email:{email}` 제거)

**Response (201 Created):**
```json
{
  "id": 1,
  "username": "john_doe",
  "email": "user@example.com",
  "bio": "Hello, I'm John",
  "location": "Seoul Gangnam-gu",
  "email_opt_in": true,
  "created_at": "2025-11-12T10:30:00Z"
}
```

**에러 응답:**
- 400: 비밀번호 불일치
- 400: 사용자 이름 중복
- 403: 이메일 인증 필요
- 409: 이메일 중복 (이미 가입됨)
- 422: 필드명 불일치 (예: region 대신 location 필요)

---

## Redis 키 구조

| 키 | 값 | 유효기간 | 목적 |
|----|----|---------|------|
| `email_verif_token:{token}` | 이메일 주소 | 5분 | 인증 토큰 저장 |
| `verified_email:{email}` | "1" | 5분 | 인증된 이메일 표시 |

**예시:**
```
email_verif_token:550e8400-e29b-41d4-a716-446655440000 -> "user@example.com"
verified_email:user@example.com -> "1"
```

---

## 프론트엔드 UI 흐름

### 단계별 UI 상태

**SignupStep1: 이메일 입력 및 확인 링크 요청**

1️⃣ 초기 상태
```
┌─────────────────────────────────────────┐
│ 이메일 *                                 │
│ [________________] [메일인증]           │
│                                         │
│ 비밀번호 *                               │
│ [________________]                      │
│                                         │
│ 비밀번호 확인 *                          │
│ [________________]                      │
│                                         │
│ 닉네임 *                                 │
│ [________________] [중복확인]            │
└─────────────────────────────────────────┘
```

2️⃣ 버튼 클릭 시
```
1. 이메일 형식 검증
2. 이메일 중복 확인 (GET /api/auth/email/check?email=...)
   - 이미 있는 이메일 → "이미 가입된 이메일입니다" 에러 표시
   - 새로운 이메일 → 계속 진행
3. 이메일 인증 링크 발송 (POST /api/auth/email/send-code)
4. SSE 연결 시작 (GET /api/auth/email/verify-sse/{email})
5. 모달 표시
```

3️⃣ 모달 표시
```
┌─────────────────────────────────┐
│    이메일 인증                    │
│                                 │
│  인증 메일이 발송되었습니다.      │
│  메일함을 확인해주세요.          │
│                                 │
│            [확인]                │
└─────────────────────────────────┘
```

**주의:** 모달은 단순 알림용입니다. 사용자가 모달을 닫아도 SSE는 계속 백그라운드에서 대기합니다.

4️⃣ 사용자가 이메일 링크 클릭
```
사용자 이메일함 → [링크 클릭] → 성공 페이지 표시
                               ↓
                        자동으로 SignupStep1 업데이트
```

5️⃣ 인증 완료 후 UI 변화
```
┌─────────────────────────────────────────┐
│ 이메일 *                                 │
│ [user@example.com] ✓ [인증완료]         │
│ (읽기 전용)        (비활성화)           │
│                                         │
│ 비밀번호 *                               │
│ [________________]                      │
│                                         │
│ 비밀번호 확인 *                          │
│ [________________]                      │
│                                         │
│ 닉네임 *                                 │
│ [________________] [중복확인]            │
└─────────────────────────────────────────┘
```

---

**SignupStep2: 프로필 설정**
```
┌─────────────────────────────────────────┐
│ 자기소개                                 │
│ [_________________________]             │
│                                         │
│ 프로필 이미지 (선택)                     │
│ [이미지 선택]                           │
│                                         │
│ 이메일 수신 동의                         │
│ [✓] 이메일 수신에 동의합니다            │
│                                         │
│ [이전] [건너뛰기] [다음]                 │
└─────────────────────────────────────────┘
```

---

**SignupStep3: 위치 설정**
```
┌─────────────────────────────────────────┐
│ 관심 지역 *        [현재 위치]           │
│                                         │
│ 지역 선택:                              │
│ ┌─────────────────────────────────────┐
│ │ 시/도: [서울특별시      ▼]          │
│ │ 구/군: [강남구         ▼]          │
│ └─────────────────────────────────────┘
│                                         │
│ [이전] [가입완료]                       │
└─────────────────────────────────────────┘
```

---

**회원가입 완료 페이지**
```
회원가입 성공 → /register/success 페이지로 이동
(이메일 주소 전달)
```

---

## 환경변수 설정

```bash
# Redis
REDIS_URL=redis://localhost:6379/0

# SMTP (이메일 전송용)
SMTP_HOST=smtp.gmail.com
SMTP_PORT=587
SMTP_USER=your-email@gmail.com
SMTP_PASSWORD=your-app-password
FROM_EMAIL=noreply@example.com

# 인증 코드 유효시간
VERIFICATION_CODE_EXPIRE_MINUTES=5
```

---

## 테스트 시나리오

### 시나리오 1: 정상 회원가입 플로우

**단계 1: 이메일 중복 확인**
```bash
curl -X GET "http://localhost:8000/api/auth/email/check?email=test@example.com"

# 응답 (새로운 이메일):
# {
#   "available": true
# }

# 응답 (이미 가입된 이메일):
# {
#   "available": false
# }
```

**단계 2: 이메일 인증 링크 요청**
```bash
curl -X POST -H "Content-Type: application/json" \
  -d '{"email":"test@example.com"}' \
  http://localhost:8000/api/auth/email/send-code

# 응답:
# {
#   "message": "Verification link sent"
# }
#
# 사용자 이메일로 다음 링크 포함한 메일 전송:
# http://localhost:8000/api/auth/email/confirm/{token}
```

**단계 3: SSE 연결 시작 (백그라운드)**
```bash
# 다른 터미널에서 실행
curl -N http://localhost:8000/api/auth/email/verify-sse/test@example.com

# 응답 (30초마다):
# data: {"type":"heartbeat","timestamp":"2025-11-12T10:00:00Z"}
# 
# 인증 완료 후:
# data: {"type":"email_verified","email":"test@example.com","message":"Email verified successfully"}
```

**단계 4: 토큰으로 인증 완료 (사용자가 이메일 링크 클릭)**
```bash
curl -X GET "http://localhost:8000/api/auth/email/confirm/550e8400-e29b-41d4-a716-446655440000"

# 응답: HTML 성공 페이지
# <!DOCTYPE html>
# <html lang="ko">
# ...
# <h1>이메일 인증 완료!</h1>
# ...
# </html>
```

**단계 5: SSE 터미널에서 이벤트 수신 확인**
```
data: {"type":"email_verified","email":"test@example.com","message":"Email verified successfully"}
```

**단계 6: 회원가입 최종 제출**
```bash
curl -X POST \
  -F "username=testuser" \
  -F "email=test@example.com" \
  -F "password=SecurePass123!" \
  -F "confirmPassword=SecurePass123!" \
  -F "email_opt_in=true" \
  -F "bio=Hello" \
  -F "location=Seoul Gangnam-gu" \
  http://localhost:8000/api/auth/register

# 응답 (201 Created):
# {
#   "id": 1,
#   "username": "testuser",
#   "email": "test@example.com",
#   "bio": "Hello",
#   "location": "Seoul Gangnam-gu",
#   "email_opt_in": true,
#   "created_at": "2025-11-12T10:30:00Z"
# }
```

---

### 시나리오 2: 이미 가입된 이메일로 시도
```bash
# 이메일 중복 확인 요청
curl -X GET "http://localhost:8000/api/auth/email/check?email=existing@example.com"

# 응답:
# {
#   "available": false
# }
#
# 프론트엔드에서 "이미 가입된 이메일입니다" 에러 표시
# 인증 프로세스 진행 STOP
```

---

### 시나리오 3: 인증 없이 회원가입 시도
```bash
# Redis에서 verified_email 키가 없는 상태에서 회원가입 요청
curl -X POST \
  -F "username=testuser" \
  -F "email=notverified@example.com" \
  -F "password=SecurePass123!" \
  -F "confirmPassword=SecurePass123!" \
  -F "email_opt_in=true" \
  -F "bio=Hello" \
  -F "location=Seoul" \
  http://localhost:8000/api/auth/register

# 응답 (403 Forbidden):
# {
#   "detail": "이메일 인증이 필요합니다."
# }
```

---

### 시나리오 4: 만료된 토큰 사용
```bash
# 5분 이상 대기 후 토큰 사용
curl -X GET "http://localhost:8000/api/auth/email/confirm/expired-token"

# 응답 (400 Bad Request):
# <!DOCTYPE html>
# ...
# <h1>이메일 인증 실패</h1>
# <div class="error-details">
#   <strong>오류 정보:</strong><br>
#   토큰이 유효하지 않거나 만료되었을 수 있습니다.<br>
#   다시 인증 메일을 요청해주세요.
# </div>
```

---

### 시나리오 5: 필드명 불일치 (location 아닌 region 사용)
```bash
# 잘못된 필드명 사용
curl -X POST \
  -F "username=testuser" \
  -F "email=test@example.com" \
  -F "password=SecurePass123!" \
  -F "confirmPassword=SecurePass123!" \
  -F "region=Seoul"  # ← 잘못된 필드명 (location이어야 함)
  http://localhost:8000/api/auth/register

# 응답 (422 Unprocessable Entity):
# {
#   "detail": [
#     {
#       "loc": ["body", "location"],
#       "msg": "field required",
#       "type": "value_error.missing"
#     }
#   ]
# }
```

---

## 주요 개선사항 (기존 6자리 코드 방식 대비)

| 항목 | 6자리 코드 방식 | 토큰 기반 링크 방식 |
|-----|----------------|-------------------|
| **사용자 경험** | 코드 입력 필요 | 링크 클릭만으로 완료 |
| **보안** | 6자리 숫자로 충돌 가능 | UUID 토큰으로 안전 |
| **오류 가능성** | 사용자 입력 오류 가능 | 입력 없음 |
| **이메일 재전송** | 코드 재생성 필요 | 링크 재생성 필요 |
| **모바일 사용성** | 앱 전환으로 번거로움 | 이메일 앱에서 직접 링크 클릭 |
| **자동화 가능성** | 어려움 | SSE로 자동 감지 |

---

## 주의사항

1. **이메일 중복 확인**: 인증 링크 요청 전 반드시 이메일 중복을 확인해야 합니다. 이미 가입된 이메일은 인증할 수 없습니다.

2. **토큰 만료**: 토큰은 5분 후 자동으로 만료되므로, 사용자는 신속하게 확인 링크를 클릭해야 합니다.

3. **일회용 토큰**: 새로운 인증 링크 요청 시 이전 토큰은 자동으로 삭제되고 새로운 UUID 토큰이 생성됩니다.

4. **SSE와 모달 독립성**: SSE 연결은 모달 상태와 독립적으로 작동합니다. 사용자가 실수로 모달을 닫아도 백그라운드에서 인증 대기를 계속합니다.

5. **인증 상태 TTL**: 인증 완료 플래그는 5분의 TTL을 가지므로, 사용자는 인증 후 5분 이내에 회원가입을 완료해야 합니다.

6. **필드명 일치**: FormData 전송 시 `location`을 사용하고, `region`을 사용하면 422 에러가 발생합니다.

7. **프로필 이미지**: 이미지는 선택사항이므로 없어도 회원가입이 가능합니다.

8. **HTTPS 권장**: 프로덕션 환경에서는 반드시 HTTPS를 사용하여 토큰을 보호해야 합니다.

9. **SMTP 설정**: 이메일 전송 실패 시 사용자는 확인 링크를 받지 못하므로, SMTP 설정을 신중하게 구성해야 합니다.

## API 엔드포인트 요약

| 메서드 | 엔드포인트 | 설명 | 권한 |
|--------|-----------|------|------|
| GET | `/api/auth/email/check?email=...` | 이메일 중복 확인 | ✗ |
| POST | `/api/auth/email/send-code` | 인증 링크 전송 | ✗ |
| GET | `/api/auth/email/confirm/{token}` | 인증 링크 클릭 처리 (HTML 반환) | ✗ |
| GET | `/api/auth/email/verify-sse/{email}` | 실시간 상태 확인 (SSE) | ✗ |
| GET | `/api/auth/email/status/{email}` | 상태 폴링 확인 | ✗ |
| POST | `/api/auth/register` | 회원 가입 (인증 필수) | ✗ |

## 환경변수 설정

### 백엔드 (.env)
```bash
# Redis
REDIS_URL=redis://localhost:6379/0

# SMTP (이메일 전송용)
SMTP_HOST=smtp.gmail.com
SMTP_PORT=587
SMTP_USER=your-email@gmail.com
SMTP_PASSWORD=your-app-password
FROM_EMAIL=noreply@example.com

# 인증 설정
VERIFICATION_CODE_EXPIRE_MINUTES=5

# 프론트엔드 URL (리다이렉트용)
# 개발 환경
FRONTEND_URL=http://127.0.0.1:5173

# 프로덕션 환경
# FRONTEND_URL=https://example.com
```

### 프론트엔드 (.env)
```bash
# 개발 환경
VITE_APP_ENV=development
VITE_BASE_URL=http://127.0.0.1:8000
VITE_USE_MOCK_API=false

# 프로덕션 환경
# VITE_APP_ENV=production
# VITE_BASE_URL=https://api.example.com
# VITE_USE_MOCK_API=false
```

**참고:**
- 프론트엔드의 `VITE_BASE_URL`은 API 서버 주소 (백엔드)
- 백엔드의 `FRONTEND_URL`은 프론트엔드 주소 (리다이렉트용)
- 백엔드 기본값: `http://127.0.0.1:5173` (Vite 개발 서버)
- 프론트엔드 기본값: 환경 자동 감지 (프로덕션에서는 `window.location.origin` 사용)
