# n8n 크롤링 룰 자동 생성 워크플로우 설계

## 개요

프론트엔드에서 "크롤링 룰 자동 생성" 버튼을 클릭하면, n8n 워크플로우가 실행되어 목록 페이지와 상세 페이지를 크롤링하고, AI API를 통해 크롤링 룰을 자동 생성합니다.

## 워크플로우 구조

```
1. Webhook (트리거)
   ↓
2. HTTP Request (목록 페이지 크롤링)
   ↓
3. HTML Parse (목록 항목 추출)
   ↓
4. Loop (각 항목 처리)
   ├─ HTTP Request (상세 페이지 크롤링)
   ├─ HTML Parse (상세 페이지 파싱)
   └─ 데이터 수집
   ↓
5. AI API 호출 (크롤링 룰 생성)
   ↓
6. HTTP Request (백엔드 콜백 - 룰 저장)
```

## 상세 설계

### 1. Webhook 노드 (트리거)

**설정:**
- **Method**: POST
- **Path**: `/webhook/generate-crawl-rule`
- **Response Mode**: Respond to Webhook

**입력 데이터:**
```json
{
  "crawling_site_id": 123,
  "list_url": "https://example.com/list",
  "max_items": 5,
  "site_name": "서울시청",
  "callback_url": "http://backend:8000/api/admin/crawl-rule/callback"
}
```

### 2. HTTP Request 노드 (목록 페이지 크롤링)

**설정:**
- **Method**: GET
- **URL**: `{{ $json.list_url }}`
- **Options**: 
  - Timeout: 30000ms
  - Follow Redirects: true

**출력**: HTML 응답

### 3. HTML Parse 노드 (목록 항목 추출)

**설정:**
- **Source**: `{{ $json.body }}`
- **Selector**: 목록 항목 선택자 (예: `div.item`, `tr`, `li`)
- **Fields**:
  - `title`: 제목 선택자
  - `url`: 링크 선택자
  - `date`: 날짜 선택자

**출력:**
```json
{
  "items": [
    {
      "title": "공지사항 제목",
      "url": "/detail/123",
      "date": "2024-01-01"
    }
  ]
}
```

### 4. Split In Batches 노드

**설정:**
- **Batch Size**: `{{ $json.max_items }}`
- **Options**: Limit to first N items

### 5. Loop 노드 (각 항목 처리)

#### 5-1. HTTP Request (상세 페이지 크롤링)

**설정:**
- **Method**: GET
- **URL**: `{{ $json.list_url }}{{ $json.url }}` (상대 URL 처리)
- **Options**: 
  - Timeout: 30000ms

#### 5-2. HTML Parse (상세 페이지 파싱)

**설정:**
- **Source**: `{{ $json.body }}`
- **Fields**:
  - `content`: 본문 선택자
  - `title`: 제목 선택자
  - `posted_at`: 작성일 선택자
  - `attachments`: 첨부파일 선택자
  - `images`: 이미지 선택자

**출력:**
```json
{
  "detail": {
    "title": "공지사항 제목",
    "content": "본문 내용",
    "posted_at": "2024-01-01",
    "attachments": [...],
    "images": [...]
  }
}
```

### 6. Aggregate 노드 (데이터 수집)

**설정:**
- **Aggregate**: All Items
- **Put Output in Field**: `crawled_data`

**출력:**
```json
{
  "crawled_data": {
    "list_page": {
      "html": "...",
      "items": [...]
    },
    "detail_pages": [
      {
        "html": "...",
        "data": {...}
      }
    ]
  }
}
```

### 7. AI API 호출 노드 (크롤링 룰 생성)

**설정:**
- **Service**: OpenAI / Claude / 기타 AI API
- **Model**: GPT-4 / Claude 3.5 Sonnet
- **Prompt**: 

```
다음 HTML 구조를 분석하여 크롤링 룰을 생성해주세요.

목록 페이지 HTML:
{{ $json.crawled_data.list_page.html }}

상세 페이지 HTML 샘플:
{{ $json.crawled_data.detail_pages[0].html }}

다음 JSON 스키마에 맞춰 크롤링 룰을 생성해주세요:
{
  "list_page": {
    "structure_type": "list|table|custom",
    "container_selector": "...",
    "item_selector": "...",
    "title": {
      "selector": "...",
      "attribute": "text|href|title"
    },
    "date": {
      "selector": "...",
      "attribute": "text|datetime"
    },
    "url": {
      "selector": "...",
      "attribute": "href",
      "is_absolute": false
    }
  },
  "detail_page": {
    "content_container": {
      "selectors": ["..."],
      "fallback_strategy": "largest_text|body|none"
    },
    "title": {
      "selector": "...",
      "attribute": "text"
    },
    "posted_at": {
      "selector": "...",
      "attribute": "text|datetime"
    },
    "content": {
      "selector": "...",
      "include_html": true
    },
    "attachments": {
      "link_selector": "...",
      "file_extensions": [".pdf", ".hwp"]
    },
    "images": {
      "selector": "img",
      "src_attribute": "src"
    }
  }
}

JSON만 응답해주세요.
```

**출력:**
```json
{
  "crawl_rule_json": {
    "list_page": {...},
    "detail_page": {...}
  }
}
```

### 8. HTTP Request 노드 (백엔드 콜백)

**설정:**
- **Method**: POST
- **URL**: `{{ $json.callback_url }}`
- **Body**:
```json
{
  "crawling_site_id": {{ $json.crawling_site_id }},
  "crawl_rule_json": {{ $json.crawl_rule_json }},
  "status": "success",
  "error_message": null
}
```

**에러 처리:**
- Try-Catch 노드로 감싸서 에러 발생 시:
```json
{
  "crawling_site_id": {{ $json.crawling_site_id }},
  "crawl_rule_json": null,
  "status": "failed",
  "error_message": "{{ $json.error.message }}"
}
```

## 환경 변수

n8n 워크플로우에서 사용할 환경 변수:

- `OPENAI_API_KEY` 또는 `ANTHROPIC_API_KEY`: AI API 키
- `BACKEND_BASE_URL`: 백엔드 기본 URL (기본값: `http://backend:8000`)

## 테스트 방법

1. n8n 워크플로우 생성 및 활성화
2. 프론트엔드에서 크롤링 사이트 상세 모달 열기
3. 크롤링 룰이 없는 항목에서 "자동 생성" 버튼 클릭
4. n8n 워크플로우 실행 확인
5. 생성된 크롤링 룰이 DB에 저장되었는지 확인

## 주의사항

1. **타임아웃**: 크롤링 작업은 시간이 걸릴 수 있으므로 충분한 타임아웃 설정 필요
2. **에러 처리**: 각 단계에서 에러가 발생할 수 있으므로 적절한 에러 처리 필요
3. **AI API 비용**: AI API 호출 시 비용이 발생할 수 있으므로 주의
4. **보안**: 콜백 URL은 내부 네트워크에서만 접근 가능하도록 설정 필요


