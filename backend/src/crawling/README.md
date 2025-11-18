# 크롤링 파이프라인 문서

## 전체 흐름도

```
┌─────────────────────────────────────────────────────────────────┐
│                    크롤링 파이프라인 시작                          │
│  (API: POST /api/crawling/test 또는 스케줄러)                    │
└─────────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│  [0단계] 규칙 동기화 (JSON 파일 → DB)                            │
│  (backend/src/crawling/rule_sync.py)                            │
│                                                                   │
│  ┌─────────────────────────────────────────────────────────┐   │
│  │ 1. JSON 규칙 파일 읽기                                    │   │
│  │    • crawl_rule_seoul_example.json                       │   │
│  │    • crawl_rule_gangnam_example.json                     │   │
│  │    • crawl_rule_seongdong_example.json                   │   │
│  │ 2. DB의 crawl_rule_json과 비교                           │   │
│  │ 3. 다르면 DB 업데이트                                      │   │
│  └─────────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│  [1단계] DB에서 크롤링 대상 사이트 조회                          │
│  (backend/src/crawling/service.py)                              │
│                                                                   │
│  ┌─────────────────────────────────────────────────────────┐   │
│  │ SELECT crawling_sites                                    │   │
│  │ WHERE is_active = true                                   │   │
│  │   AND crawl_rule_json IS NOT NULL                        │   │
│  │ JOIN source_sites                                         │   │
│  │                                                           │   │
│  │ 필터링:                                                   │   │
│  │ • office_names 지정 시 해당 사이트만                     │   │
│  │ • 규칙이 없는 사이트는 warnings에 추가                   │   │
│  └─────────────────────────────────────────────────────────┘   │
│                                                                   │
│  결과: sites_data 리스트                                          │
│  [                                                               │
│    {                                                             │
│      'name': '성동구청',                                         │
│      'base_url': 'https://...',                                 │
│      'crawl_rule_json': {...},                                  │
│      'crawling_site_id': 1,                                      │
│      'crawling_site_name': '성동구청 공지사항'                    │
│    },                                                            │
│    ...                                                           │
│  ]                                                               │
└─────────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│  [2단계] 각 사이트별 순차 처리 (개별 작업 생성)                   │
│  (backend/src/crawling/service.py)                              │
│                                                                   │
│  for site_info in sites_data:                                    │
│    ┌─────────────────────────────────────────────────────┐     │
│    │ [2-1] 작업 시작 (crawl_jobs 테이블)                  │     │
│    │ • CrawlJobLogger 생성 (crawling_site_id 지정)         │     │
│    │ • crawl_job 생성 (status='running')                   │     │
│    │ • crawl_logs에 시작 로그 기록                         │     │
│    └─────────────────────────────────────────────────────┘     │
│                              │                                   │
│                              ▼                                   │
│    ┌─────────────────────────────────────────────────────┐     │
│    │ [2-2] 단일 사이트 크롤링 실행                         │     │
│    │ (backend/src/crawling/service_single_site.py)        │     │
│    │                                                       │     │
│    │ ┌───────────────────────────────────────────────┐   │     │
│    │ │ [2-2-1] 목록 페이지 크롤링                     │   │     │
│    │ │ (content_extractor_with_rules.py)             │   │     │
│    │ │                                               │   │     │
│    │ │ 1. CrawlRuleParser 생성                        │   │     │
│    │ │ 2. 목록 페이지 요청 (requests)                 │   │     │
│    │ │ 3. JSON 규칙으로 항목 추출:                    │   │     │
│    │ │    • 제목 (title)                              │   │     │
│    │ │    • 날짜 (date)                               │   │     │
│    │ │    • URL (url)                                 │   │     │
│    │ │ 4. 사이트 내 중복 제거 (seen_urls)             │   │     │
│    │ │ 5. 페이지네이션 처리:                          │   │     │
│    │ │    • url_param: URL 파라미터 증가               │   │     │
│    │ │    • link: 다음 페이지 링크 추출                │   │     │
│    │ │    • javascript: JavaScript 함수 호출           │   │     │
│    │ │ 6. max_items_per_office 제한 적용             │   │     │
│    │ │                                               │   │     │
│    │ │ 출력: extracted_contents_{site_name}.json     │   │     │
│    │ └───────────────────────────────────────────────┘   │     │
│    │                              │                       │     │
│    │                              ▼                       │     │
│    │ ┌───────────────────────────────────────────────┐   │     │
│    │ │ [2-2-2] 상세 페이지 크롤링                     │   │     │
│    │ │ (main_content_extractor_with_rules.py)        │   │     │
│    │ │                                               │   │     │
│    │ │ 병렬 처리 (ThreadPoolExecutor):               │   │     │
│    │ │                                               │   │     │
│    │ │ 각 URL별로:                                   │   │     │
│    │ │ 1. 상세 페이지 요청                           │   │     │
│    │ │ 2. JSON 규칙으로 콘텐츠 추출:                  │   │     │
│    │ │    • 제목 (title)                              │   │     │
│    │ │    • 작성일 (posted_at)                       │   │     │
│    │ │    • 본문 텍스트 (text_content)                 │   │     │
│    │ │    • 본문 HTML (content)                       │   │     │
│    │ │    • 첨부파일 URL 목록 (attachments)            │   │     │
│    │ │    • 이미지 URL 목록 (images)                   │   │     │
│    │ │ 3. iframe 제거 (옵션)                          │   │     │
│    │ │ 4. 썸네일 URL 추출 (첫 번째 이미지)             │   │     │
│    │ │ 5. 요약 생성 (summary, 200자 제한)              │   │     │
│    │ │                                               │   │     │
│    │ │ 첨부파일 처리:                                 │   │     │
│    │ │ • 각 첨부파일을 S3에 직접 업로드                │   │     │
│    │ │ • s3_key 생성 및 중복 체크                      │   │     │
│    │ │ • 결과에 s3_key 포함                            │   │     │
│    │ │                                               │   │     │
│    │ │ 출력: extracted_contents_with_content_{site}  │   │     │
│    │ │       .json                                    │   │     │
│    │ └───────────────────────────────────────────────┘   │     │
│    └─────────────────────────────────────────────────────┘     │
│                              │                                   │
│                              ▼                                   │
│    ┌─────────────────────────────────────────────────────┐     │
│    │ [2-3] DB 저장 (auto_save_to_db=true인 경우)         │     │
│    │ (backend/src/crawling/db_service.py)               │     │
│    │                                                       │     │
│    │ ┌───────────────────────────────────────────────┐   │     │
│    │ │ 1. JSON 파일 읽기                              │   │     │
│    │ │ 2. 유효성 검사:                                 │   │     │
│    │ │    • extraction_status 확인                    │   │     │
│    │ │    • URL 존재 확인                              │   │     │
│    │ │    • JSON 내 중복 제거                          │   │     │
│    │ │                                               │   │     │
│    │ │ 3. DB 중복 체크 (정규화된 URL 기준):            │   │     │
│    │ │    • normalize_url_for_duplicate_check()       │   │     │
│    │ │      - pageIndex, pgno, fetchStart 등 제거     │   │     │
│    │ │    • DB의 모든 origin_url과 비교               │   │     │
│    │ │    • 정규화된 URL이 같으면 중복으로 처리        │   │     │
│    │ │                                               │   │     │
│    │ │ 4. Announcement 생성:                           │   │     │
│    │ │    • crawling_site_id 매칭                     │   │     │
│    │ │    • content_hash 생성 (MD5)                   │   │     │
│    │ │    • 날짜 파싱 (posted_at)                     │   │     │
│    │ │    • location_code 설정                        │   │     │
│    │ │                                               │   │     │
│    │ │ 5. Attachment 생성 (각 첨부파일별):            │   │     │
│    │ │    • file_url: 원본 URL                        │   │     │
│    │ │    • file_name: 파일명                         │   │     │
│    │ │    • file_type: 확장자 (pdf, hwp 등)           │   │     │
│    │ │    • local_path: s3_key (S3 경로)              │   │     │
│    │ │                                               │   │     │
│    │ │ 6. 트랜잭션 커밋                                │   │     │
│    │ └───────────────────────────────────────────────┘   │     │
│    │                                                       │     │
│    │ 통계 업데이트:                                         │     │
│    │ • announcements_added = saved_count                  │     │
│    │ • crawl_logs에 저장 결과 로그 기록                   │     │
│    └─────────────────────────────────────────────────────┘     │
│                              │                                   │
│                              ▼                                   │
│    ┌─────────────────────────────────────────────────────┐     │
│    │ [2-4] 작업 종료 (crawl_jobs 업데이트)                 │     │
│    │ • ended_at 설정                                       │     │
│    │ • status 업데이트 (success/failed)                     │     │
│    │ • announcements_added 업데이트                       │     │
│    │ • error_message 설정 (실패 시)                        │     │
│    │ • 커밋                                                │     │
│    └─────────────────────────────────────────────────────┘     │
│                                                                   │
│  다음 사이트 처리...                                              │
└─────────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│  [3단계] 전체 결과 집계                                           │
│                                                                   │
│  {                                                               │
│    "success": true,                                             │
│    "message": "총 3개 사이트 중 3개 성공, 0개 실패",              │
│    "total_sites": 3,                                            │
│    "success_sites": 3,                                           │
│    "failed_sites": 0,                                            │
│    "total_saved": 60,                                           │
│    "total_skipped": 10,                                         │
│    "sites": [                                                    │
│      {                                                           │
│        "site": "성동구청",                                       │
│        "result": {                                               │
│          "success": true,                                       │
│          "list_items": 20,                                      │
│          "detail_items": 20,                                    │
│          "db_save": {                                           │
│            "saved_count": 20,                                   │
│            "skipped_count": 0                                   │
│          }                                                       │
│        }                                                         │
│      },                                                          │
│      ...                                                         │
│    ],                                                            │
│    "warnings": [...],                                           │
│    "elapsed_time_seconds": 45.2,                               │
│    "elapsed_time_formatted": "45초"                             │
│  }                                                               │
└─────────────────────────────────────────────────────────────────┘
```

## 데이터 흐름

```
┌──────────────────┐
│  JSON 규칙 파일   │
│  (rules/*.json)   │
└────────┬─────────┘
         │ 규칙 동기화
         ▼
┌──────────────────┐
│  crawling_sites  │
│  (DB)            │
│  • crawl_rule_   │
│    json          │
│  • crawlsite_url │
└────────┬─────────┘
         │
         ▼
┌─────────────────────────────────────┐
│  CrawlRuleParser                     │
│  • list_page 규칙                    │
│  • detail_page 규칙                  │
│  • pagination 규칙                   │
└────────┬────────────────────────────┘
         │
         ▼
┌─────────────────────────────────────┐
│  목록 페이지 크롤링                   │
│  • 사이트 내 중복 제거 (seen_urls)   │
│  • 페이지네이션 처리                  │
│  → extracted_contents_{site}.json    │
└────────┬────────────────────────────┘
         │
         ▼
┌─────────────────────────────────────┐
│  상세 페이지 크롤링                   │
│  ┌──────────────────────────────┐   │
│  │ 첨부파일 → S3 업로드          │   │
│  │ • s3_key 생성                 │   │
│  │ • 중복 체크                   │   │
│  │ • 업로드                      │   │
│  └──────────────────────────────┘   │
│  → extracted_contents_with_content   │
│    _{site}.json                     │
└────────┬────────────────────────────┘
         │
         ▼
┌─────────────────────────────────────┐
│  DB 저장                             │
│  ┌──────────────────────────────┐   │
│  │ 중복 체크 (정규화된 URL)      │   │
│  │ • pageIndex 등 제거           │   │
│  │ • DB 전체와 비교              │   │
│  └──────────────────────────────┘   │
│  ┌──────────────────────────────┐   │
│  │ announcements                 │   │
│  │ • origin_url (정규화 전)      │   │
│  │ • title, content_text        │   │
│  │ • thumbnail_url              │   │
│  │ • crawling_site_id           │   │
│  └──────────────────────────────┘   │
│  ┌──────────────────────────────┐   │
│  │ attachments                   │   │
│  │ • file_url (원본 URL)        │   │
│  │ • file_name                  │   │
│  │ • file_type                  │   │
│  │ • local_path (s3_key)        │   │
│  └──────────────────────────────┘   │
└─────────────────────────────────────┘
         │
         ▼
┌─────────────────────────────────────┐
│  crawl_jobs & crawl_logs            │
│  • 각 사이트별 개별 작업 기록        │
│  • 통계 및 로그 저장                 │
└─────────────────────────────────────┘
```

## 주요 컴포넌트

### 1. API 엔드포인트

- **경로**: `POST /api/crawling/test`
- **파일**: `backend/src/crawling/router.py`
- **인증**: 불필요 (테스트용)

### 2. 크롤링 서비스

- **파일**: `backend/src/crawling/service.py`
- **함수**: `run_crawling_test()`
- **역할**: 전체 파이프라인 오케스트레이션

### 3. 규칙 동기화

- **파일**: `backend/src/crawling/rule_sync.py`
- **함수**: `sync_rules_from_json_to_db()`
- **역할**: JSON 규칙 파일과 DB 규칙 동기화

### 4. 작업 로깅

- **파일**: `backend/src/crawling/job_logger.py`
- **클래스**: `CrawlJobLogger`
- **역할**: `crawl_jobs`와 `crawl_logs` 테이블에 기록

### 5. 단일 사이트 크롤링

- **파일**: `backend/src/crawling/service_single_site.py`
- **함수**: `_run_single_site_crawling()`
- **역할**: 단일 사이트의 목록/상세 페이지 크롤링

### 6. 목록 페이지 크롤링

- **파일**: `backend/src/crawling/content_extractor_with_rules.py`
- **함수**: `extract_from_page_with_rule()`
- **역할**: JSON 규칙으로 목록 페이지에서 항목 추출

### 7. 상세 페이지 크롤링

- **파일**: `backend/src/crawling/main_content_extractor_with_rules.py`
- **함수**: `extract_content_with_rule()`, `upload_attachment_to_s3()`
- **역할**: 상세 페이지 콘텐츠 추출 및 첨부파일 S3 업로드

### 8. DB 저장 서비스

- **파일**: `backend/src/crawling/db_service.py`
- **함수**: `save_crawling_results_to_db()`, `normalize_url_for_duplicate_check()`
- **역할**: 크롤링 결과를 DB에 저장 (정규화된 URL로 중복 체크)

### 9. 크롤링 규칙 파서

- **파일**: `backend/src/crawling/crawl_rule_parser.py`
- **클래스**: `CrawlRuleParser`
- **역할**: JSON 규칙을 파싱하여 크롤링 로직 적용

## 처리 순서 및 중복 제거

### 1단계: 크롤링 중 중복 제거 (사이트 내)

- **위치**: `extract_from_page_with_rule()` 내부
- **방법**: `seen_urls = set()`로 같은 사이트의 페이지 간 중복 제거
- **범위**: 현재 크롤링 중인 사이트 내에서만

### 2단계: DB 저장 시 중복 제거 (전체 DB 대비)

- **위치**: `save_crawling_results_to_db()` 내부
- **방법**:
  1. `normalize_url_for_duplicate_check()`로 URL 정규화
     - `pageIndex`, `pgno`, `fetchStart` 등 페이지네이션 파라미터 제거
  2. DB의 모든 `origin_url`을 정규화하여 비교
  3. 정규화된 URL이 같으면 중복으로 처리
- **범위**: 전체 DB의 모든 공지사항과 비교

### 3단계: 순차 처리

```
사이트 1:
  크롤링 (사이트 내 중복 제거)
  → DB 저장 (DB 전체와 중복 체크)
  → 커밋 ✅

사이트 2:
  크롤링 (사이트 내 중복 제거)
  → DB 저장 (DB 전체와 중복 체크, 사이트 1 데이터 포함)
  → 커밋 ✅

사이트 3:
  ...
```

## 작업 로깅 시스템

### crawl_jobs 테이블

- **생성 시점**: 각 사이트 크롤링 시작 시
- **필드**:
  - `crawling_site_id`: 크롤링 대상 사이트 ID (각 사이트별로 개별 생성)
  - `started_at`: 작업 시작 시각
  - `ended_at`: 작업 종료 시각
  - `announcements_added`: 추가된 공지사항 수
  - `announcements_updated`: 업데이트된 공지사항 수
  - `status`: 작업 상태 (running, success, failed)
  - `error_message`: 오류 메시지 (실패 시)

### crawl_logs 테이블

- **생성 시점**: 크롤링 진행 중 주요 단계마다
- **필드**:
  - `crawl_job_id`: 크롤링 작업 ID (외래키)
  - `level`: 로그 레벨 (INFO, WARNING, ERROR, DEBUG)
  - `message`: 로그 메시지
  - `created_at`: 로그 생성 시각

## 동시 처리

### 크롤링과 API 요청

- **방식**: `run_in_executor(None, ...)` 사용
- **결과**: 별도 스레드 풀에서 실행되므로 메인 이벤트 루프를 블로킹하지 않음
- **효과**: 크롤링 중에도 다른 API 요청 처리 가능

## 파일 구조

```
backend/src/
├── crawling/                           # 크롤링 시스템
│   ├── service.py                      # 메인 서비스 (파이프라인 오케스트레이션)
│   ├── service_single_site.py          # 단일 사이트 크롤링
│   ├── router.py                       # API 라우터
│   ├── db_service.py                   # DB 저장 서비스 (중복 체크 포함)
│   ├── job_logger.py                   # 작업 로깅
│   ├── rule_sync.py                    # 규칙 동기화
│   ├── content_extractor_with_rules.py # 목록 페이지 크롤링
│   ├── main_content_extractor_with_rules.py # 상세 페이지 크롤링
│   ├── crawl_rule_parser.py            # 규칙 파서
│   ├── config.py                       # 설정
│   ├── models.py                       # crawl_jobs, crawl_logs 모델
│   ├── festival_crawler.py             # 축제 크롤러
│   ├── scheduler_service.py            # 스케줄러 서비스
│   ├── scheduler.py                    # 스케줄러
│   ├── schedules.json                  # 스케줄 설정
│   ├── rules/                          # JSON 규칙 파일
│   │   ├── crawl_rule_seoul_example.json
│   │   ├── crawl_rule_gangnam_example.json
│   │   └── crawl_rule_seongdong_example.json
│   └── data/                           # 크롤링 결과 (사이트별)
│       ├── extracted_contents_{site}.json
│       └── extracted_contents_with_content_{site}.json
│
└── admin/                              # 관리자 시스템
    ├── router.py                       # 관리자 API 라우터
    │   ├── /site                       # 사이트 관리
    │   ├── /crawl-rule/generate        # 크롤링 룰 자동 생성
    │   ├── /crawl-rule/callback        # n8n 콜백
    │   └── /crawl-logs                 # 크롤링 로그 조회
    ├── service.py                      # 관리자 서비스
    │   ├── trigger_n8n_crawl_rule_generation()  # n8n 워크플로우 트리거
    │   └── update_crawl_rule_from_n8n()         # 크롤링 룰 업데이트
    ├── config.py                       # 관리자 설정 (n8n 설정 포함)
    ├── schemas.py                      # 관리자 스키마
    ├── models.py                       # 관리자 모델
    └── dependencies.py                 # 의존성 (페이지네이션, 필터 등)

docs/
└── n8n_crawl_rule_workflow.md          # n8n 워크플로우 상세 문서
```

## 특징

1. **동적 규칙 시스템**: JSON 파일로 크롤링 규칙 관리, DB와 자동 동기화
2. **사이트별 개별 작업**: 각 사이트마다 `crawl_job` 생성 및 로깅
3. **순차 처리**: 사이트를 순차적으로 처리하여 중복 체크 정확성 보장
4. **정규화된 URL 중복 체크**: 페이지네이션 파라미터를 제거하여 같은 게시물 중복 방지
5. **S3 통합**: 첨부파일을 자동으로 S3에 업로드
6. **작업 추적**: `crawl_jobs`와 `crawl_logs`로 모든 크롤링 작업 기록
7. **동시 처리**: 크롤링 중에도 다른 API 요청 처리 가능
8. **에러 처리**: 각 단계별 에러 처리 및 로깅

## 환경 변수

```
# S3 업로드 설정
UPLOAD_ATTACHMENTS_TO_S3=true          # S3 업로드 활성화 (기본값: true)
SKIP_EXISTING_S3_FILES=true            # 중복 파일 건너뛰기 (기본값: true)

# AWS 설정
AWS_ACCESS_KEY_ID=...
AWS_SECRET_ACCESS_KEY=...
AWS_REGION=ap-northeast-2
S3_BUCKET_NAME=...
S3_BASE_URL=...                        # 선택사항
```

## 주요 변경사항 (최신)

1. ✅ **규칙 동기화**: 크롤링 시작 전 JSON → DB 자동 동기화
2. ✅ **사이트별 개별 작업**: 각 사이트마다 `crawl_job` 생성
3. ✅ **순차 처리**: 사이트를 순차적으로 처리하여 중복 체크 정확성 보장
4. ✅ **정규화된 URL 중복 체크**: `pageIndex` 등 파라미터 제거하여 중복 방지
5. ✅ **작업 로깅**: 모든 크롤링 작업을 `crawl_jobs`와 `crawl_logs`에 기록
6. ✅ **local_sites.csv 미사용**: 모든 사이트 정보는 DB에서 조회
7. ✅ **축제 크롤링 통합**: 전국 축제 데이터를 지역별로 크롤링하는 시스템 추가
8. ✅ **지역별 개별 작업**: 각 지역마다 개별 `crawl_job` 생성하여 로깅
9. ✅ **n8n 크롤링 룰 자동 생성**: 관리자 페이지에서 n8n 워크플로우를 통해 크롤링 룰 자동 생성 기능 추가

---

# n8n 크롤링 룰 자동 생성 시스템

## 개요

관리자 페이지에서 크롤링 룰을 수동으로 작성하는 대신, n8n 워크플로우를 통해 목록 페이지와 상세 페이지를 자동으로 분석하여 크롤링 룰을 생성하는 시스템입니다.

## 전체 흐름도

```
┌─────────────────────────────────────────────────────────────────┐
│  관리자 페이지에서 "크롤링 룰 자동 생성" 버튼 클릭                │
│  (frontend/src/pages/Admin/Crawling/index.tsx)                  │
└─────────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│  [1단계] API 호출: POST /api/admin/crawl-rule/generate          │
│  (backend/src/admin/router.py)                                  │
│                                                                   │
│  요청 데이터:                                                    │
│  {                                                               │
│    "crawling_site_id": 123,                                      │
│    "list_url": "https://example.com/list",                      │
│    "max_items": 5                                                │
│  }                                                               │
└─────────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│  [2단계] n8n 웹훅 호출                                           │
│  (backend/src/admin/service.py)                                 │
│                                                                   │
│  • config.N8N_WEBHOOK_URL로 POST 요청                           │
│  • 웹훅 페이로드:                                                │
│    {                                                             │
│      "crawling_site_id": 123,                                    │
│      "list_url": "https://example.com/list",                    │
│      "max_items": 5,                                             │
│      "site_name": "서울시청",                                    │
│      "callback_url": "https://k13s301.p.ssafy.io/api/admin/     │
│                      crawl-rule/callback"                        │
│    }                                                             │
│  • 응답: { "workflow_id": "abc123" }                            │
└─────────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│  [3단계] n8n 워크플로우 실행                                     │
│  (n8n 워크플로우)                                                │
│                                                                   │
│  1. 목록 페이지 크롤링 (HTTP Request)                           │
│  2. HTML 파싱 (목록 항목 추출)                                   │
│  3. 각 항목별 상세 페이지 크롤링 (Loop)                          │
│  4. HTML 파싱 (상세 페이지 데이터 추출)                          │
│  5. AI API 호출 (크롤링 룰 생성)                                 │
│  6. 백엔드 콜백 호출 (생성된 룰 전송)                            │
└─────────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│  [4단계] 콜백 API: POST /api/admin/crawl-rule/callback          │
│  (backend/src/admin/router.py)                                  │
│                                                                   │
│  요청 데이터:                                                    │
│  {                                                               │
│    "crawling_site_id": 123,                                      │
│    "crawl_rule_json": {                                          │
│      "list_page": {...},                                         │
│      "detail_page": {...},                                       │
│      "pagination": {...}                                         │
│    },                                                             │
│    "status": "success"                                           │
│  }                                                               │
└─────────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│  [5단계] DB 업데이트                                             │
│  (backend/src/admin/service.py)                                 │
│                                                                   │
│  • crawling_sites.crawl_rule_json 업데이트                      │
│  • 업데이트된 사이트 정보 반환                                   │
└─────────────────────────────────────────────────────────────────┘
```

## 주요 컴포넌트

### 1. 관리자 API 엔드포인트

#### 크롤링 룰 자동 생성

- **경로**: `POST /api/admin/crawl-rule/generate`
- **파일**: `backend/src/admin/router.py`
- **인증**: 관리자 전용
- **요청 스키마**: `GenerateCrawlRuleRequest`
  - `crawling_site_id` (int): 크롤링 대상 사이트 ID
  - `list_url` (str): 목록 페이지 URL
  - `max_items` (Optional[int]): 크롤링할 최대 항목 수 (기본값: 5, 최대: 20)
- **응답 스키마**: `GenerateCrawlRuleResponse`
  - `success` (bool): 성공 여부
  - `message` (str): 응답 메시지
  - `workflow_id` (Optional[str]): n8n 워크플로우 실행 ID

#### 크롤링 룰 업데이트 콜백

- **경로**: `POST /api/admin/crawl-rule/callback`
- **파일**: `backend/src/admin/router.py`
- **인증**: 불필요 (n8n에서만 호출, 내부 네트워크)
- **요청 스키마**: `UpdateCrawlRuleRequest`
  - `crawling_site_id` (int): 크롤링 대상 사이트 ID
  - `crawl_rule_json` (Dict): 생성된 크롤링 룰 JSON
  - `status` (str): 상태 (success/failed)
  - `error_message` (Optional[str]): 에러 메시지 (실패 시)

### 2. n8n 워크플로우 트리거 서비스

- **파일**: `backend/src/admin/service.py`
- **함수**: `trigger_n8n_crawl_rule_generation()`
- **역할**:
  - 크롤링 사이트 존재 확인
  - n8n 웹훅 호출
  - 워크플로우 트리거 결과 반환

### 3. 크롤링 룰 업데이트 서비스

- **파일**: `backend/src/admin/service.py`
- **함수**: `update_crawl_rule_from_n8n()`
- **역할**:
  - n8n에서 생성된 크롤링 룰을 DB에 저장
  - 크롤링 사이트의 `crawl_rule_json` 필드 업데이트

### 4. n8n 설정

- **파일**: `backend/src/admin/config.py`
- **환경 변수 우선순위**:
  - `N8N_WEBHOOK_URL`: 명시적 웹훅 URL (최우선)
  - `WEBHOOK_URL`: 기존 env 변수 활용 (그대로 사용)
  - `N8N_EDITOR_BASE_URL`: 기본 n8n URL (경로 추가)
  - 기본값: `http://n8n:5678/webhook/generate-crawl-rule` (개발 환경)
- **백엔드 기본 URL**:
  - `BACKEND_BASE_URL`: 명시적 백엔드 URL
  - `VITE_BASE_URL`: 기존 env 변수 활용
  - 기본값: `http://backend:8000` (개발 환경)

## n8n 워크플로우 구조

자세한 내용은 `docs/n8n_crawl_rule_workflow.md` 참조

### 주요 단계

1. **Webhook 트리거**: 백엔드에서 웹훅 호출 수신
2. **목록 페이지 크롤링**: HTTP Request로 목록 페이지 가져오기
3. **HTML 파싱**: 목록 항목 추출 (제목, URL, 날짜)
4. **상세 페이지 크롤링**: 각 항목별로 상세 페이지 크롤링 (Loop)
5. **HTML 파싱**: 상세 페이지 데이터 추출 (제목, 본문, 첨부파일 등)
6. **AI API 호출**: 수집한 데이터를 기반으로 크롤링 룰 생성
7. **백엔드 콜백**: 생성된 룰을 백엔드로 전송

## 환경 변수 설정

### 개발 환경

```env
# n8n 설정 (선택사항, 기본값 사용 가능)
N8N_WEBHOOK_URL=http://n8n:5678/webhook/generate-crawl-rule
BACKEND_BASE_URL=http://backend:8000
N8N_TIMEOUT_SECONDS=300
```

### 프로덕션 환경

```env
# 기존 env 변수 활용 (추가 설정 불필요)
WEBHOOK_URL=https://k13s301.p.ssafy.io/n8n/
VITE_BASE_URL=https://k13s301.p.ssafy.io

# 또는 명시적 설정
N8N_WEBHOOK_URL=https://k13s301.p.ssafy.io/n8n/webhook/generate-crawl-rule
BACKEND_BASE_URL=https://k13s301.p.ssafy.io
N8N_TIMEOUT_SECONDS=300
```

## 사용 방법

### 1. 관리자 페이지에서 사용

1. 관리자 페이지 → 크롤링 사이트 관리
2. 크롤링 룰을 생성할 사이트 선택
3. "크롤링 룰 자동 생성" 버튼 클릭
4. 목록 페이지 URL 입력
5. 최대 항목 수 설정 (기본값: 5)
6. 생성 버튼 클릭
7. n8n 워크플로우 실행 완료 대기
8. 생성된 크롤링 룰이 자동으로 DB에 저장됨

### 2. API 직접 호출

```bash
curl -X POST "https://k13s301.p.ssafy.io/api/admin/crawl-rule/generate" \
  -H "Authorization: Bearer {admin_token}" \
  -H "Content-Type: application/json" \
  -d '{
    "crawling_site_id": 123,
    "list_url": "https://example.com/list",
    "max_items": 5
  }'
```

## 특징

1. **자동화**: 수동으로 크롤링 룰을 작성할 필요 없음
2. **AI 기반**: AI API를 통해 최적의 크롤링 룰 생성
3. **비동기 처리**: n8n 워크플로우가 백그라운드에서 실행
4. **콜백 기반**: 생성 완료 시 자동으로 DB 업데이트
5. **에러 처리**: 워크플로우 실패 시 에러 메시지 기록
6. **환경 변수 활용**: 기존 env 변수를 그대로 활용하여 설정 간소화

## 제한사항

- 최대 항목 수: 20개 (너무 많은 항목은 처리 시간 증가)
- 타임아웃: 5분 (N8N_TIMEOUT_SECONDS)
- n8n 워크플로우가 정상적으로 설정되어 있어야 함
- AI API 키가 n8n 워크플로우에 설정되어 있어야 함

---

# 축제 크롤링 시스템

## 개요

축제 크롤링은 "대한민국 구석구석" 사이트의 API를 활용하여 전국 축제 정보를 수집하는 시스템입니다. NOTICE 크롤링과는 별도로 동작하며, API 기반으로 데이터를 수집합니다.

## 전체 흐름도

```
┌─────────────────────────────────────────────────────────────────┐
│                    축제 크롤링 시작                               │
│  (스케줄러: "축제" 패턴 또는 API: POST /api/crawling/test/festival)│
└─────────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│  [1단계] 지역별 crawling_site_id 매핑 조회                       │
│  (backend/src/crawling/scheduler_service.py)                    │
│                                                                   │
│  ┌─────────────────────────────────────────────────────────┐   │
│  │ SELECT source_sites.region_name, crawling_sites.id      │   │
│  │ FROM source_sites                                        │   │
│  │ JOIN crawling_sites ON crawling_sites.site_id =         │   │
│  │   source_sites.id                                        │   │
│  │ WHERE crawling_sites.category = 'FESTIVAL'              │   │
│  │   AND crawling_sites.is_active = true                   │   │
│  │                                                           │   │
│  │ 결과: {region_name: crawling_site_id} 딕셔너리           │   │
│  │ 예: {'서울특별시': 10, '부산광역시': 11, ...}            │   │
│  └─────────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│  [2단계] 지역별 API 호출 및 축제 목록 수집                       │
│  (backend/src/crawling/festival_crawler.py)                    │
│                                                                   │
│  for region_name, crawling_site_id in region_to_crawling_site:  │
│    ┌─────────────────────────────────────────────────────┐     │
│    │ [2-1] 지역별 크롤링 작업 시작                        │     │
│    │ • CrawlJobLogger 생성 (crawling_site_id 지정)         │     │
│    │ • crawl_job 생성 (status='running')                   │     │
│    │ • crawl_logs에 시작 로그 기록                         │     │
│    └─────────────────────────────────────────────────────┘     │
│                              │                                   │
│                              ▼                                   │
│    ┌─────────────────────────────────────────────────────┐     │
│    │ [2-2] 지역 코드 변환                                 │     │
│    │ • _get_region_code(region_name)                     │     │
│    │ • 예: '서울특별시' → '1'                            │     │
│    │ • 변환 실패 시 빈 문자열('') → 전체 검색             │     │
│    └─────────────────────────────────────────────────────┘     │
│                              │                                   │
│                              ▼                                   │
│    ┌─────────────────────────────────────────────────────┐     │
│    │ [2-3] API 호출 (FestivalCrawler.crawl_festivals)    │     │
│    │ • URL: https://korean.visitkorea.or.kr/kfes/        │     │
│    │        list/wntyFstvlList.do                        │     │
│    │ • 파라미터:                                          │     │
│    │   - searchType: 'A' (축제일순, 시간순)              │     │
│    │   - searchDate: '' (전체)                           │     │
│    │   - searchArea: region_code (지역 코드)             │     │
│    │   - max_pages: 1 (1페이지만)                        │     │
│    │ • 응답: 축제 목록 (JSON)                            │     │
│    └─────────────────────────────────────────────────────┘     │
│                              │                                   │
│                              ▼                                   │
│    ┌─────────────────────────────────────────────────────┐     │
│    │ [2-4] 각 축제의 상세 정보 크롤링                     │     │
│    │ (FestivalCrawler.crawl_festival_detail)             │     │
│    │                                                       │     │
│    │ for festival in festivals:                           │     │
│    │   • fstvlCntntsId 추출                               │     │
│    │   • 중복 체크 (festivals_dict에 이미 있는지)         │     │
│    │   • 상세 페이지 HTML 파싱                            │     │
│    │   • 목록 정보 + 상세 정보 병합                       │     │
│    │   • festivals_dict[fstvlCntntsId] =                 │     │
│    │     (merged_data, crawling_site_id)                 │     │
│    └─────────────────────────────────────────────────────┘     │
│                                                                   │
│  중복 제거: fstvlCntntsId를 키로 사용하여 동일 축제 중복 방지    │
│                                                                   │
│    ┌─────────────────────────────────────────────────────┐     │
│    │ [2-5] 지역별 크롤링 작업 완료                        │     │
│    │ • crawl_job.ended_at 설정                           │     │
│    │ • crawl_job.status = 'success'                      │     │
│    │ • 커밋                                              │     │
│    └─────────────────────────────────────────────────────┘     │
└─────────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│  [3단계] DB 저장 (지역별로 개별 작업 생성)                       │
│  (backend/src/crawling/scheduler_service.py)                    │
│                                                                   │
│  for crawling_site_id, festivals_list in festivals_by_region:   │
│    ┌─────────────────────────────────────────────────────┐     │
│    │ [3-1] 지역별 DB 저장 작업 시작                       │     │
│    │ • CrawlJobLogger 생성 (crawling_site_id 지정)         │     │
│    │ • crawl_job 생성 (status='running')                   │     │
│    │ • crawl_logs에 시작 로그 기록                         │     │
│    └─────────────────────────────────────────────────────┘     │
│                              │                                   │
│                              ▼                                   │
│    for festival_data in festivals_list:                         │
│      ┌───────────────────────────────────────────────────┐     │
│      │ [3-2] 중복 체크                                    │     │
│      │ • origin_url 기준으로 DB 조회                      │     │
│      │ • origin_url = f"https://korean.visitkorea.or.kr/ │     │
│      │   kfes/detail/fstvlDetail.do?                     │     │
│      │   fstvlCntntsId={fstvlCntntsId}"                  │     │
│      │ • 이미 존재하면 건너뛰기                           │     │
│      └───────────────────────────────────────────────────┘     │
│                                │                                 │
│                                ▼                                 │
│      ┌───────────────────────────────────────────────────┐     │
│      │ [3-3] Announcement 생성                            │     │
│    │ • crawlsite_id: crawling_site_id (지역별)           │     │
│    │ • origin_url: 상세 페이지 URL                       │     │
│    │ • title: 축제명                                      │     │
│    │ • content_text: HTML 본문                           │     │
│    │ • thumbnail_url: 썸네일 이미지 URL                  │     │
│    │ • start_at, end_at: 축제 기간                       │     │
│    │ • posted_at: 시작일 또는 현재 시간                  │     │
│    │ • status: 'PUBLISHED'                               │     │
│      └───────────────────────────────────────────────────┘     │
│                                │                                 │
│                                ▼                                 │
│      ┌───────────────────────────────────────────────────┐     │
│      │ [3-4] DB 트리거 자동 실행                          │     │
│      │ (postgres/01-init.sql)                            │     │
│      │                                                     │     │
│      │ trg_set_announcement_location_and_type:           │     │
│      │ • announcements.location ← source_sites.region_name│     │
│      │ • announcements.announcement_type ←               │     │
│      │   crawling_sites.category ('FESTIVAL')            │     │
│      └───────────────────────────────────────────────────┘     │
│                                                                   │
│    ┌─────────────────────────────────────────────────────┐     │
│    │ [3-5] 지역별 DB 저장 작업 완료                        │     │
│    │ • crawl_job.ended_at 설정                           │     │
│    │ • crawl_job.status = 'success'                      │     │
│    │ • crawl_job.announcements_added = region_saved      │     │
│    │ • crawl_logs에 저장 결과 로그 기록                   │     │
│    │ • 커밋                                              │     │
│    └─────────────────────────────────────────────────────┘     │
└─────────────────────────────────────────────────────────────────┘
```

## 주요 컴포넌트

### 1. 축제 크롤러

- **파일**: `backend/src/crawling/festival_crawler.py`
- **클래스**: `FestivalCrawler`
- **메서드**:
  - `crawl_festivals()`: API로 축제 목록 수집
  - `crawl_festival_detail()`: HTML 파싱으로 상세 정보 추출
- **특징**:
  - API 기반 목록 수집 (JSON 응답)
  - 고정된 HTML 선택자로 상세 정보 파싱
  - `crawl_rule_json` 미사용 (고정 파서)

### 2. 축제 크롤링 서비스

- **파일**: `backend/src/crawling/scheduler_service.py`
- **함수**: `crawl_all_festivals_integrated()`
- **역할**: 전체 축제 크롤링 파이프라인 오케스트레이션
- **주요 기능**:
  - 지역별 `crawling_site_id` 매핑 조회
  - 지역별 API 호출 및 중복 제거
  - DB 저장 및 트리거 활용

### 3. 스케줄러 통합

- **파일**: `backend/src/crawling/scheduler.py`, `schedules.json`
- **스케줄**: `{"region_pattern": "축제", "hour": 6, "minute": 0, "enabled": true}`
- **동작**: `crawl_by_region()`에서 "축제" 패턴 감지 시 `crawl_all_festivals_integrated()` 호출

### 4. 지역 코드 변환

- **함수**: `_get_region_code(region_name: str) -> str`
- **매핑**: 지역명 → API 지역 코드
  - 예: '서울특별시' → '1', '부산광역시' → '6', '제주특별자치도' → '39'
- **특징**: 변환 실패 시 빈 문자열 반환 (전체 검색)

### 5. 지역별 crawling_site_id 매핑

- **함수**: `_get_festival_crawling_sites_by_region()`
- **역할**: `source_sites.region_name` → `crawling_sites.id` 매핑 조회
- **조건**: `category = 'FESTIVAL'` AND `is_active = true`

## 데이터베이스 구조

### source_sites 테이블

각 지역별로 별도의 `source_site` 레코드가 필요합니다:

```sql
INSERT INTO source_sites (name, base_url, region_name, is_active)
VALUES
  ('대한민국 구석구석 서울', 'https://korean.visitkorea.or.kr', '서울특별시', true),
  ('대한민국 구석구석 부산', 'https://korean.visitkorea.or.kr', '부산광역시', true),
  ...
```

### crawling_sites 테이블

각 지역별로 `crawling_site` 레코드가 필요하며, `category = 'FESTIVAL'`로 설정:

```sql
INSERT INTO crawling_sites (site_id, crawlsite_url, crawlsite_name, category, crawl_rule_json, is_active)
SELECT
  ss.id,
  'https://korean.visitkorea.or.kr/kfes/list/wntyFstvlList.do',
  '대한민국 구석구석 서울 축제',
  'FESTIVAL',
  '{}'::jsonb,  -- 빈 JSON (규칙 미사용)
  true
FROM source_sites ss
WHERE ss.name = '대한민국 구석구석 서울';
```

### DB 트리거

`trg_set_announcement_location_and_type` 트리거가 자동으로:

- `announcements.location` ← `source_sites.region_name`
- `announcements.announcement_type` ← `crawling_sites.category` ('FESTIVAL')

## 중복 제거 전략

### 1단계: 크롤링 중 중복 제거

- **위치**: `crawl_all_festivals_integrated()` 내부
- **방법**: `festivals_dict` 딕셔너리 사용
  - 키: `fstvlCntntsId` (축제 고유 ID)
  - 값: `(festival_data, crawling_site_id)` 튜플
- **범위**: 모든 지역 크롤링 결과에서 중복 제거

### 2단계: DB 저장 시 중복 체크

- **위치**: `_save_festival_to_db()` 내부
- **방법**: `origin_url` 기준으로 DB 조회
  - `origin_url = f"https://korean.visitkorea.or.kr/kfes/detail/fstvlDetail.do?fstvlCntntsId={fstvlCntntsId}"`
  - 이미 존재하면 건너뛰기
- **범위**: 전체 DB의 모든 축제와 비교

## 작업 로깅

### crawl_jobs 테이블

- **생성 시점**: 각 지역별 크롤링 및 DB 저장 시작 시
- **특징**: 각 지역마다 2개의 작업 생성
  - 크롤링 작업: `crawling_site_id` = 해당 지역의 `crawling_site_id`
  - DB 저장 작업: `crawling_site_id` = 해당 지역의 `crawling_site_id`
- **필드**:
  - `crawling_site_id`: 지역별 `crawling_site_id` (NULL 아님)
  - `announcements_added`: 저장된 축제 수 (DB 저장 작업에만 기록)
  - `status`: 'success' 또는 'failed'

### crawl_logs 테이블

- **생성 시점**: 각 지역별 크롤링 및 DB 저장 진행 중 주요 단계마다
- **로그 예시** (지역별 크롤링 작업):
  - `크롤링 작업 시작 (job_id: 26)`
  - `[축제] 서울특별시 지역 크롤링 시작`
  - `[축제] 서울특별시 지역: 10개 축제 목록 수집`
  - `[축제] 서울특별시 지역 크롤링 완료: 10개 수집`
- **로그 예시** (지역별 DB 저장 작업):
  - `크롤링 작업 시작 (job_id: 27)`
  - `[축제] DB 저장 시작: 10개 축제`
  - `[축제] DB 저장 완료: 8개 저장, 2개 중복, 0개 오류`

## API 엔드포인트

### 테스트 엔드포인트

- **경로**: `POST /api/crawling/test/festival`
- **파일**: `backend/src/crawling/router.py`
- **인증**: 불필요 (테스트용)
- **응답**:

```json
{
  "success": true,
  "message": "축제 크롤링 완료: 120개 저장, 30개 중복, 0개 오류",
  "total_festivals": 150,
  "saved_count": 120,
  "skipped_count": 30,
  "error_count": 0,
  "elapsed_time": 45.2,
  "job_id": 123
}
```

## 스케줄러 설정

### schedules.json

```json
{
  "schedules": [
    {
      "region_pattern": "서울",
      "hour": 8,
      "minute": 55,
      "enabled": true
    },
    {
      "region_pattern": "제주",
      "hour": 13,
      "minute": 0,
      "enabled": true
    },
    {
      "region_pattern": "축제",
      "hour": 6,
      "minute": 0,
      "enabled": true
    }
  ]
}
```

### 스케줄러 동작

- `region_pattern = "축제"`인 경우 `crawl_all_festivals_integrated()` 호출
- NOTICE 크롤링과 완전히 분리된 흐름
- 매일 오전 6시에 자동 실행 (설정에 따라 변경 가능)

## NOTICE 크롤링과의 차이점

| 항목            | NOTICE 크롤링          | 축제 크롤링             |
| --------------- | ---------------------- | ----------------------- |
| **데이터 소스** | HTML 페이지            | API + HTML 상세 페이지  |
| **규칙 시스템** | `crawl_rule_json` 사용 | 고정 파서 (규칙 미사용) |
| **카테고리**    | `category = 'NOTICE'`  | `category = 'FESTIVAL'` |
| **지역 처리**   | 지역별 스케줄 분리     | 단일 스케줄로 전국 처리 |
| **중복 제거**   | URL 정규화             | `fstvlCntntsId` 기반    |
| **작업 로깅**   | 사이트별 개별 작업     | 단일 작업 (여러 지역)   |
| **스케줄 패턴** | 지역명 (예: "서울")    | "축제"                  |

## 파일 구조

```
backend/src/crawling/
├── festival_crawler.py          # 축제 크롤러 (API 호출, HTML 파싱)
├── scheduler_service.py         # 축제 크롤링 통합 함수
│   ├── crawl_all_festivals_integrated()
│   ├── _get_festival_crawling_sites_by_region()
│   ├── _get_region_code()
│   └── _save_festival_to_db()
├── job_logger.py                # 작업 로깅 (지역별 개별 작업 생성)
├── scheduler.py                 # 스케줄러 (축제 패턴 처리)
└── schedules.json               # 스케줄 설정 (축제 스케줄 포함)
```

## 특징

1. **API 기반 수집**: 목록은 API로 빠르게 수집
2. **지역별 분리 저장**: 각 지역의 `crawling_site_id`로 저장하여 트리거가 자동으로 `location` 설정
3. **중복 제거**: `fstvlCntntsId` 기반으로 크롤링 단계에서 중복 제거
4. **지역별 개별 작업**: 각 지역마다 크롤링 작업과 DB 저장 작업을 개별 `crawl_job`으로 생성
5. **스케줄러 통합**: 기존 스케줄러 시스템과 완전히 통합
6. **트리거 활용**: DB 트리거로 `location`과 `announcement_type` 자동 설정
7. **에러 처리**: 지역별, 축제별 에러 처리 및 로깅

## 환경 변수

축제 크롤링은 별도의 환경 변수가 필요하지 않으며, 기존 크롤링 시스템과 동일한 DB 연결을 사용합니다.
