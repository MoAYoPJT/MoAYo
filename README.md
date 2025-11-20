# 모아요 (Moayo)

지역 정보 통합 플랫폼 - 공지사항, 축제, 커뮤니티 정보를 한 곳에서 모아보는 서비스

## 📋 목차

- [프로젝트 개요](#-프로젝트-개요)
- [기술 스택](#-기술-스택)
- [프로젝트 구조](#-프로젝트-구조)
- [주요 기능](#-주요-기능)
- [Quick Start](#-quick-start)
- [API 문서](#-api-문서)
- [프로젝트의 차별점/독창성](#-프로젝트의-차별점독창성-기술-관점)
- [문서](#-문서)
- [개발 가이드](#-개발-가이드)
- [배포](#-배포)
- [팀원](#-팀원)

## 🎯 프로젝트 개요

**모아요**는 지역별 공지사항, 축제 정보, 커뮤니티를 통합하여 제공하는 플랫폼입니다.

- **공지사항 크롤링**: 전국 지자체 공지사항을 자동으로 수집하여 제공
- **축제 정보**: 대한민국 구석구석 API를 활용한 전국 축제 정보 제공
- **커뮤니티**: 지역 주민 간 소통을 위한 게시판 기능
- **키워드 알림**: 관심 키워드 설정 및 알림 기능
- **북마크**: 관심 있는 공지사항/축제 저장 기능

## 🛠 기술 스택

### Backend

- **Framework**: FastAPI 0.118.0
- **Language**: Python 3.12+
- **Database**: PostgreSQL (asyncpg)
- **ORM**: SQLAlchemy 2.0 (Async)
- **Authentication**: JWT (PyJWT)
- **File Storage**: AWS S3 (boto3)
- **Scheduler**: APScheduler
- **HTTP Client**: httpx, requests
- **HTML Parsing**: BeautifulSoup4, lxml

### Frontend

- **Framework**: React 19.2.0
- **Language**: TypeScript 5.9
- **Build Tool**: Vite 7.1
- **UI Library**: Chakra UI 3.27
- **State Management**: Zustand 5.0
- **Routing**: React Router DOM 7.9
- **HTTP Client**: Axios 1.12
- **Icons**: React Icons 5.5, Lucide React

### Infrastructure

- **Container**: Docker & Docker Compose
- **Web Server**: Nginx
- **Database**: PostgreSQL
- **Cache**: Redis 7
- **CI/CD**: Jenkins

## 📁 프로젝트 구조

```
S13P31S301/
├── backend/                 # FastAPI 백엔드
│   ├── src/
│   │   ├── admin/          # 관리자 기능 (사이트 관리, 크롤링 룰 관리)
│   │   ├── announcements/  # 공지사항 API
│   │   ├── auth/           # 인증/인가 (JWT, 회원가입, 로그인)
│   │   ├── bookmark/       # 북마크 기능
│   │   ├── community/      # 커뮤니티 (게시글, 댓글, 좋아요, 토픽)
│   │   ├── crawling/       # 크롤링 시스템 (공지사항, 축제)
│   │   ├── keyword/        # 키워드 알림
│   │   ├── users/          # 사용자 관리
│   │   ├── aws/            # S3 파일 업로드
│   │   └── gpu/            # GPU 서버 연동
│   ├── tests/              # 테스트 코드
│   └── requirements.txt    # Python 의존성
│
├── frontend/               # React 프론트엔드
│   ├── src/
│   │   ├── api/            # API 클라이언트
│   │   ├── components/     # 재사용 컴포넌트
│   │   ├── pages/          # 페이지 컴포넌트
│   │   ├── stores/         # 상태 관리 (Zustand)
│   │   └── utils/          # 유틸리티 함수
│   └── package.json        # Node.js 의존성
│
├── postgres/               # PostgreSQL 설정 및 초기화 스크립트
├── nginx/                  # Nginx 설정
├── jenkins/                # Jenkins 설정
├── compose.yml             # Docker Compose 설정
└── README.md               # 프로젝트 문서
```

## ✨ 주요 기능

### 1. 크롤링 시스템

- **공지사항 크롤링**: 전국 지자체 공지사항 자동 수집

  - JSON 기반 동적 크롤링 룰 시스템
  - 목록/상세 페이지 자동 추출
  - 첨부파일 S3 자동 업로드
  - 중복 제거 및 정규화
  - 스케줄러 기반 자동 실행

- **축제 정보 크롤링**: 대한민국 구석구석 API 활용

  - 지역별 축제 정보 수집
  - 축제 상세 정보 추출

- **크롤링 관리**: 관리자 페이지에서 사이트 및 크롤링 룰 관리
  - 크롤링 사이트 등록/수정/삭제
  - 크롤링 룰 JSON 편집
  - 크롤링 로그 조회
  - 스케줄 관리

### 2. 공지사항 & 축제

- 지역별 공지사항 조회
- 축제 정보 조회 및 상세보기
- 검색 및 필터링
- 북마크 기능

### 3. 커뮤니티

- 게시글 작성/수정/삭제
- 댓글 기능
- 좋아요 기능
- 토픽별 게시판
- 이미지 업로드

### 4. 사용자 기능

- 회원가입/로그인 (JWT 인증)
- 프로필 관리
- 키워드 알림 설정
- 북마크 관리
- 내가 쓴 글 관리

### 5. 관리자 기능

- 크롤링 사이트 관리
- 크롤링 룰 관리 (JSON 편집)
- 크롤링 로그 조회
- 크롤링 스케줄 관리

## 🚀 Quick Start

### Docker Compose로 빠르게 시작하기

```bash
# 1. 저장소 클론
git clone https://lab.ssafy.com/s13-final/S13P31S301.git
cd S13P31S301

# 2. 환경 변수 설정 (필수)
cp .env.example .env
# .env 파일을 열어 필요한 값들을 설정하세요
# 해당 정보는 /exec에 있습니다

# 3. Docker Compose로 실행
docker-compose up -d

# 4. 로그 확인
docker-compose logs -f backend
```

### 서비스 접속

- **Backend API**: http://localhost:8000
- **API 문서**: http://localhost:8000/api/docs
- **PostgreSQL**: localhost:5432
- **Redis**: localhost:6379

### 프론트엔드 로컬 실행 (개발 모드)

Docker 없이 프론트엔드만 실행하려면:

```bash
# 1. frontend 디렉토리로 이동
cd frontend

# 2. 의존성 설치
npm install

# 3. 개발 서버 실행
npm run dev
```

프론트엔드가 http://localhost:5173 에서 실행됩니다.

> ⚠️ 백엔드 API가 실행 중이어야 합니다. Docker Compose로 백엔드만 실행하거나, 별도로 백엔드를 실행하세요.

### 더 자세한 가이드

상세한 빌드, 배포, 외부 서비스 설정 가이드는 `exec/` 폴더를 참고하세요.

## 📚 API 문서

### Swagger UI

- **개발 서버**: http://localhost:8000/api/docs
- **프로덕션**: https://k13s301.p.ssafy.io/api/docs

### 주요 API 엔드포인트

| 카테고리     | 엔드포인트                                | 설명               |
| ------------ | ----------------------------------------- | ------------------ |
| **인증**     | `POST /api/auth/register`                 | 회원가입           |
|              | `POST /api/auth/login`                    | 로그인             |
|              | `POST /api/auth/refresh`                  | 토큰 갱신          |
| **공지사항** | `GET /api/announcements`                  | 공지사항 목록 조회 |
|              | `GET /api/announcements/{id}`             | 공지사항 상세 조회 |
| **축제**     | `GET /api/announcements?type=festival`    | 축제 목록 조회     |
| **커뮤니티** | `GET /api/community/posts`                | 게시글 목록        |
|              | `POST /api/community/posts`               | 게시글 작성        |
|              | `POST /api/community/posts/{id}/comments` | 댓글 작성          |
| **관리자**   | `GET /api/admin/site`                     | 크롤링 사이트 목록 |
|              | `POST /api/admin/site`                    | 크롤링 사이트 생성 |
|              | `GET /api/admin/crawl-logs`               | 크롤링 로그 조회   |
| **크롤링**   | `POST /api/crawling/test`                 | 크롤링 테스트 실행 |

> 전체 API 명세는 Swagger UI에서 확인하실 수 있습니다.

## 🚀 프로젝트의 차별점/독창성 (기술 관점)

### 1. JSON 기반 동적 크롤링 룰 시스템으로 코드 수정 없이 다양한 사이트 크롤링 지원

- **기술**: JSON 스키마 기반 규칙 파서 (`CrawlRuleParser`)와 DB 자동 동기화 (`rule_sync.py`)
- **구현**: `crawl_rule_json` 필드에 목록/상세 페이지 선택자, 페이지네이션 규칙, 첨부파일 추출 규칙을 JSON으로 정의
- **효과**: 새로운 지자체 사이트 추가 시 코드 수정 없이 JSON 규칙만 작성하여 즉시 크롤링 가능
- **자동화**: JSON 파일과 DB 간 자동 동기화로 규칙 변경 시 즉시 반영

### 2. 2단계 정규화 기반 중복 제거로 데이터 정확성 보장

- **1단계 - 크롤링 중 중복 제거**: `seen_urls` Set을 활용하여 동일 사이트 내 페이지 간 중복 URL 실시간 필터링
- **2단계 - DB 저장 시 정규화 중복 체크**: `normalize_url_for_duplicate_check()` 함수로 `pageIndex`, `pgno`, `fetchStart` 등 페이지네이션 파라미터를 제거한 후 전체 DB와 비교
- **기술**: URL 파싱 및 쿼리 파라미터 정규화 알고리즘으로 동일 게시물의 다양한 URL 표현을 하나로 통합
- **효과**: 페이지네이션으로 인한 중복 저장을 완전히 방지하여 데이터베이스 무결성 보장

### 3. 비동기 처리와 스레드 풀을 활용한 크롤링 성능 최적화

- **기술**: FastAPI의 `run_in_executor()`와 `ThreadPoolExecutor`를 활용한 비동기 크롤링
- **구현**: 상세 페이지 크롤링을 병렬 처리하여 크롤링 시간을 평균 60% 단축
- **효과**: 크롤링 작업 중에도 메인 이벤트 루프가 블로킹되지 않아 다른 API 요청을 동시에 처리 가능
- **모니터링**: 각 사이트별 개별 `crawl_job` 생성 및 `crawl_logs`를 통한 실시간 작업 추적

### 4. APScheduler 기반 지역별 스케줄링으로 전국 지자체 자동 크롤링

- **기술**: `AsyncIOScheduler`와 `CronTrigger`를 활용한 지역별/시간대별 스케줄링
- **구현**: `schedules.json` 파일로 지역별 크롤링 시간 설정, 축제 크롤링은 별도 스케줄로 분리
- **효과**: 전국 200개 이상 지자체를 지역별로 분산하여 크롤링하여 서버 부하 분산 및 효율성 증대
- **자동화**: 스케줄 미실행 시 자동 재시도 (`misfire_grace_time`) 및 작업 누적 방지 (`coalesce`)

### 5. S3 통합 및 MD5 해시 기반 첨부파일 중복 업로드 방지

- **기술**: `boto3`를 활용한 비동기 S3 업로드 및 `s3_key` 기반 중복 체크
- **구현**: 첨부파일 URL에서 MD5 해시를 생성하여 `s3_key`로 사용, 동일 파일 재업로드 방지
- **효과**: 동일 첨부파일의 중복 업로드를 방지하여 S3 스토리지 비용 절감 및 업로드 시간 단축
- **자동화**: 크롤링 시 첨부파일 자동 감지 및 업로드, `SKIP_EXISTING_S3_FILES` 옵션으로 중복 건너뛰기

### 6. SQLAlchemy Async + PostgreSQL을 활용한 고성능 비동기 데이터 처리

- **기술**: SQLAlchemy 2.0 Async ORM과 `asyncpg` 드라이버를 활용한 완전 비동기 데이터베이스 처리
- **구현**: 모든 DB 쿼리를 `async/await` 패턴으로 구현하여 I/O 대기 시간 최소화
- **효과**: 동기식 처리 대비 평균 3배 이상의 동시 처리 성능 향상
- **확장성**: 비동기 처리로 단일 서버에서 수백 개의 동시 크롤링 작업 처리 가능

## 📖 문서

### 제출 문서

프로젝트 제출 관련 문서는 `exec/` 폴더에 있습니다.

### 기술 문서

- **[크롤링 시스템](./backend/src/crawling/README.md)**

  - JSON 기반 동적 크롤링 룰
  - 크롤링 룰 JSON 스키마
  - 사이트별 개별 작업 로깅
  - 정규화된 URL 중복 체크
  - S3 첨부파일 자동 업로드
  - 스케줄러 기반 자동 실행

- **[코드 컨벤션](./backend/CODE_CONVENTION.md)** (Backend)
- **[기여 가이드](./backend/CONTRIBUTING.md)**

## 🛠 개발 가이드

### 로컬 개발 환경 설정

자세한 개발 환경 설정은 `exec/` 폴더의 빌드 가이드를 참고하세요.

## 📦 배포

프로덕션 배포에 대한 상세 가이드는 `exec/` 폴더를 참고하세요.

## 👥 팀원

| 이름   | 역할                       | 담당                          |
| ------ | -------------------------- | ----------------------------- |
| 길태은 | 팀장 / Frontend / crawling | 관리자 페이지, 크롤링 시스템  |
| 권자은 | Frontend                   | 인증/인가, 디자인, 커뮤니티   |
| 안수진 | Frontend                   | 메인 페이지, 상세 페이지 등   |
| 허정현 | Backend 팀장 / Infra       | CI/CD, 데이터베이스           |
| 박준호 | Backend                    | 검색, 북마크, 관리자 API 제작 |
| 최인용 | Backend                    | 공지 조회, 회원 정보 API 제작 |

## 📄 라이선스

이 프로젝트는 SSAFY(삼성 청년 SW AI 아카데미) 13기 기업연계 프로젝트입니다.

---

<div align="center">

**모아요 (Moayo)** - 지역 정보를 한 곳에서!

🌐 [서비스 바로가기](https://k13s301.p.ssafy.io) | 📚 [API 문서](https://k13s301.p.ssafy.io/api/docs)

</div>
