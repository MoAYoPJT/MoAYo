# 서울시청 크롤링 개선 사항 정리

## 📋 목차

1. [문제 상황](#문제-상황)
2. [해결 방법](#해결-방법)
3. [수정된 파일](#수정된-파일)
4. [처리 결과](#처리-결과)
5. [핵심 개선 포인트](#핵심-개선-포인트)

---

## 🔴 문제 상황

### 1. 리스트 구조 미지원

- **문제**: 서울시청은 테이블 구조가 아닌 리스트 구조로 되어 있어 크롤링되지 않음
- **기존**: `<table>` 구조만 지원
- **실제**: `<div class="news-lst">` → `<div class="item">` 구조

### 2. 본문 추출 실패

- **문제**: 서울시청 본문이 추출되지 않음
- **원인**: WordPress 구조를 인식하지 못함

### 3. 불필요한 요소 포함

- **문제**: 본문 추출 시 평가 시스템, SNS 버튼, 댓글 영역 등이 함께 추출됨
- **예시**: "5점 - 매우만족\n4점 - 만족..." 같은 텍스트가 본문으로 추출됨

### 4. 이미지만 있는 콘텐츠 처리 실패

- **문제**: 이미지만 있는 게시글에서 댓글 안내 텍스트가 추출됨
- **예시**: "메일주소\n댓글은 자유롭게 의견을 공유하는 공간입니다..." 같은 텍스트가 추출됨

---

## ✅ 해결 방법

### A. 리스트 구조 파서 추가

**파일**: `crawling/src/content_extractor.py`

#### 1) 새로운 함수 추가

```python
def extract_content_from_seoul_list(soup: BeautifulSoup) -> List[Dict[str, str]]:
    """
    서울시청 공지사항 리스트 구조에서 추출
    구조: <div class="news-lst"> 안에 <div class="item"> 요소들
    각 item: <a href="..."> <em class="subject">제목</em> <em class="date">날짜</em>
    """
```

#### 2) 처리 로직

- `div.news-lst` → `div.item` 요소들 찾기
- 각 item에서:
  - `<a href>` → URL
  - `<em class="subject">` → 제목
  - `<em class="date">` → 날짜 (내부 `<i>` 태그 제거)

#### 3) 날짜 정제

```python
# 날짜에서 분야 태그 제거 (예: [복지], [환경] 등)
for i_tag in date_em.find_all('i'):
    i_tag.decompose()  # 태그 제거
```

#### 4) 서울시청 감지 및 처리

```python
# extract_from_page() 함수 내부
if '서울특별시청' in office or '서울시청' in office:
    rows = extract_content_from_seoul_list(soup)
else:
    # 기존 테이블 구조 처리
    rows = extract_content_from_table(table)
```

---

### B. `pages_without_table` 처리 추가

**파일**: `crawling/src/content_extractor.py`

#### 문제

- 서울시청이 `table_analysis_results.json`에서 `pages_without_table`로 분류됨
- 기존 코드는 `pages_with_table`만 처리하여 서울시청이 누락됨

#### 해결

```python
# main() 함수 수정
pages_with_table = data.get('pages_with_table', [])
pages_without_table = data.get('pages_without_table', [])

# 테이블 구조 페이지 처리
for page in pages_with_table:
    extracted = extract_from_page(...)

# 테이블이 없는 페이지도 처리 (서울시청 등 리스트 구조)
for page in pages_without_table:
    extracted = extract_from_page(...)
```

---

### C. 본문 선택자 개선

**파일**: `crawling/src/main_content_extractor_revised.py`

#### 1) 서울시청 전용 선택자 추가

```python
CONTENT_SELECTORS = [
    '#post_content',  # 서울시청 WordPress 본문 (최우선)
    '#view_ct',       # 서울시청 본문 컨테이너
    'article',        # 기타 일반 선택자들...
    'main',
    '.content',
    ...
]
```

#### 2) 우선순위

- 서울시청 선택자를 최상단에 배치하여 우선 매칭
- WordPress 구조를 먼저 인식하도록 개선

---

### D. 불필요한 요소 제거

**파일**: `crawling/src/main_content_extractor_revised.py`

#### 제거 대상 요소

| 요소          | 선택자                                                         | 제거 이유                       |
| ------------- | -------------------------------------------------------------- | ------------------------------- |
| 평가 시스템   | `class`에 `rating`, `satisfaction` 포함                        | "5점 - 매우만족..." 텍스트 제거 |
| SNS 공유 버튼 | `class`에 `sns`, `scrap` 포함                                  | 공유 버튼 텍스트 제거           |
| 댓글 영역     | `class='comment_eungdapso'`<br>`id`에 `livere`, `comment` 포함 | 댓글 안내 텍스트 제거           |
| 메일 박스     | `class='mail_box'`                                             | "메일주소" 입력 폼 제거         |
| 공공누리 정보 | `id='content_manager_info'`                                    | 저작권 정보 제거                |
| 목록 버튼     | `class='btn-back-list'`                                        | "목록" 버튼 제거                |

#### 구현 코드

```python
if '서울특별시청' in office or '서울시청' in office or 'news.seoul.go.kr' in url:
    # 평가 시스템 제거
    for rating_elem in content_element.find_all(['div', 'form'],
        class_=lambda x: x and ('rating' in str(x).lower() or 'satisfaction' in str(x).lower())):
        rating_elem.decompose()

    # SNS 공유 버튼 제거
    for sns_elem in content_element.find_all(['div', 'ul'],
        class_=lambda x: x and ('sns' in str(x).lower() or 'scrap' in str(x).lower())):
        sns_elem.decompose()

    # 댓글 영역 제거 (직접 클래스명으로도 찾기)
    for comment_elem in content_element.find_all(['div', 'section'], class_='comment_eungdapso'):
        comment_elem.decompose()

    # 메일 박스 제거
    for mail_elem in content_element.find_all(['div', 'form'], class_='mail_box'):
        mail_elem.decompose()

    # 공공누리 정보 제거
    for ccl_elem in content_element.find_all(['div'], id='content_manager_info'):
        ccl_elem.decompose()

    # 목록 버튼 제거
    for btn_elem in content_element.find_all(['div', 'a'], class_='btn-back-list'):
        btn_elem.decompose()
```

#### 제거 순서

1. **텍스트 추출 전**에 불필요한 요소 제거
2. BeautifulSoup의 `decompose()` 메서드 사용
3. 직접 클래스명/ID로도 찾아 제거 (이중 체크)

---

### E. 이미지만 있는 콘텐츠 처리

**파일**: `crawling/src/main_content_extractor_revised.py`

#### 처리 흐름

```
1. 불필요한 요소 제거
2. 이미지 존재 여부 확인
3. 텍스트 길이 확인 (< 50자)
4. 이미지만 있는 경우:
   - 이미지 URL 추출
   - og:description 메타 태그에서 설명 추출
   - 이미지 alt 텍스트 추출 (단순 숫자 제외)
   - "[이미지 콘텐츠]" 형식으로 저장
   - 이미지 URL을 attachments에 추가
5. 조기 반환 (텍스트 추출 생략)
```

#### 구현 코드

```python
# 이미지만 있는 경우 먼저 확인 (텍스트 추출 전)
images = content_element.find_all('img')
if images:
    temp_content = content_element.get_text(separator='\n', strip=True)
    # 텍스트가 거의 없고 이미지만 있는 경우
    if len(temp_content.strip()) < 50:
        image_urls = []
        image_alts = []
        for img in images:
            src = img.get('src', '')
            if src:
                img_url = urljoin(url, src)
                image_urls.append(img_url)
            alt = img.get('alt', '').strip()
            # 단순 숫자 제외 (예: "1", "2", "3" 등)
            if alt and alt not in ['1', '2', '3', '4', '5', '6', '7', '8', '9', '10']:
                image_alts.append(alt)

        if image_urls:
            # og:description 메타 태그 확인
            og_desc = soup.find('meta', property='og:description')
            if og_desc:
                desc = og_desc.get('content', '').strip()
                if desc and len(desc) > 10:
                    text_content = f"[이미지 콘텐츠]\n{desc}\n\n이미지 {len(image_urls)}개 포함"
                else:
                    text_content = f"[이미지 콘텐츠]\n이미지 {len(image_urls)}개 포함"
            else:
                text_content = f"[이미지 콘텐츠]\n이미지 {len(image_urls)}개 포함"

            if image_alts:
                text_content += f"\n\n이미지 설명: {', '.join(image_alts[:5])}"

            # 이미지 URL을 attachments에 추가
            for img_url in image_urls:
                attachments.append({
                    "filename": os.path.basename(img_url) or "image",
                    "original_url": img_url,
                    "local_path": None
                })

            return text_content, attachments
```

#### 결과 형식

```
[이미지 콘텐츠]
겨울철 해외여행 조류인플루엔자 조심하세요!

이미지 10개 포함
```

---

## 📝 수정된 파일

### 1. `crawling/src/content_extractor.py`

#### 추가된 함수

- `extract_content_from_seoul_list()`: 서울시청 리스트 구조 파서

#### 수정된 함수

- `extract_from_page()`: 서울시청 감지 시 리스트 파서 사용
- `main()`: `pages_without_table` 처리 추가

#### 주요 변경 사항

```python
# 추가: 리스트 구조 추출 함수
def extract_content_from_seoul_list(soup: BeautifulSoup) -> List[Dict[str, str]]:
    ...

# 수정: 서울시청 감지
if '서울특별시청' in office or '서울시청' in office:
    rows = extract_content_from_seoul_list(soup)
else:
    rows = extract_content_from_table(table)

# 추가: pages_without_table 처리
for page in pages_without_table:
    extracted = extract_from_page(office, url, selectors, ...)
```

---

### 2. `crawling/src/main_content_extractor_revised.py`

#### 수정된 부분

1. **CONTENT_SELECTORS**: 서울시청 선택자 추가
2. **extract_static_content()**: 불필요한 요소 제거 및 이미지 처리
3. **extract_selenium_content()**: 동일한 로직 적용

#### 주요 변경 사항

```python
# 추가: 서울시청 선택자
CONTENT_SELECTORS = [
    '#post_content',  # 최우선
    '#view_ct',
    ...
]

# 추가: 불필요한 요소 제거
if '서울특별시청' in office or 'news.seoul.go.kr' in url:
    # 평가 시스템, SNS 버튼, 댓글 영역 등 제거
    ...

# 추가: 이미지만 있는 콘텐츠 처리
images = content_element.find_all('img')
if images and len(temp_content.strip()) < 50:
    # 이미지 URL 추출 및 메타 태그 활용
    ...
```

---

## 🎯 처리 결과

### Before (개선 전)

```json
{
  "title": "겨울철 해외여행 조류인플루엔자 조심하세요!",
  "content": "메일주소\n댓글은 자유롭게 의견을 공유하는 공간입니다...",
  "extraction_status": "success"
}
```

### After (개선 후)

```json
{
    "title": "겨울철 해외여행 조류인플루엔자 조심하세요!",
    "content": "[이미지 콘텐츠]\n겨울철 해외여행 조류인플루엔자 조심하세요!\n\n이미지 10개 포함",
    "attachments": [
        {
            "filename": "1-3.png",
            "original_url": "https://news.seoul.go.kr/welfare/files/2025/11/1-3.png",
            "local_path": null
        },
        ...
    ],
    "extraction_status": "success"
}
```

---

## 🚀 핵심 개선 포인트

### 1. 구조별 파서 분리

- **테이블 구조**: `extract_content_from_table()`
- **리스트 구조**: `extract_content_from_seoul_list()`
- 각 구조에 맞는 전용 파서 사용

### 2. 사전 제거 전략

- **텍스트 추출 전**에 불필요한 요소 제거
- `decompose()` 메서드로 DOM에서 완전히 제거
- 직접 클래스명/ID로 찾기 + lambda 함수로 찾기 (이중 체크)

### 3. 이미지 콘텐츠 처리

- 텍스트 추출 전에 이미지 존재 여부 확인
- 메타 태그(`og:description`) 활용
- 이미지 URL을 attachments에 저장

### 4. 선택자 우선순위

- 서울시청 전용 선택자를 최상단에 배치
- WordPress 구조를 우선 인식

### 5. 조기 반환 (Early Return)

- 이미지만 있는 경우 즉시 반환
- 불필요한 텍스트 추출 작업 생략

---

## 📊 처리 흐름도

```
크롤링 시작
    ↓
테이블 분석
    ↓
[서울시청?]
    ├─ Yes → 리스트 구조 파서 사용
    └─ No  → 테이블 구조 파서 사용
    ↓
본문 추출
    ↓
[서울시청?]
    ├─ Yes → 불필요한 요소 제거
    └─ No  → 일반 처리
    ↓
[이미지만 있는가?]
    ├─ Yes → 메타 태그에서 설명 추출
    │         이미지 URL 저장
    │         조기 반환
    └─ No  → 텍스트 추출
    ↓
결과 저장
```

---

## 🔍 테스트 결과

### 지원되는 게시글 유형

- ✅ 일반 텍스트 게시글
- ✅ 텍스트 + 이미지 게시글
- ✅ 이미지만 있는 게시글 (카드뉴스 등)
- ✅ 테이블 구조 공지사항
- ✅ 리스트 구조 공지사항

### 제거되는 불필요한 요소

- ✅ 평가 시스템 ("5점 - 매우만족...")
- ✅ SNS 공유 버튼
- ✅ 댓글 안내 텍스트
- ✅ 메일 박스 입력 폼
- ✅ 공공누리 저작권 정보
- ✅ 목록 버튼

---

## 📌 참고 사항

1. **이미지 처리**: 현재는 이미지 URL만 저장하고 다운로드하지 않음
2. **메타 태그 활용**: `og:description`이 없으면 "이미지 N개 포함"만 표시
3. **alt 텍스트**: 단순 숫자("1", "2" 등)는 제외하고 유의미한 텍스트만 저장
4. **확장성**: 다른 지자체도 리스트 구조를 사용하면 동일한 방식으로 처리 가능

---

## 🎉 결과

이제 서울시청 공지사항이 정상적으로 크롤링됩니다:

- ✅ 리스트 구조에서 제목/날짜/URL 추출
- ✅ 본문에서 불필요한 요소 제거 후 실제 본문 추출
- ✅ 이미지만 있는 경우 메타 태그 설명과 이미지 정보 추출
