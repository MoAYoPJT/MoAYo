# 이메일 인증 및 회원가입 플로우

## 개요
사용자가 이메일의 확인 링크를 클릭하여 인증을 완료하는 **토큰 기반** 2단계 회원가입 프로세스입니다.
기존의 6자리 코드 입력 방식에서 개선되어, 사용자 경험이 더욱 간편해졌습니다.

## 프로세스 흐름

### 1단계: 이메일 인증 준비

#### 1-1. 이메일 입력 및 인증 링크 요청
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
- UUID 토큰 생성
- Redis에 저장: `email_verif_token:{token}` = `{email}` (5분 유효)
- 이메일로 확인 링크 전송 (확인 링크에 토큰 포함)
  - base_url은 요청 헤더로부터 자동 추출 (예: http://localhost:3000 또는 https://example.com)
  - 링크 형식: `{base_url}/api/auth/email/confirm/{token}`
  - 예: `http://localhost:3000/api/auth/email/confirm/550e8400-e29b-41d4-a716-446655440000`

---

### 1-2. 사용자가 이메일 링크 클릭
사용자는 이메일에서 확인 링크를 클릭합니다.

```
사용자 클릭 경로:
이메일 -> [확인 버튼 클릭] -> http://localhost:3000/api/auth/email/confirm/550e8400-e29b-41d4-a716-446655440000
```

프론트엔드는 URL에서 토큰을 추출하여 다음 API를 호출합니다:

```
GET /api/auth/email/confirm/{token}

Response (302 - 리다이렉트):
Location: /email-verified?email=user@example.com
```

**동작:**
- Redis에서 토큰 조회: `email_verif_token:{token}`
- 토큰에 해당하는 이메일 추출
- 토큰 키 삭제
- Redis에 인증 완료 플래그 저장: `verified_email:{email}` = `1` (5분 유효)
- SSE를 통해 연결 중인 모든 클라이언트에 알림
- 프론트엔드의 `/email-verified` 페이지로 리다이렉트 (쿼리 파라미터로 이메일 전달)

**에러 응답 (400):**
```html
<!DOCTYPE html>
...
<h1>⚠️ 이메일 인증 실패</h1>
<div class="error-message">
  <strong>오류:</strong> Invalid or expired token
</div>
```

### 1-2-1. 인증 완료 페이지 (/email-verified)
리다이렉트 후 사용자는 인증 완료 페이지를 봅니다:

```
┌─────────────────────────────────┐
│   ✓ 이메일 인증 완료!            │
│                                 │
│   user@example.com의 인증이     │
│   완료되었습니다.                 │
│                                 │
│  [회원가입 페이지로 이동]          │
└─────────────────────────────────┘
```

**동작:**
- URL 쿼리 파라미터에서 이메일 추출
- 로컬스토리지에 `verified_email` 저장
- 사용자가 "회원가입 페이지로 이동" 버튼 클릭 시 `/register` 페이지로 이동
- `/register` 페이지의 Step1에서 로컬스토리지의 이메일이 자동으로 채워짐

**프론트엔드 처리 (React):**
```tsx
// /email-verified 페이지
const params = new URLSearchParams(location.search);
const email = params.get('email');

if (email) {
  // 로컬스토리지에 저장
  localStorage.setItem('verified_email', email);
  // "이메일 인증이 완료되었어요!" 메시지 표시
  // "회원가입 페이지로 이동" 버튼 제공
}
```

```tsx
// /register/step1 페이지
useEffect(() => {
  const verifiedEmail = localStorage.getItem('verified_email');
  if (verifiedEmail) {
    // 이메일 필드에 자동 입력
    setEmail(verifiedEmail);
  }
}, []);
```

---

### 1-3. SSE로 실시간 인증 상태 감시 (선택사항)
프론트엔드는 백그라운드에서 SSE 연결을 유지하여 인증 완료를 실시간으로 감시할 수 있습니다.
(토큰 기반 인증 완료 후 자동으로 이벤트가 발송됩니다)

```javascript
// 프론트엔드 JavaScript 예시
const email = 'user@example.com';
const eventSource = new EventSource(`/api/auth/email/verify-sse/${email}`);

eventSource.addEventListener('message', (event) => {
  const data = JSON.parse(event.data);
  
  if (data.type === 'email_verified') {
    // 인증 완료 시 실행
    console.log('이메일 인증 완료!');
    // 다음 단계 폼 표시
    eventSource.close();
  } else if (data.type === 'timeout') {
    console.log('인증 대기 타임아웃');
    eventSource.close();
  } else if (data.type === 'heartbeat') {
    console.log('연결 유지 중...');
  }
});
```

**동작:**
- 최대 5분(300초) 동안 대기
- 1초마다 Redis에서 인증 상태 확인 (`verified_email:{email}`)
- 인증 완료 시 `email_verified` 이벤트 발송
- 30초마다 heartbeat 전송 (연결 유지)

---

### 1-4. 인증 상태 폴링 (선택사항)
SSE 대신 폴링으로 인증 상태를 확인할 수 있습니다.

```
GET /api/auth/email/status/user@example.com

Response (200):
{
  "email": "user@example.com",
  "verified": true,
  "message": "이메일이 인증되었습니다."
}
```

---

### 2단계: 회원가입 진행

#### 2-1. 회원가입 폼 제출
이메일 필드는 비활성화되고 다른 정보를 입력한 후 제출합니다.

```
POST /api/auth/register
Content-Type: multipart/form-data

form-data:
- username: "john_doe"
- email: "user@example.com"  (읽기 전용)
- password: "SecurePassword123"
- confirmPassword: "SecurePassword123"
- email_opt_in: true
- bio: "Hello, I'm John"
- location: "Seoul"
- profile_image: <file> (선택사항)
```

**동작:**
1. 인증된 이메일 확인 (`verified_email:{email}` 존재)
   - 없으면 403 Forbidden 반환
2. 비밀번호 일치 확인
3. 사용자 이름 중복 확인
4. 이메일 중복 확인 (이미 인증된 이메일이므로 불필요하지만 보안상 확인)
5. 사용자 생성
6. 프로필 이미지 업로드 (있으면)
7. 인증된 이메일 키 삭제 (`verified_email:{email}` 제거)

**Response (201):**
```json
{
  "id": 1,
  "username": "john_doe",
  "email": "user@example.com",
  "is_email_verified": true,
  "role": "user",
  "created_at": "2025-11-11T10:30:00Z",
  "bio": "Hello, I'm John",
  "location": "Seoul",
  "email_opt_in": true
}
```

**에러 응답:**
- 403: 이메일 인증 필요
- 400: 비밀번호 불일치
- 400: 사용자 이름 중복
- 400: 이메일 중복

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

**Step 1: 이메일 입력 및 확인 링크 요청**
```
[이메일 입력 필드 - 활성화] [확인 링크 요청 버튼]
```

**Step 2: 이메일 확인 대기**
```
[이메일 필드 - 읽기 전용]
[메시지: "이메일을 확인하여 확인 링크를 클릭해주세요."]
[SSE 또는 폴링으로 상태 대기 중...]
```

**Step 3: 인증 완료 (SSE 이벤트 수신 또는 폴링 확인)**
```
[이메일 필드 - 읽기 전용] ✓ 인증 완료
[다음 단계 폼 표시]
- 사용자명
- 비밀번호
- 자기소개
- 지역
- 프로필 이미지
[회원가입 버튼]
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

### 시나리오 1: 정상 인증 플로우
```bash
# 1. 확인 링크 요청 (base_url 자동 추출)
curl -X POST -H "Content-Type: application/json" \
  -d '{
    "email":"test@example.com"
  }' \
  http://localhost:8000/api/auth/email/send-code

# 응답:
# {
#   "message": "Verification link sent"
# }
# 
# base_url은 요청의 origin으로부터 자동 추출됨
# 예: http://localhost:8000 → 이메일 링크: http://localhost:8000/api/auth/email/confirm/{token}

# 2. Redis에서 토큰 확인 (개발 환경)
redis-cli KEYS "email_verif_token:*"
# 출력 예: "email_verif_token:550e8400-e29b-41d4-a716-446655440000"

# 3. 토큰 값 확인 (이메일 주소 확인)
redis-cli GET "email_verif_token:550e8400-e29b-41d4-a716-446655440000"
# 출력 예: "test@example.com"

# 4. SSE 연결 시작 (다른 터미널)
curl -N http://localhost:8000/api/auth/email/verify-sse/test@example.com

# 5. 토큰으로 인증 완료
curl -X GET http://localhost:8000/api/auth/email/confirm/550e8400-e29b-41d4-a716-446655440000

# 응답:
# {
#   "confirmed": true,
#   "email": "test@example.com",
#   "message": "Email verified successfully"
# }

# 6. SSE 터미널에서 email_verified 이벤트 확인

# 7. 회원가입 진행
curl -X POST -F "username=testuser" \
  -F "email=test@example.com" \
  -F "password=Pass123!" \
  -F "confirmPassword=Pass123!" \
  -F "email_opt_in=true" \
  -F "bio=Test bio" \
  -F "region=Seoul" \
  http://localhost:8000/api/auth/register
```

### 시나리오 2: SSE 대신 폴링 사용
```bash
# 폴링으로 상태 확인
curl -X GET http://localhost:8000/api/auth/email/status/test@example.com

# 응답 (미인증):
# {
#   "email": "test@example.com",
#   "verified": false,
#   "message": "이메일이 아직 인증되지 않았습니다."
# }

# 토큰 확인 후...

# 응답 (인증 완료):
# {
#   "email": "test@example.com",
#   "verified": true,
#   "message": "이메일이 인증되었습니다."
# }
```

### 시나리오 3: 인증 없이 회원가입 시도
```bash
curl -X POST -F "username=testuser" \
  -F "email=notverified@example.com" \
  -F "password=Pass123!" \
  -F "confirmPassword=Pass123!" \
  -F "email_opt_in=true" \
  -F "bio=Test bio" \
  -F "region=Seoul" \
  http://localhost:8000/api/auth/register

# 응답: 403 Forbidden - "이메일 인증이 필요합니다."
```

### 시나리오 4: 만료된 토큰 사용
```bash
# 5분 이상 대기 후 토큰 사용
curl -X GET http://localhost:8000/api/auth/email/confirm/expired-token

# 응답: 400 Bad Request - "Invalid or expired token"
```

---

## 주의사항

1. **토큰 만료**: 토큰은 5분 후 자동으로 만료되므로, 사용자는 신속하게 확인 링크를 클릭해야 합니다.
2. **일회용 토큰**: 각 인증 시도마다 새로운 UUID 토큰을 생성하므로, 이전 토큰은 더 이상 유효하지 않습니다.
3. **HTTPS 필수**: 프로덕션 환경에서는 반드시 HTTPS를 사용하여 토큰을 보호해야 합니다.
4. **SMTP 설정**: 이메일 전송 실패 시 사용자는 확인 링크를 받지 못하므로, SMTP 설정을 신중하게 구성해야 합니다.
5. **SSE 연결 유지**: 프론트엔드는 인증 링크 요청 후 즉시 SSE 연결을 시작하여 실시간으로 상태를 감시할 수 있습니다.
6. **인증 상태 TTL**: 인증 완료 플래그는 5분의 TTL을 가지므로, 사용자는 인증 후 5분 이내에 회원가입을 완료해야 합니다.
7. **자동 base_url 추출**: base_url은 요청 헤더로부터 자동으로 추출되므로, 개발/프로덕션 환경이나 웹/모바일 어디서든 올바른 도메인이 사용됩니다.

## API 엔드포인트 요약

| 메서드 | 엔드포인트 | 설명 | 인증 필요 |
|--------|-----------|------|---------|
| POST | `/api/auth/email/send-code` | 인증 링크 전송 | ✗ |
| GET | `/api/auth/email/confirm/{token}` | 인증 링크 클릭 처리 | ✗ |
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
