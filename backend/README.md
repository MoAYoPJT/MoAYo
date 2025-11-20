# 모아요 (MOAYO) 백엔드 API

> 공지사항 크롤링 및 지능형 키워드 알림 서비스의 FastAPI 백엔드

## 📋 목차

- [프로젝트 개요](#프로젝트-개요)
- [주요 기능](#주요-기능)
- [기술 스택](#기술-스택)
- [프로젝트 구조](#프로젝트-구조)
- [설치 및 실행](#설치-및-실행)
- [API 문서](#api-문서)
- [핵심 기능 상세](#핵심-기능-상세)
- [환경 설정](#환경-설정)
- [데이터베이스 스키마](#데이터베이스-스키마)

---

## 🎯 프로젝트 개요

**모아요**는 전국 공지사항을 자동으로 크롤링하고, GPU 기반 자연어 처리를 통해 사용자의 관심 키워드와 지역에 맞게 **지능형 알림**을 제공하는 서비스입니다.

### 핵심 기능

1. **자동 크롤링**: 정부기관, 지자체, 공공기관의 공지사항 자동 수집
2. **GPU 기반 분류**: 크롤링된 공지사항을 키워드로 자동 분류
3. **개인화 알림**: 사용자의 구독 키워드 + 관심 지역 기반 이메일 알림
4. **커뮤니티**: 사용자 간 정보 공유 및 토론
5. **북마크**: 관심 공지사항 저장 및 관리

---

## ✨ 주요 기능

### 1. 🕷️ 크롤링 시스템

- **멀티 사이트 크롤링**: 100+ 공공 웹사이트 동시 크롤링
- **스케줄 기반 자동화**: JSON 설정 기반 주기적 크롤링
- **지역별 필터링**: 서울, 경기, 부산 등 지역별 공지 수집
- **축제 정보 크롤링**: 공공 API 활용한 축제 정보 통합

**기술:**
- ThreadPoolExecutor를 활용한 병렬 크롤링
- APScheduler 기반 스케줄링
- BeautifulSoup + Selenium 기반 웹 스크래핑

### 2. 🤖 AI 기반 키워드 분류

- **GPU 서버 연동**: 외부 GPU 서버에서 자연어 처리
- **배치 처리**: 대량 공지사항의 효율적인 분류
- **자동 알림 생성**: 분류 완료 후 즉시 알림 생성

**프로세스:**
```
PENDING → GPU 분류 → PUBLISHED → 알림 생성 → 이메일 발송
```

### 3. 📧 스마트 이메일 알림

- **개인화 필터링**: 사용자 키워드 + 지역 자동 매칭
- **다이제스트 형식**: 여러 알림을 하나의 이메일로 통합
- **스타일링 HTML**: 디자인된 이메일 템플릿
- **배치 발송**: 최근 30분 내 알림을 묶어 전송

### 4. 👥 사용자 관리

- **인증 시스템**: JWT 기반 토큰 인증
- **프로필 관리**: 사용자 정보 및 프로필 이미지 관리
- **S3 연동**: AWS S3 기반 이미지 저장
- **지역 기반 필터링**: 관심 지역 설정

### 5. 🔖 북마크 시스템

- **공지사항 저장**: 관심 공지 북마크
- **폴더 관리**: 카테고리별 정리
- **상태 추적**: 읽음/안 읽음 표시

### 6. 💬 커뮤니티

- **게시판**: 사용자 간 정보 공유
- **댓글**: 게시물별 토론
- **추천/비추천**: 유용한 정보 평가

---

## 🛠️ 기술 스택

### 핵심 프레임워크

| 항목 | 기술 | 버전 |
|------|------|------|
| **웹 프레임워크** | FastAPI | 0.118.0+ |
| **서버** | Uvicorn | 0.37.0+ |
| **ORM** | SQLAlchemy (Async) | 2.0.0+ |
| **DB Driver** | AsyncPG | 0.30.0+ |
| **인증** | JWT (PyJWT) | 2.10.0+ |
| **비밀번호** | Argon2 (pwdlib) | 0.2.0+ |
| **AWS** | Boto3 | 1.40.70+ |

### 주요 라이브러리

```
fastapi>=0.118.0           # 웹 프레임워크
uvicorn[standard]>=0.37.0  # ASGI 서버
sqlalchemy[asyncio]>=2.0.0 # ORM (비동기)
asyncpg>=0.30.0            # PostgreSQL 비동기 드라이버
python-dotenv>=1.1.1       # 환경 변수 관리
pyjwt>=2.10.0              # JWT 토큰
pwdlib[argon2]>=0.2.0      # 비밀번호 해싱
python-multipart>=0.0.20   # 멀티파트 폼 처리
email-validator>=2.3.0     # 이메일 검증
boto3>=1.40.70             # AWS SDK
aiofiles>=25.1.0           # 비동기 파일 처리
```

### 외부 서비스

- **PostgreSQL**: 데이터 저장
- **Redis**: 토큰/인증 캐싱
- **AWS S3**: 이미지 저장
- **SMTP**: 이메일 발송
- **GPU 서버**: 자연어 처리 및 분류

---

## 📁 프로젝트 구조

```
backend/
├── src/
│   ├── main.py                 # 메인 애플리케이션
│   ├── database.py             # DB 연결 설정
│   │
│   ├── auth/                   # 🔐 인증 모듈
│   │   ├── models.py           # 사용자 DB 모델
│   │   ├── schemas.py          # 요청/응답 스키마
│   │   ├── router.py           # API 라우트
│   │   ├── service.py          # 비즈니스 로직
│   │   ├── dependencies.py     # JWT 의존성
│   │   ├── config.py           # 인증 설정
│   │   └── utils.py            # 유틸 함수
│   │
│   ├── users/                  # 👤 사용자 관리
│   │   ├── models.py           # 사용자 프로필, 이미지 모델
│   │   ├── service.py          # 프로필/이미지 관리
│   │   ├── router.py           # 사용자 API
│   │   ├── schemas.py          # 스키마
│   │   └── exceptions.py       # 예외 처리
│   │
│   ├── announcements/          # 📰 공지사항
│   │   ├── models.py           # Announcement, Attachment 모델
│   │   ├── service.py          # 공지사항 조회/필터링
│   │   ├── router.py           # 공지사항 API
│   │   ├── schemas.py          # 스키마
│   │   └── constants.py        # 상수 (상태, 타입)
│   │
│   ├── crawling/               # 🕷️ 크롤링 시스템
│   │   ├── service.py          # 크롤링 메인 로직
│   │   ├── scheduler_service.py # 지역별 크롤링 스케줄
│   │   ├── thread_pool_crawler.py # 병렬 크롤링
│   │   ├── content_extractor_with_rules.py # HTML 파싱
│   │   ├── festival_crawler.py # 축제 정보 크롤링
│   │   ├── job_logger.py       # 크롤링 로그
│   │   ├── router.py           # 크롤링 API
│   │   ├── models.py           # CrawlJob, CrawlLog 모델
│   │   ├── scheduler.py        # APScheduler 설정
│   │   ├── config.py           # 크롤링 설정
│   │   ├── rules/              # 크롤링 규칙 JSON
│   │   └── data/               # 크롤링 결과 저장
│   │
│   ├── gpu/                    # 🤖 GPU 기반 분류
│   │   ├── service.py          # GPU 분류 로직
│   │   ├── router.py           # GPU API
│   │   ├── schemas.py          # 스키마
│   │   └── config.py           # GPU 서버 설정
│   │
│   ├── keyword/                # 🔑 키워드 & 알림
│   │   ├── models.py           # Keyword, Subscription, Notification 모델
│   │   ├── service.py          # 키워드 구독, 알림 발송
│   │   ├── router.py           # 키워드 API
│   │   ├── schemas.py          # 스키마
│   │   ├── utils.py            # 이메일 템플릿
│   │   └── exceptions.py       # 예외 처리
│   │
│   ├── bookmark/               # 🔖 북마크
│   │   ├── models.py           # Bookmark 모델
│   │   ├── service.py          # 북마크 로직
│   │   ├── router.py           # 북마크 API
│   │   └── schemas.py          # 스키마
│   │
│   ├── community/              # 💬 커뮤니티
│   │   ├── models.py           # Post, Comment 모델
│   │   ├── service.py          # 게시글/댓글 로직
│   │   ├── router.py           # 커뮤니티 API
│   │   └── schemas.py          # 스키마
│   │
│   ├── admin/                  # ⚙️ 관리자
│   │   ├── models.py           # CrawlingSite, SourceSite 모델
│   │   ├── service.py          # 관리 로직
│   │   ├── router.py           # 관리 API
│   │   └── schemas.py          # 스키마
│   │
│   ├── aws/                    # ☁️ AWS S3 연동
│   │   ├── __init__.py         # S3 함수 export
│   │   ├── config.py           # AWS 설정
│   │   └── s3_utils.py         # S3 유틸
│   │
│   ├── db/                     # 🗂️ DB 모델 기본
│   │   └── base.py             # SQLAlchemy Base
│   │
│   └── database.py             # DB 세션 관리
│
├── tests/                      # ✅ 테스트
│   ├── auth/
│   ├── announcements/
│   └── ...
│
├── main.py                     # Uvicorn 진입점
├── pyproject.toml              # 프로젝트 설정
├── requirements.txt            # 의존성
├── logging.ini                 # 로깅 설정
├── alembic.ini                 # 마이그레이션 설정
└── README.md                   # 이 파일
```

---

## 🚀 설치 및 실행

### 사전 요구사항

- Python 3.12+
- PostgreSQL 13+
- Redis 6+
- Docker & Docker Compose (권장)

### 로컬 개발 환경 설정

#### 1. 저장소 클론

```bash
git clone https://github.com/your-org/moayo.git
cd moayo/backend
```

#### 2. 가상 환경 생성 및 활성화

```bash
python -m venv venv

# Linux/Mac
source venv/bin/activate

# Windows
venv\Scripts\activate
```

#### 3. 의존성 설치

```bash
pip install -r requirements.txt
```

#### 4. 환경 변수 설정

`.env` 파일을 생성하고 다음을 입력:

```bash
# PostgreSQL
POSTGRES_HOST=localhost
POSTGRES_PORT=5432
POSTGRES_NAME=moayo
POSTGRES_USER=moayo
POSTGRES_PASSWORD=your_password

# Redis
REDIS_URL=redis://localhost:6379/0

# JWT
SECRET_KEY=your-super-secret-key-change-this
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
REFRESH_TOKEN_EXPIRE_DAYS=7

# SMTP (이메일)
SMTP_HOST=smtp.gmail.com
SMTP_PORT=587
SMTP_USER=your-email@gmail.com
SMTP_PASSWORD=your-app-password
FROM_EMAIL=noreply@moayo.com

# AWS S3
AWS_ACCESS_KEY_ID=your_access_key
AWS_SECRET_ACCESS_KEY=your_secret_key
AWS_S3_BUCKET_NAME=moayo-images
AWS_REGION=ap-northeast-2

# API URLs
ANNOUNCEMENT_BASE_URL=http://localhost:3000/announcement
NOTIFICATION_PAGE_URL=http://localhost:3000/notifications
KEYWORD_SETTINGS_URL=http://localhost:3000/settings/keywords

# GPU 서버
GPU_SERVER_URL=http://gpu-server:8000

# 크롤링 설정
MAX_ITEMS_PER_OFFICE=20
KEYWORD_EMAIL_LOOKBACK_MINUTES=30

# 환경
ENVIRONMENT=development
```

#### 5. 데이터베이스 초기화

```bash
# 데이터베이스 생성
createdb -U moayo moayo

# 마이그레이션 실행 (선택사항)
alembic upgrade head
```

#### 6. 서버 실행

```bash
# 개발 환경 (핫 리로드 활성화)
uvicorn src.main:app --reload --host 0.0.0.0 --port 8000

# 프로덕션 환경
uvicorn src.main:app --workers 4 --host 0.0.0.0 --port 8000
```

### Docker Compose로 실행 (권장)

```bash
# 루트 디렉토리에서 실행
docker-compose up --build

# 백그라운드에서 실행
docker-compose up -d

# 로그 확인
docker-compose logs -f backend
```

---

## 📚 API 문서

### Swagger UI (상호작용형)

```
http://localhost:8000/api/docs
```

### ReDoc (정적)

```
http://localhost:8000/api/redoc
```

### OpenAPI 스키마

```
http://localhost:8000/api/openapi.json
```

### 주요 엔드포인트

#### 🔐 인증 (Auth)

| Method | Endpoint | 설명 |
|--------|----------|------|
| POST | `/api/auth/register` | 회원가입 |
| POST | `/api/auth/login` | 로그인 |
| POST | `/api/auth/refresh` | 토큰 갱신 |
| POST | `/api/auth/logout` | 로그아웃 |
| POST | `/api/auth/password/forgot` | 비밀번호 재설정 요청 |
| POST | `/api/auth/password/reset` | 비밀번호 재설정 |

#### 👤 사용자 (Users)

| Method | Endpoint | 설명 |
|--------|----------|------|
| GET | `/api/users/me` | 현재 사용자 정보 조회 |
| PATCH | `/api/users/me` | 프로필 수정 |
| DELETE | `/api/users/me` | 계정 삭제 |
| POST | `/api/users/me/profile-image` | 프로필 이미지 업로드 |
| DELETE | `/api/users/me/profile-image` | 프로필 이미지 삭제 |

#### 📰 공지사항 (Announcements)

| Method | Endpoint | 설명 |
|--------|----------|------|
| GET | `/api/announcements` | 공지사항 목록 조회 |
| GET | `/api/announcements/{id}` | 공지사항 상세 조회 |
| GET | `/api/announcements/search` | 공지사항 검색 |
| GET | `/api/announcements/filter` | 지역/키워드 필터 |

#### 🔑 키워드 (Keywords)

| Method | Endpoint | 설명 |
|--------|----------|------|
| GET | `/api/notifications/keywords` | 전체 키워드 목록 |
| GET | `/api/notifications/keywords/my` | 구독 중인 키워드 |
| POST | `/api/notifications/keywords/sync` | 키워드 구독 동기화 |
| GET | `/api/notifications` | 알림 목록 |
| POST | `/api/notifications/read` | 알림 읽음 처리 |

#### 🔖 북마크 (Bookmark)

| Method | Endpoint | 설명 |
|--------|----------|------|
| POST | `/api/bookmark` | 공지사항 북마크 |
| DELETE | `/api/bookmark/{id}` | 북마크 삭제 |
| GET | `/api/bookmark` | 북마크 목록 |

#### 💬 커뮤니티 (Community)

| Method | Endpoint | 설명 |
|--------|----------|------|
| GET | `/api/community/posts` | 게시글 목록 |
| POST | `/api/community/posts` | 게시글 작성 |
| GET | `/api/community/posts/{id}` | 게시글 상세 |
| POST | `/api/community/posts/{id}/comments` | 댓글 작성 |

#### 🕷️ 크롤링 (Crawling - 테스트)

| Method | Endpoint | 설명 |
|--------|----------|------|
| POST | `/api/crawling/test` | 크롤링 테스트 |
| POST | `/api/crawling/test/festival` | 축제 크롤링 테스트 |

---

## 🔍 핵심 기능 상세

### 1. 크롤링 → 분류 → 알림 흐름

```
┌─────────────────────────────────────────┐
│   크롤링 스케줄러 (APScheduler)
│   - 매일 00:00, 06:00, 12:00, 18:00
│   - 지역별 크롤링
└────────────┬────────────────────────────┘
             │
             ▼
┌─────────────────────────────────────────┐
│   ThreadPool 병렬 크롤링
│   - 100+ 공공 웹사이트 동시 처리
│   - BeautifulSoup + Selenium
│   - 상태: PENDING 저장
└────────────┬────────────────────────────┘
             │
             ▼
┌─────────────────────────────────────────┐
│   GPU 서버 배치 분류 (외부)
│   - 자연어 처리로 키워드 할당
│   - 상태: PENDING → PUBLISHED
└────────────┬────────────────────────────┘
             │
             ▼
┌─────────────────────────────────────────┐
│   알림 생성 (DB)
│   - 구독 키워드 매칭
│   - 지역 필터링
│   - status: pending
└────────────┬────────────────────────────┘
             │
             ▼
┌─────────────────────────────────────────┐
│   이메일 발송 (SMTP)
│   - 사용자별 다이제스트 생성
│   - HTML 템플릿 렌더링
│   - 배치 전송
└─────────────────────────────────────────┘
```

### 2. 사용자 인증 흐름

```
회원가입 → 이메일 인증 → 로그인
                        ↓
                  JWT 토큰 발급
                  (Access + Refresh)
                        ↓
                  API 요청 (Authorization)
                        ↓
                  토큰 만료 → Refresh
                        ↓
                   로그아웃 (토큰 블랙리스트)
```

### 3. 개인화 알림 시스템

```
사용자 프로필 설정:
- 구독 키워드: [공무원시험, 장학금, ...]
- 관심 지역: [서울특별시, 경기도]
- 이메일 수신: 동의 (email_opt_in=true)
     ↓
크롤링된 공지사항:
- 제목: "2025년 공무원시험 공고"
- 키워드: [공무원시험, 채용]
- 지역: [서울특별시, 강남구]
     ↓
매칭 로직:
- 키워드 매칭: ✓ (공무원시험 구독 사용자)
- 지역 매칭: ✓ (서울특별시 관심 사용자)
- 이메일 동의: ✓
     ↓
이메일 알림 발송!
```

### 4. 이메일 템플릿 구조

```html
┌─────────────────────────────────┐
│ MOAYO ALERT
│
│ 사용자님, 구독 키워드 새 소식
│ 있어요!
├─────────────────────────────────┤
│ [대표 공지]
│ #공무원시험
│ "2025년 공무원시험 공고"
│ 게시일: 2025-11-20
│ [자세히 보기]
│ 외 5건의 관련 공지...
├─────────────────────────────────┤
│ [키워드별 요약]
│ #공무원시험: 5건
│ #장학금: 3건
│ #공기관채용: 2건
│ 총 10건의 알림
├─────────────────────────────────┤
│ [전체 알림 확인]
└─────────────────────────────────┘
```

---

## ⚙️ 환경 설정

### 필수 환경 변수

#### 데이터베이스

```bash
POSTGRES_HOST=db              # PostgreSQL 호스트
POSTGRES_PORT=5432            # PostgreSQL 포트
POSTGRES_NAME=moayo           # DB명
POSTGRES_USER=moayo           # DB 사용자
POSTGRES_PASSWORD=password    # DB 비밀번호
REDIS_URL=redis://redis:6379  # Redis URL
```

#### JWT & 보안

```bash
SECRET_KEY=your-secret-key-here        # JWT 시크릿 (최소 32자)
ALGORITHM=HS256                        # 암호화 알고리즘
ACCESS_TOKEN_EXPIRE_MINUTES=30         # 액세스 토큰 만료시간
REFRESH_TOKEN_EXPIRE_DAYS=7            # 리프레시 토큰 만료시간
```

#### 이메일 설정

```bash
SMTP_HOST=smtp.gmail.com              # Gmail SMTP (또는 회사 메일 서버)
SMTP_PORT=587                          # TLS 포트
SMTP_USER=your-email@gmail.com        # 발송자 이메일
SMTP_PASSWORD=your-app-password       # 구글 앱 비밀번호
FROM_EMAIL=noreply@moayo.com          # 표시될 발송자 주소
```

#### AWS S3 설정

```bash
AWS_ACCESS_KEY_ID=your-access-key
AWS_SECRET_ACCESS_KEY=your-secret-key
AWS_S3_BUCKET_NAME=moayo-images
AWS_REGION=ap-northeast-2
```

#### 크롤링 설정

```bash
MAX_ITEMS_PER_OFFICE=20                     # 사이트당 크롤링 개수
KEYWORD_EMAIL_LOOKBACK_MINUTES=30           # 알림 조회 범위
CRAWLING_SCHEDULE_CONFIG=schedules.json     # 크롤링 스케줄 파일
```

#### GPU 서버

```bash
GPU_SERVER_URL=http://gpu-server:8000      # GPU 서버 주소
```

#### API URLs (프론트엔드 링크)

```bash
ANNOUNCEMENT_BASE_URL=http://localhost:3000/announcement
NOTIFICATION_PAGE_URL=http://localhost:3000/notifications
KEYWORD_SETTINGS_URL=http://localhost:3000/settings/keywords
```

---

## 🗄️ 데이터베이스 스키마

### 주요 테이블

#### Users (사용자)

```sql
id (PK)
email (UNIQUE)
username
password_hash
bio
location (관심 지역)
email_opt_in (이메일 수신 동의)
profile_image_id (FK → images)
created_at
updated_at
```

#### Announcements (공지사항)

```sql
id (PK)
title
content_text
summary
content_hash
origin_url (UNIQUE)
thumbnail_url
posted_at
start_at (시작일)
end_at (종료일)
status (PENDING/PUBLISHED/ARCHIVED)
announcement_type (NOTICE/FESTIVAL)
location (지역)
crawlsite_id (FK → crawling_sites)
view_count
created_at
updated_at
```

#### Keywords (키워드)

```sql
id (PK)
keyword (UNIQUE)
is_active
created_at
```

#### Subscriptions (구독)

```sql
user_id (FK) + keyword_id (FK) [복합 PK]
is_active
created_at
```

#### Notifications (알림)

```sql
id (PK)
user_id (FK)
announcement_id (FK)
keyword_id (FK)
status (pending/read)
created_at
sent_at
```

#### Bookmarks (북마크)

```sql
id (PK)
user_id (FK)
announcement_id (FK)
folder_name
created_at
```

#### CrawlJobs (크롤링 작업 로그)

```sql
id (PK)
crawling_site_id (FK)
started_at
ended_at
status (running/success/failed)
announcements_added
announcements_updated
error_message
```

---

## 🧪 테스트

### 테스트 실행

```bash
# 전체 테스트
pytest

# 특정 모듈 테스트
pytest tests/auth/
pytest tests/announcements/

# 커버리지 리포트
pytest --cov=src --cov-report=html
```

### 테스트 파일 구조

```
tests/
├── auth/
│   ├── test_register.py
│   ├── test_login.py
│   └── test_auth.py
├── announcements/
│   └── test_announcement_list.py
└── ...
```

---

## 📊 성능 최적화

### 데이터베이스

- **비동기 쿼리**: AsyncPG를 통한 논블로킹 DB 작업
- **인덱싱**: 주요 쿼리 필드에 인덱스 설정
- **배치 처리**: 대량 데이터 삽입/업데이트 최적화
- **캐싱**: Redis 활용 (JWT, 토큰)

### 크롤링

- **병렬 처리**: ThreadPoolExecutor (5개 워커)
- **요청 최적화**: HTTP 연결 풀링
- **스케줄 분산**: 시간대별 크롤링 스케줄

### 이메일

- **배치 발송**: 여러 알림을 하나의 이메일로
- **비동기 처리**: 논블로킹 이메일 발송
- **재시도 로직**: 실패한 이메일 재전송

---

## 🐛 디버깅 및 로깅

### 로그 레벨

```python
DEBUG   - 개발용 상세 정보
INFO    - 주요 이벤트 (크롤링 시작/완료, 이메일 발송 등)
WARNING - 경고 (누락된 규칙, 실패한 요청 등)
ERROR   - 오류 (DB 연결 실패, SMTP 오류 등)
```

### 로그 설정

```bash
# logging.ini 수정
[handler_console]
level=DEBUG

[handler_file]
filename=logs/moayo.log
```

### 주요 로그 위치

```
# 크롤링
[크롤링] 지역별 크롤링 시작: 서울
[크롤링] {사이트명} 크롤링 완료: 20개 항목 추출

# 이메일
[이메일] {이메일 주소}로 키워드 다이제스트 발송 완료

# GPU 분류
[GPU] {공지사항 ID} 키워드 분류 완료: keyword={키워드명}
```

---

## 🚢 배포

### Docker 배포

```bash
# 이미지 빌드
docker build -t moayo-backend .

# 컨테이너 실행
docker run -p 8000:8000 \
  --env-file .env \
  moayo-backend
```

### Docker Compose (전체 스택)

```bash
docker-compose up -d

# 로그 확인
docker-compose logs -f backend

# 종료
docker-compose down
```

### 프로덕션 체크리스트

- [ ] `DEBUG=False` 설정
- [ ] `SECRET_KEY` 변경
- [ ] `CORS` 원점 제한
- [ ] HTTPS 설정
- [ ] 데이터베이스 백업
- [ ] 모니터링 설정
- [ ] 로그 로테이션 구성

---

## 🤝 기여 가이드

### 코드 스타일

```python
# 함수 문서화
async def send_notification_email(
    user_id: int,
    announcement_id: int
) -> bool:
    """
    사용자에게 알림 이메일을 발송합니다.

    Args:
        user_id: 사용자 ID
        announcement_id: 공지사항 ID

    Returns:
        bool: 발송 성공 여부
    """
```

### 커밋 메시지 형식

```
[타입] 설명

feat: 새로운 기능 추가
fix: 버그 수정
refactor: 코드 리팩토링
docs: 문서 수정
test: 테스트 추가

예시:
feat: GPU 기반 키워드 분류 기능 추가
fix: 이메일 발송 실패 시 재시도 로직 추가
```

---

## 📝 라이선스

이 프로젝트는 SSAFY 13기 자율 프로젝트입니다.

---

**마지막 업데이트**: 2025-11-20
**버전**: 0.1.0
