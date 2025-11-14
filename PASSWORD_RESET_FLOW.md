# 비밀번호 재설정 플로우

## 개요
비로그인 상태에서 이메일 인증을 통해 비밀번호를 재설정하는 프로세스입니다.
기존 이메일 인증 로직을 재활용하되, 암호화 토큰과 Redis 플래그를 분리하여 보안성을 강화했습니다.

## API 엔드포인트

### 1. 비밀번호 재설정 요청
```
POST /api/auth/password/forgot
Content-Type: application/json

{
  "email": "user@example.com"
}

Response (200):
{
  "message": "비밀번호 재설정 링크가 이메일로 전송되었습니다."
}
```

**동작:**
- 이메일로 가입된 사용자 확인
- UUID 토큰 생성
- Redis에 저장: `password_reset_token:{token}` = `{email}` (5분 유효)
- 재설정 링크를 이메일로 전송

**에러:**
- 404: 사용자를 찾을 수 없음
- 500: 이메일 전송 실패

---

### 2. 비밀번호 재설정 토큰 검증
```
GET /api/auth/password/reset/{token}

Response (200):
HTML 페이지 - 비밀번호 재설정 준비 완료 메시지

Response (400):
HTML 페이지 - 오류 메시지 (토큰 만료 등)
```

**동작:**
- Redis에서 토큰 조회
- 토큰에서 이메일 추출
- Redis에 준비 플래그 저장: `password_reset_ready:{email}` = "1" (5분 유효)
- 토큰 키 삭제
- HTML 성공 페이지 반환

**특징:**
- 토큰은 한 번만 사용 가능 (삭제됨)
- 준비 플래그로 실제 비밀번호 변경까지의 시간 제한

---

### 3. 비밀번호 재설정 준비 상태 확인
```
GET /api/auth/password/reset-status/{email}

Response (200):
{
  "email": "user@example.com",
  "ready": true,
  "message": "비밀번호 재설정이 준비되었습니다."
}
```

**동작:**
- Redis에서 준비 플래그 존재 여부 확인

---

### 4. 비밀번호 재설정 상태 실시간 감시 (SSE)
```
GET /api/auth/password/reset-sse/{email}

Response (200 OK - Server-Sent Events):
event: message
data: {"type":"heartbeat","timestamp":"2025-11-14T10:00:00Z"}

...

event: message
data: {"type":"password_reset_ready","email":"user@example.com","message":"비밀번호 재설정이 준비되었습니다."}
```

**동작:**
- 최대 5분 동안 준비 상태 감시
- 1초마다 Redis에서 준비 플래그 확인
- 준비 완료 시 이벤트 발송
- 30초마다 heartbeat 전송

---

### 5. 비밀번호 재설정 완료
```
POST /api/auth/password/reset/{email}
Content-Type: application/json

{
  "new_password": "NewSecurePassword123",
  "confirm_password": "NewSecurePassword123"
}

Response (200):
{
  "message": "비밀번호가 재설정되었습니다."
}
```

**동작:**
- 준비 플래그 존재 여부 확인 (없으면 403)
- 새 비밀번호와 확인 비밀번호 일치 확인
- 데이터베이스에 해시된 비밀번호 저장
- 모든 리프레시 토큰 무효화 (보안)
- 준비 플래그 삭제

**에러:**
- 400: 비밀번호 불일치
- 403: 비밀번호 재설정이 준비되지 않음
- 404: 사용자를 찾을 수 없음
- 500: 서버 오류

---

## Redis 키 구조

| 키 | 값 | 유효기간 | 목적 |
|----|----|---------|------|
| `password_reset_token:{token}` | 이메일 주소 | 5분 | 재설정 토큰 저장 |
| `password_reset_ready:{email}` | "1" | 5분 | 재설정 준비 상태 플래그 |

**예시:**
```
password_reset_token:550e8400-e29b-41d4-a716-446655440000 -> "user@example.com"
password_reset_ready:user@example.com -> "1"
```

---

## 프론트엔드 플로우

### 1단계: 비밀번호 재설정 요청
```typescript
// 로그인 페이지 또는 비밀번호 재설정 페이지
const email = "user@example.com";
const response = await fetch('/api/auth/password/forgot', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({ email })
});
// 이메일 확인 메시지 표시
```

### 2단계: 사용자가 이메일 링크 클릭
```
사용자 이메일함 → [비밀번호 재설정 링크 클릭]
→ http://localhost:8000/api/auth/password/reset/{token}
→ HTML 준비 완료 페이지 표시
```

### 3단계: SSE 연결 시작 (백그라운드)
```typescript
// 프론트엔드에서 SSE 연결
const email = localStorage.getItem('password_reset_email');
const eventSource = new EventSource(`/api/auth/password/reset-sse/${email}`);

eventSource.addEventListener('message', (event) => {
  const data = JSON.parse(event.data);
  if (data.type === 'password_reset_ready') {
    // 비밀번호 입력 폼 활성화
    setPasswordResetReady(true);
  }
});
```

### 4단계: 새 비밀번호 입력 및 제출
```typescript
const email = localStorage.getItem('password_reset_email');
const response = await fetch(`/api/auth/password/reset/${email}`, {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({
    new_password: newPassword,
    confirm_password: confirmPassword
  })
});

if (response.ok) {
  // 로그인 페이지로 이동
  navigate('/login');
  alert('비밀번호가 재설정되었습니다. 새 비밀번호로 로그인해주세요.');
}
```

---

## 보안 특징

1. **토큰 일회용성**: 재설정 토큰은 검증 후 삭제되어 재사용 불가능
2. **시간 제한**: 토큰과 준비 플래그 모두 5분 유효기간 설정
3. **이중 검증**: 토큰 검증 후 별도의 준비 플래그로 재설정 가능 여부 확인
4. **토큰 무효화**: 비밀번호 재설정 후 모든 리프레시 토큰 무효화
5. **이메일 기반**: 가입된 이메일로만 재설정 요청 가능

---

## 환경변수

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

### 정상 비밀번호 재설정 플로우

**1단계: 재설정 요청**
```bash
curl -X POST -H "Content-Type: application/json" \
  -d '{"email":"test@example.com"}' \
  http://localhost:8000/api/auth/password/forgot

# 응답:
# {
#   "message": "비밀번호 재설정 링크가 이메일로 전송되었습니다."
# }
```

**2단계: 토큰 검증 (사용자가 이메일 링크 클릭)**
```bash
curl -X GET "http://localhost:8000/api/auth/password/reset/550e8400-e29b-41d4-a716-446655440000"

# 응답: HTML 준비 완료 페이지
```

**3단계: SSE 연결 (백그라운드)**
```bash
curl -N http://localhost:8000/api/auth/password/reset-sse/test@example.com

# 응답 (30초마다):
# data: {"type":"heartbeat","timestamp":"2025-11-14T10:00:00Z"}
```

**4단계: 준비 상태 확인**
```bash
curl -X GET "http://localhost:8000/api/auth/password/reset-status/test@example.com"

# 응답:
# {
#   "email": "test@example.com",
#   "ready": true,
#   "message": "비밀번호 재설정이 준비되었습니다."
# }
```

**5단계: 비밀번호 재설정 완료**
```bash
curl -X POST -H "Content-Type: application/json" \
  -d '{
    "new_password":"NewPassword123",
    "confirm_password":"NewPassword123"
  }' \
  http://localhost:8000/api/auth/password/reset/test@example.com

# 응답:
# {
#   "message": "비밀번호가 재설정되었습니다."
# }
```

---

## 기존 코드와의 관계

### 재활용된 로직
- `_generate_verification_token()`: UUID 토큰 생성
- `redis_client`: Redis 클라이언트
- `get_password_hash()`: 비밀번호 해싱
- `verify_password()`: 비밀번호 검증
- `revoke_refresh_token()`: 토큰 무효화
- `SMTP` 이메일 전송 로직

### 분리된 로직
- `email_verif_token` vs `password_reset_token`: 용도별 토큰 분리
- `verified_email` vs `password_reset_ready`: 용도별 플래그 분리
- `confirm_email_token()` vs `verify_password_reset_token()`: 검증 로직 분리

### 동일한 패턴
- SSE 스트림 구현 (heartbeat + 실시간 감시)
- HTML 반환 (성공/오류 페이지)
- 이메일 전송 (HTML 본문)

