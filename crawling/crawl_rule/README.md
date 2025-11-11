# 크롤링 규칙 JSON 구조 가이드

## 📋 목차

1. [개요](#개요)
2. [JSON 구조](#json-구조)
3. [목록 페이지 규칙 (list_page)](#목록-페이지-규칙-list_page)
4. [상세 페이지 규칙 (detail_page)](#상세-페이지-규칙-detail_page)
5. [사이트별 특수 처리 (site_specific)](#사이트별-특수-처리-site_specific)
6. [사용 예시](#사용-예시)
7. [작성 가이드](#작성-가이드)

---

## 개요

크롤링 규칙 JSON은 각 사이트의 HTML 구조에 맞춰 크롤링 방법을 정의하는 설정 파일입니다. 하드코딩된 if문 대신 JSON 규칙을 사용하여 모든 사이트를 동일한 로직으로 처리할 수 있습니다.

### 기본 구조

```json
{
  "list_page": { ... },      // 목록 페이지 크롤링 규칙
  "detail_page": { ... },    // 상세 페이지 크롤링 규칙
  "site_specific": { ... }   // 사이트별 특수 처리 (선택)
}
```

---

## JSON 구조

### 전체 구조도

```
crawl_rule_json
├── list_page              # 목록 페이지 규칙
│   ├── structure_type     # 구조 타입 (table/list/custom)
│   ├── container_selector # 목록 컨테이너 선택자
│   ├── item_selector     # 각 항목 선택자
│   ├── title             # 제목 추출 규칙
│   ├── date              # 날짜 추출 규칙
│   ├── url               # 링크 URL 추출 규칙
│   ├── pagination        # 페이지네이션 규칙 (JavaScript 함수 지원)
│   └── special_handling  # 특수 처리
├── detail_page            # 상세 페이지 규칙
│   ├── content_container # 본문 컨테이너 선택자
│   ├── title             # 제목 추출 규칙
│   ├── posted_at         # 작성일 추출 규칙
│   ├── content           # 본문 추출 규칙
│   ├── attachments       # 첨부파일 추출 규칙
│   ├── images            # 이미지 추출 규칙 (키워드 필터링 지원)
│   └── special_handling  # 특수 처리
└── site_specific          # 사이트별 특수 처리 (선택)
    ├── office_name_patterns
    ├── url_patterns
    └── overrides
```

---

## 목록 페이지 규칙 (list_page)

목록 페이지에서 공지사항 목록을 추출하는 규칙을 정의합니다.

### 1. 구조 타입 (structure_type)

**값:**
- `"table"`: HTML 테이블 구조 (`<table>`, `<tr>`, `<td>`)
- `"list"`: 리스트 구조 (`<div>`, `<ul>`, `<li>` 등)
- `"custom"`: 커스텀 구조 (특수 처리 필요)

**예시:**
```json
"structure_type": "table"  // 테이블 구조
```

### 2. 컨테이너 및 항목 선택자

```json
{
  "container_selector": "table",      // 목록 전체 컨테이너
  "item_selector": "tbody tr"         // 각 항목(row)
}
```

**예시:**
- 테이블: `"container_selector": "table"`, `"item_selector": "tbody tr"`
- 리스트: `"container_selector": "div.news-lst"`, `"item_selector": "div.item"`

### 3. 제목 추출 (title)

```json
{
  "title": {
    "selector": "td:nth-child(2) a",  // CSS 선택자
    "td_index": 1,                     // 테이블일 때 td 인덱스 (0부터 시작)
    "attribute": "text",               // 추출할 속성 (text/href/title)
    "clean_patterns": ["NEW", "N", "신규"]  // 제거할 패턴 (정규식)
  }
}
```

**속성 설명:**
- `selector`: CSS 선택자로 요소 찾기
- `td_index`: 테이블 구조일 때 td 인덱스 (예: `td[1]`이면 `1`, 마지막이면 `-1`)
- `attribute`: `"text"` (텍스트), `"href"` (링크), `"title"` (title 속성)
- `clean_patterns`: 제목에서 제거할 문자열 패턴 배열

### 4. 날짜 추출 (date)

```json
{
  "date": {
    "selector": "td:nth-child(3)",
    "td_index": 2,
    "attribute": "text",
    "format": "YYYY.MM.DD",           // 날짜 형식 (선택)
    "extract_pattern": "(\\d{4}\\.\\d{2}\\.\\d{2})",  // 정규식 패턴 (선택)
    "remove_tags": ["i", "span"]      // 제거할 태그
  }
}
```

### 5. URL 추출 (url)

```json
{
  "url": {
    "selector": "td:nth-child(2) a",
    "td_index": 1,
    "attribute": "href",
    "is_absolute": false  // false면 상대 경로를 절대 경로로 변환
  }
}
```

### 6. 페이지네이션 (pagination)

#### URL 파라미터 방식

```json
{
  "pagination": {
    "type": "url_param",
    "param_name": "fetchStart",  // ?fetchStart=2 형태
    "max_pages": 5               // 최대 페이지 수 (기본값: 5)
  }
}
```

#### JavaScript 함수 방식 (강남구청 등)

```json
{
  "pagination": {
    "type": "javascript",
    "javascript_functions": {
      "selectPage_func": {
        "pattern": "selectPage_func\\((\\d+)\\)",
        "param_name": "page",
        "next_button_selector": "ul.pagination a i.fa-angle-right",
        "onclick_selector": "ul.pagination a[onclick*='selectPage_func']"
      }
    },
    "max_pages": 5
  }
}
```

**JavaScript 함수 지원:**
- `fnPagingMove(페이지번호)`: 서울시청 등에서 사용
- `selectPage_func(페이지번호)`: 강남구청에서 사용
- `fnPreNxtPageMove('next')`: 다음 페이지로 이동

**예시:**
```json
{
  "pagination": {
    "type": "url_param",
    "param_name": "fetchStart",
    "max_pages": 5,
    "javascript_functions": {
      "fnPagingMove": {
        "pattern": "fnPagingMove\\((\\d+)\\)",
        "param_name": "fetchStart"
      },
      "selectPage_func": {
        "pattern": "selectPage_func\\((\\d+)\\)",
        "param_name": "page"
      },
      "fnPreNxtPageMove": {
        "pattern": "fnPreNxtPageMove\\('next'\\)",
        "param_name": "fetchStart",
        "increment": true
      }
    }
  }
}
```

#### 다음 링크 방식

```json
{
  "pagination": {
    "type": "link",
    "next_link_selector": ".pagination a.next",
    "max_pages": null
  }
}
```

### 7. 특수 처리 (special_handling)

```json
{
  "special_handling": {
    "skip_rows": 0,           // 건너뛸 행 수 (헤더 등)
    "min_td_count": 3,       // 최소 td 개수 (이보다 적으면 건너뛰기)
    "custom_extractor": "extract_seoul_list"  // 커스텀 추출 함수 이름
  }
}
```

---

## 상세 페이지 규칙 (detail_page)

상세 페이지에서 본문, 첨부파일 등을 추출하는 규칙을 정의합니다.

### 1. 본문 컨테이너 (content_container)

```json
{
  "content_container": {
    "selectors": [
      "#post_content",        // 1순위: 서울시청 WordPress 본문
      "#view_ct",             // 2순위: 서울시청 본문 컨테이너
      ".ntt_cn_container",   // 3순위: 성동구청 본문 컨테이너
      "article",               // 4순위
      ".content"               // 5순위
    ],
    "fallback_strategy": "largest_text"  // 모두 실패 시: largest_text/body/none
  }
}
```

### 2. 제목 추출 (title)

```json
{
  "title": {
    "selector": "h1, .title, #post_title",
    "attribute": "text",
    "required": true  // 필수 여부
  }
}
```

### 3. 작성일 추출 (posted_at)

```json
{
  "posted_at": {
    "selector": ".date, .posted-date, time",
    "attribute": "text",  // text/datetime/data-date
    "format": "YYYY.MM.DD",
    "extract_pattern": "(\\d{4}\\.\\d{2}\\.\\d{2})",
    "required": false
  }
}
```

### 4. 본문 추출 (content)

```json
{
  "content": {
    "selector": ".ntt_cn_container",
    "include_html": true,  // HTML 태그 포함 여부
    "exclude_selectors": [".metadata", ".attachment"],  // 제외할 요소
    "clean_patterns": []  // 제거할 텍스트 패턴 (정규식)
  }
}
```

### 5. 첨부파일 추출 (attachments)

```json
{
  "attachments": {
    "container_selector": "table",  // 첨부파일 컨테이너 (선택)
    "link_selector": "a.download, a[href*='download']",
    "filename_selector": "span:last-child",  // 파일명 선택자
    "exclude_selectors": [
      "a[href*='preview']",  // 미리보기 링크 제외
      "a.zoom",              // 확대보기 링크 제외
      "a[title='새창']"      // 새창 링크 제외
    ],
    "file_extensions": [".pdf", ".hwp", ".doc", ".docx"],
    "is_image": {
      "selector": "img",
      "extensions": [".jpg", ".jpeg", ".png", ".gif"]
    }
  }
}
```

### 6. 이미지 추출 (images)

```json
{
  "images": {
    "selector": "img",
    "src_attribute": "src",  // src/data-src/data-original
    "exclude_selectors": [
      ".icon",
      ".logo",
      "img[alt*='내 손안에 서울']",  // 서울시청 관련 콘텐츠 이미지 제외
      "img[alt*='관련 콘텐츠']"
    ],
    "skip_keywords": [       // alt 텍스트나 src에 포함된 경우 제외
      "내 손안에 서울",
      "관련 콘텐츠",
      "보러가기",
      "icon-link",
      "ico/icon-link"
    ]
  }
}
```

**속성 설명:**
- `selector`: 이미지 선택자
- `src_attribute`: 이미지 URL 속성 (`src`, `data-src`, `data-original`)
- `exclude_selectors`: 제외할 이미지 선택자
- `skip_keywords`: alt 텍스트나 src URL에 포함된 키워드 (포함되면 제외)

### 7. 특수 처리 (special_handling)

```json
{
  "special_handling": {
    "use_selenium": false,      // Selenium 사용 여부 (JavaScript 렌더링)
    "wait_selector": ".content", // Selenium 대기 선택자
    "wait_time": 2,             // 대기 시간 (초)
    "remove_iframes": true,     // iframe 태그 제거 여부
    "custom_extractor": "extract_custom"  // 커스텀 추출 함수
  }
}
```

---

## 사이트별 특수 처리 (site_specific)

특정 사이트에만 적용되는 오버라이드 규칙입니다.

```json
{
  "site_specific": {
    "office_name_patterns": ["성동구청", "강남구청"],
    "url_patterns": ["sd.go.kr", "selectTnOnlineRceptListU"],
    "overrides": {
      "list_page": {
        "title": {
          "td_index": 1
        },
        "date": {
          "td_index": -1  // 마지막 td
        }
      },
      "detail_page": {
        "content": {
          "selector": ".custom-content"
        }
      }
    }
  }
}
```

---

## 사용 예시

### 예시 1: 테이블 구조 (성동구청)

```json
{
  "list_page": {
    "structure_type": "table",
    "container_selector": "table",
    "item_selector": "tbody tr",
    "title": {
      "selector": "td:nth-child(2) a",
      "td_index": 1,
      "attribute": "text",
      "clean_patterns": ["NEW", "N", "신규"]
    },
    "date": {
      "selector": "td:nth-child(3)",
      "td_index": 2,
      "attribute": "text",
      "remove_tags": ["i", "span"]
    },
    "url": {
      "selector": "td:nth-child(2) a",
      "td_index": 1,
      "attribute": "href",
      "is_absolute": false
    },
    "pagination": {
      "type": "url_param",
      "param_name": "fetchStart",
      "max_pages": 5,
      "javascript_functions": {
        "fnPagingMove": {
          "pattern": "fnPagingMove\\((\\d+)\\)",
          "param_name": "fetchStart"
        }
      }
    }
  }
}
```

**HTML 구조:**
```html
<table>
  <tbody>
    <tr>
      <td>번호</td>
      <td><a href="/detail/123">제목 NEW</a></td>
      <td><i></i>2025.11.07</td>
    </tr>
  </tbody>
</table>
```

### 예시 2: 리스트 구조 (서울시청)

```json
{
  "list_page": {
    "structure_type": "list",
    "container_selector": "div.news-lst",
    "item_selector": "div.item",
    "title": {
      "selector": "em.subject",
      "attribute": "text",
      "clean_patterns": ["NEW", "N"]
    },
    "date": {
      "selector": "em.date",
      "attribute": "text",
      "remove_tags": ["i"]
    },
    "url": {
      "selector": "a",
      "attribute": "href",
      "is_absolute": false
    },
    "pagination": {
      "type": "url_param",
      "param_name": "fetchStart",
      "max_pages": 5,
      "javascript_functions": {
        "fnPagingMove": {
          "pattern": "fnPagingMove\\((\\d+)\\)",
          "param_name": "fetchStart"
        },
        "fnPreNxtPageMove": {
          "pattern": "fnPreNxtPageMove\\('next'\\)",
          "param_name": "fetchStart",
          "increment": true
        }
      }
    },
    "special_handling": {
      "custom_extractor": "extract_seoul_list"
    }
  },
  "detail_page": {
    "content_container": {
      "selectors": ["#post_content", "#view_ct", "article", ".content"],
      "fallback_strategy": "largest_text"
    },
    "images": {
      "selector": "img",
      "src_attribute": "src",
      "exclude_selectors": [
        "img[alt*='내 손안에 서울']",
        "img[alt*='관련 콘텐츠']"
      ],
      "skip_keywords": [
        "내 손안에 서울",
        "관련 콘텐츠",
        "보러가기"
      ]
    }
  }
}
```

**HTML 구조:**
```html
<div class="news-lst">
  <div class="item">
    <a href="/detail/123">
      <em class="subject">공지사항 제목 NEW</em>
      <em class="date"><i></i>2025.11.07</em>
    </a>
  </div>
</div>
```

### 예시 3: 성동구청 (특수 본문/첨부파일 처리)

```json
{
  "list_page": {
    "structure_type": "table",
    "container_selector": "table",
    "item_selector": "tbody tr",
    "title": {
      "selector": "td:nth-child(2) a",
      "td_index": 1,
      "attribute": "text",
      "clean_patterns": ["NEW", "N", "신규"]
    },
    "date": {
      "selector": "td:nth-child(3)",
      "td_index": 2,
      "attribute": "text",
      "remove_tags": ["i", "span"]
    },
    "url": {
      "selector": "td:nth-child(2) a",
      "td_index": 1,
      "attribute": "href",
      "is_absolute": false
    },
    "pagination": {
      "type": "url_param",
      "param_name": "fetchStart",
      "max_pages": 5
    }
  },
  "detail_page": {
    "content_container": {
      "selectors": [
        "td.p-table__content",  // 우선: 이미지 포함 본문
        ".ntt_cn_container",    // 대체: 텍스트만 본문
        "article",
        ".content"
      ],
      "fallback_strategy": "largest_text"
    },
    "attachments": {
      "container_selector": "table.p-table",  // 테이블 전체에서 검색
      "link_selector": "a[href*='downloadBbsFile']",
      "filename_selector": "span:last-child",  // 마지막 span이 파일명
      "exclude_selectors": [
        "a:-soup-contains('사진 확대보기')",
        "a:-soup-contains('이미지 확대')"
      ]
    },
    "special_handling": {
      "iframe_absolute_url": true,  // iframe src를 절대 URL로 변환
      "attachment_search_scope": "table"  // 첨부파일 검색 범위
    }
  }
}
```

**HTML 구조:**
```html
<!-- 목록 페이지 -->
<table>
  <tbody>
    <tr>
      <td>번호</td>
      <td><a href="/detail/123">제목 NEW</a></td>
      <td><i></i>2025.11.07</td>
    </tr>
  </tbody>
</table>

<!-- 상세 페이지 -->
<table class="p-table">
  <tr>
    <th>제목</th>
    <td>공지사항 제목</td>
  </tr>
  <tr>
    <th>작성일</th>
    <td>2025.11.07</td>
  </tr>
  <tr>
    <th>본문</th>
    <td class="p-table__content">
      <!-- 이미지와 텍스트가 모두 포함된 본문 -->
      <p>본문 내용</p>
      <img src="/image.jpg" alt="이미지">
    </td>
  </tr>
  <tr>
    <th>첨부파일</th>
    <td>
      <a href="/downloadBbsFile.do?id=123">
        <span class="p-icon p-icon__jpg">jpg파일</span>
        <span>서울런 포스터.jpg</span>  <!-- 파일명 -->
      </a>
    </td>
  </tr>
</table>
```

**성동구청 특수 처리:**
- 본문: `td.p-table__content` 우선 (이미지 포함), 없으면 `.ntt_cn_container` (텍스트만)
- 첨부파일: `table.p-table` 전체에서 검색 (본문 컨테이너 밖에 있음)
- 첨부파일 링크: `downloadBbsFile` 포함된 링크
- 파일명 추출: 링크 안의 마지막 `span`에서 추출 (첫 번째는 아이콘)
- iframe: `src`를 절대 URL로 변환

### 예시 4: 강남구청 (JavaScript 페이지네이션)

```json
{
  "list_page": {
    "structure_type": "table",
    "container_selector": "table",
    "item_selector": "tbody tr",
    "title": {
      "selector": "td:nth-child(2) a",
      "td_index": 1,
      "attribute": "text",
      "clean_patterns": ["NEW"]
    },
    "date": {
      "selector": "td:last-child",
      "td_index": -1,  // 마지막 td가 날짜
      "attribute": "text"
    },
    "url": {
      "selector": "td:nth-child(2) a",
      "td_index": 1,
      "attribute": "href",
      "is_absolute": false
    },
    "pagination": {
      "type": "javascript",
      "javascript_functions": {
        "selectPage_func": {
          "pattern": "selectPage_func\\((\\d+)\\)",
          "param_name": "page",
          "next_button_selector": "ul.pagination a i.fa-angle-right",
          "onclick_selector": "ul.pagination a[onclick*='selectPage_func']"
        }
      },
      "max_pages": 5
    },
    "special_handling": {
      "min_td_count": 5
    }
  }
}
```

**HTML 구조:**
```html
<table>
  <tbody>
    <tr>
      <td>번호</td>
      <td><a href="/detail/123">제목</a></td>
      <td>담당부서</td>
      <td>조회수</td>
      <td>2025.11.07</td>  <!-- 마지막 td가 날짜 -->
    </tr>
  </tbody>
</table>
<ul class="pagination">
  <li><a onclick="selectPage_func(2)"><i class="fa-angle-right"></i></a></li>
</ul>
```

---

## 작성 가이드

### 1. 목록 페이지 규칙 작성 순서

1. **HTML 구조 확인**
   - 브라우저 개발자 도구로 목록 페이지 구조 확인
   - 테이블인지 리스트인지 판단

2. **선택자 작성**
   - 각 요소의 CSS 선택자 확인
   - 테이블 구조면 `td_index` 사용 고려

3. **페이지네이션 확인**
   - URL 파라미터 방식인지 확인
   - JavaScript 함수를 사용하는지 확인 (`fnPagingMove`, `selectPage_func` 등)

4. **테스트**
   - 선택자가 올바르게 요소를 찾는지 확인
   - 제목, 날짜, URL이 정확히 추출되는지 확인
   - 페이지네이션이 올바르게 동작하는지 확인

### 2. 상세 페이지 규칙 작성 순서

1. **본문 컨테이너 찾기**
   - 여러 선택자를 우선순위로 나열
   - `fallback_strategy` 설정

2. **각 요소 선택자 작성**
   - 제목, 작성일, 본문, 첨부파일 선택자 확인
   - 제외할 요소 확인 (`exclude_selectors`)

3. **이미지 필터링 설정**
   - 불필요한 이미지 제외 규칙 설정
   - `skip_keywords`로 관련 콘텐츠 이미지 제외

4. **특수 처리 확인**
   - JavaScript 렌더링 필요 여부 (`use_selenium`)
   - iframe 제거 필요 여부

### 3. 주의사항

- **선택자 우선순위**: 여러 선택자를 시도할 때는 일반적인 것부터 구체적인 것 순서로
- **제외 규칙**: 첨부파일에서 미리보기, 확대보기 링크는 반드시 제외
- **이미지 필터링**: 서울시청 등에서 "내 손안에 서울" 관련 이미지는 `skip_keywords`로 제외
- **날짜 형식**: 날짜 형식이 일관되지 않으면 `extract_pattern` 사용
- **테이블 인덱스**: `td_index`는 0부터 시작 (td[1]이면 1, 마지막이면 -1)
- **JavaScript 페이지네이션**: `fnPagingMove`, `selectPage_func` 등 함수 패턴 정확히 작성

### 4. 디버깅 팁

- 브라우저 콘솔에서 선택자 테스트: `document.querySelector("선택자")`
- 여러 선택자 시도: `selectors` 배열에 우선순위대로 나열
- `fallback_strategy` 활용: 선택자를 못 찾을 때 대안 제공
- JavaScript 함수 패턴 테스트: 브라우저 콘솔에서 `onclick` 속성 확인

---

## 관련 파일

- `crawl_rule_example.json`: 기본 테이블 구조 예시 (JavaScript 페이지네이션 포함)
- `crawl_rule_seoul_example.json`: 서울시청 리스트 구조 예시 (fnPagingMove 함수)
- `crawl_rule_seongdong_example.json`: 성동구청 테이블 구조 예시 (특수 본문/첨부파일 처리)
- `crawl_rule_gangnam_example.json`: 강남구청 테이블 구조 예시 (selectPage_func 함수)
- `crawl_rule_json_schema.json`: JSON 스키마 정의

---

## 참고

이 규칙은 `source_sites` 테이블의 `crawl_rule_json` 컬럼에 저장되며, 크롤링 시 `get_crawl_rules.py`를 통해 조회하여 사용합니다.

### crawling 폴더의 특징

- **JavaScript 페이지네이션**: `fnPagingMove`, `selectPage_func`, `fnPreNxtPageMove` 등 다양한 JavaScript 함수 지원
- **이미지 필터링**: `skip_keywords`로 불필요한 이미지 제외 (서울시청 "내 손안에 서울" 등)
- **페이지네이션 최대 페이지**: 기본값 5페이지로 제한 (무한 루프 방지)
- **본문 컨테이너 우선순위**: `#post_content`, `#view_ct`, `.ntt_cn_container` 순서로 시도

