# 성동구청 크롤링 개선 사항 정리

## 📋 목차

1. [문제 상황](#문제-상황)
2. [해결 방법](#해결-방법)
3. [수정된 파일](#수정된-파일)
4. [처리 결과](#처리-결과)
5. [핵심 개선 포인트](#핵심-개선-포인트)

---

## 🔴 문제 상황

### 1. 본문 추출 실패

- **문제**: 성동구청 본문이 제대로 추출되지 않음
- **원인**: 본문 컨테이너 선택자(`.ntt_cn_container`)가 `CONTENT_SELECTORS`에 없음
- **결과**: 테이블 메타데이터(담당부서, 문의처 등)만 추출되고 실제 본문 내용이 누락됨

### 2. 테이블 메타데이터 포함

- **문제**: 본문 추출 시 담당부서, 문의처, 첨부파일 행이 함께 추출됨
- **예시**:
  ```
  담당부서
  교육지원과
  문의처
  02-2286-5848
  ```
  이런 메타데이터가 본문으로 포함됨

### 3. 첨부파일 추출 실패

- **문제**: 성동구청 첨부파일이 추출되지 않음
- **원인**:
  - `.ntt_cn_container`만 선택하여 첨부파일 링크가 있는 테이블의 다른 부분을 놓침
  - 첨부파일은 테이블의 `<tr>` 안에 있지만, 본문은 `.ntt_cn_container` 안에 있어서 검색 범위가 제한됨

### 4. 첨부파일 파일명 추출 실패

- **문제**: 첨부파일 링크에서 파일명을 제대로 추출하지 못함
- **원인**: 링크 텍스트 전체에서 파일명을 추출하여 아이콘 텍스트("jpg파일", "png파일")가 포함됨
- **HTML 구조**:
  ```html
  <a class="p-attach__link download" href="/main/downloadBbsFile.do?...">
    <span class="p-icon p-icon__jpg">jpg파일</span>
    <span>서울런 포스터.jpg</span>
  </a>
  ```

### 5. 이미지 확대보기 링크 포함

- **문제**: "사진 확대보기" 같은 이미지 확대 링크가 첨부파일로 잘못 포함됨
- **원인**: 이미지 URL을 가리키는 링크가 첨부파일로 인식됨
- **예시**:
  ```json
  {
    "filename": "사진 확대보기",
    "original_url": "https://www.sd.go.kr/DATA/bbs/183/2025/11/05/202511050918489703A06C97DFEE0B17D.jpg"
  }
  ```

---

## ✅ 해결 방법

### A. 본문 선택자 추가

**파일**: `crawling/src/main_content_extractor_revised.py`

#### 1) CONTENT_SELECTORS에 성동구청 선택자 추가

```python
CONTENT_SELECTORS = [
    '#post_content',  # 서울시청 WordPress 본문
    '#view_ct',  # 서울시청 본문 컨테이너
    '.ntt_cn_container',  # 성동구청 본문 컨테이너 ✨ 추가
    'article',
    'main',
    # ... 기타 선택자들
]
```

- `.ntt_cn_container`를 우선순위 3번째로 추가하여 성동구청 본문을 정확히 선택

### B. 성동구청 특별 처리 로직 추가

**파일**: `crawling/src/main_content_extractor_revised.py`

#### 1) 본문 컨테이너 우선 선택 및 테이블 메타데이터 제거

```python
if '성동구청' in office or 'sd.go.kr' in url:
    # .ntt_cn_container가 선택되었는지 확인
    ntt_container = content_element.select_one('.ntt_cn_container')
    if ntt_container:
        # 본문 컨테이너만 사용 (텍스트 추출용)
        content_element = ntt_container
    else:
        # 테이블이 선택된 경우, 본문 컨테이너를 찾아서 사용
        ntt_container = soup.select_one('.ntt_cn_container')
        if ntt_container:
            content_element = ntt_container
        else:
            # 테이블 메타데이터 제거 (담당부서, 문의처 등)
            for tr in content_element.find_all('tr'):
                th = tr.find('th')
                if th and th.get_text(strip=True) in ['담당부서', '문의처', '첨부파일']:
                    tr.decompose()
                # 제목 행 제거
                if tr.get('class') and 'p-table__subject' in tr.get('class'):
                    tr.decompose()
```

**처리 로직**:

1. `.ntt_cn_container`가 선택되었는지 확인
2. 선택되었으면 해당 컨테이너만 사용
3. 선택되지 않았으면 soup 전체에서 찾아서 사용
4. 찾지 못하면 테이블 메타데이터(담당부서, 문의처, 첨부파일 행, 제목 행) 제거

### C. 첨부파일 검색 범위 확대

**파일**: `crawling/src/main_content_extractor_revised.py`

#### 1) 첨부파일 검색용 별도 요소 저장

```python
# 성동구청: 첨부파일은 테이블 전체에서 찾아야 하므로, 본문 추출 전에 별도로 저장
attachment_search_element = None

if '성동구청' in office or 'sd.go.kr' in url:
    # 첨부파일 검색용으로 soup 전체 또는 테이블 전체 사용
    # 테이블이 있는 경우 테이블 전체를, 없으면 soup 전체를 사용
    table = soup.select_one('table.p-table')
    if table:
        attachment_search_element = table
    else:
        attachment_search_element = soup
```

**처리 로직**:

1. 성동구청 URL 감지 시 `attachment_search_element` 별도 저장
2. `table.p-table`이 있으면 테이블 전체 사용
3. 없으면 soup 전체 사용
4. 본문 추출은 `.ntt_cn_container`에서, 첨부파일 검색은 `attachment_search_element`에서 수행

#### 2) 첨부파일 검색 시 별도 요소 사용

```python
# --- START: MODIFIED ATTACHMENT LOGIC ---
# 성동구청의 경우 첨부파일은 테이블 전체에서 찾아야 함
attachment_search_target = attachment_search_element if attachment_search_element else content_element
for link in attachment_search_target.find_all('a', href=True):
    # ... 첨부파일 링크 검색 로직
```

### D. 첨부파일 파일명 추출 로직 개선

**파일**: `crawling/src/main_content_extractor_revised.py`

#### 1) 링크 안의 span 요소에서 파일명 추출

```python
# 성동구청의 경우 링크 안의 마지막 span에서 파일명 추출
filename = None
if '성동구청' in office or 'sd.go.kr' in url:
    # 링크 안의 span 요소들 찾기
    spans = link.find_all('span')
    if spans:
        # 마지막 span이 파일명 (첫 번째는 아이콘, 두 번째가 파일명)
        for span in reversed(spans):
            span_text = span.get_text(strip=True)
            # 아이콘 텍스트가 아닌 실제 파일명 찾기
            if span_text and not span_text.endswith('파일') and span_text not in ['미리보기', '다운로드']:
                filename = span_text
                break
# 파일명을 찾지 못한 경우 링크 텍스트에서 추출
if not filename:
    filename = link.get_text(strip=True)
    # 불필요한 텍스트 제거
    if filename.lower() in ['미리보기', '다운로드', 'download'] or not filename:
        filename = None
# 여전히 파일명을 찾지 못한 경우 URL에서 추출
if not filename:
    filename = os.path.basename(file_url) or "attachment"
```

**처리 로직**:

1. 성동구청의 경우 링크 안의 `<span>` 요소들을 역순으로 확인
2. "파일"로 끝나지 않고 "미리보기", "다운로드"가 아닌 텍스트를 파일명으로 사용
3. 찾지 못하면 링크 텍스트 전체에서 추출
4. 여전히 찾지 못하면 URL에서 파일명 추출

### E. 이미지 확대보기 링크 필터링

**파일**: `crawling/src/main_content_extractor_revised.py`

#### 1) 이미지 확대보기 링크 제외 로직 추가

```python
# Skip image preview/zoom links (이미지 확대보기 링크 제외)
link_text_full = link.get_text(strip=True)
skip_keywords = ['사진 확대보기', '이미지 확대', '확대보기', '원본보기', '이미지보기',
                '사진보기', '크게보기', 'view image', 'zoom', 'preview']
if any(keyword in link_text_full for keyword in skip_keywords):
    continue
```

**처리 로직**:

- 링크 텍스트에 특정 키워드가 포함된 경우 첨부파일에서 제외
- 이미지 확대 기능을 위한 링크는 실제 첨부파일이 아니므로 제외

**필터링되는 키워드**:

- `사진 확대보기`
- `이미지 확대`
- `확대보기`
- `원본보기`
- `이미지보기`
- `사진보기`
- `크게보기`
- `view image`
- `zoom`
- `preview`

---

## 📁 수정된 파일

### 1. `crawling/src/main_content_extractor_revised.py`

#### 수정된 함수

- `extract_static_content()`: requests 기반 정적 콘텐츠 추출
- `extract_selenium_content()`: Selenium 기반 동적 콘텐츠 추출

#### 주요 변경사항

1. **CONTENT_SELECTORS**에 `.ntt_cn_container` 추가
2. 성동구청 특별 처리 로직 추가 (본문 컨테이너 선택 및 메타데이터 제거)
3. 첨부파일 검색 범위 확대 (테이블 전체 또는 soup 전체)
4. 첨부파일 파일명 추출 로직 개선 (span 요소에서 추출)
5. 이미지 확대보기 링크 필터링 추가 (공통)

---

## 📊 처리 결과

### Before (수정 전)

```json
{
  "title": "2025년 서울런 신청 안내NEW",
  "date": "2025.11.05",
  "url": "https://www.sd.go.kr/main/selectBbsNttView.do?...",
  "office": "성동구청",
  "attachments": [],
  "content": "2025년 서울런 신청 안내\n담당부서\n교육지원과\n문의처\n02-2286-5848",
  "extraction_status": "success"
}
```

**문제점**:

- 본문 내용이 없고 메타데이터만 추출됨
- 첨부파일이 추출되지 않음
- 제목에 "NEW" 마커가 포함됨

### After (수정 후)

```json
{
  "title": "2025년 서울런 신청 안내",
  "date": "2025.11.05",
  "url": "https://www.sd.go.kr/main/selectBbsNttView.do?...",
  "office": "성동구청",
  "attachments": [
    {
      "filename": "서울런 포스터.jpg",
      "original_url": "https://www.sd.go.kr/main/downloadBbsFile.do?...",
      "local_path": null
    },
    {
      "filename": "2025년 서울런 리플릿 앞면.png",
      "original_url": "https://www.sd.go.kr/main/downloadBbsFile.do?...",
      "local_path": null
    },
    {
      "filename": "2025년 서울런 리플릿 뒷면.png",
      "original_url": "https://www.sd.go.kr/main/downloadBbsFile.do?...",
      "local_path": null
    }
  ],
  "content": "서울형 교육플랫폼  '서울런（Seoul Learn)' 은 서울런 학습콘텐츠 이용 수요가 있는 아동·청소년을 폭넓게 지원하오니, 많은 참여 바랍니다.\n\n＜ 서울런 운영개요 ＞\n○ 가입대상: 서울시 거주 만6세~24세이면서 아래 요건 중 하나에 해당하는 자\n- 중위소득 60% 이하（수급권자, 차상위계층 포함)\n- 법정 한부모가족, 청소년 한부모가족\n...",
  "extraction_status": "success"
}
```

**개선점**:

- ✅ 실제 본문 내용이 추출됨
- ✅ 첨부파일 3개가 정상적으로 추출됨
- ✅ 파일명이 정확하게 추출됨 ("jpg파일" 같은 아이콘 텍스트 제외)
- ✅ 제목에서 "NEW" 마커 제거됨 (별도 수정)
- ✅ 이미지 확대보기 링크가 첨부파일에서 제외됨

---

## 🎯 핵심 개선 포인트

### 1. 선택자 우선순위 조정

- 성동구청 전용 선택자 `.ntt_cn_container`를 상위 우선순위로 추가
- 본문 컨테이너를 정확히 선택하여 메타데이터와 분리

### 2. 검색 범위 분리

- **본문 추출**: `.ntt_cn_container` 컨테이너만 사용
- **첨부파일 검색**: 테이블 전체 또는 soup 전체 사용
- 본문과 첨부파일이 다른 위치에 있어도 정상 추출 가능

### 3. HTML 구조 기반 파일명 추출

- 성동구청의 특정 HTML 구조를 인식하여 span 요소에서 파일명 추출
- 아이콘 텍스트와 실제 파일명을 구분

### 4. 폴백(Fallback) 로직

- `.ntt_cn_container`를 찾지 못하면 테이블 메타데이터 제거
- 파일명을 span에서 찾지 못하면 링크 텍스트에서 추출
- 여전히 찾지 못하면 URL에서 추출

---

## 🔄 처리 흐름도

```
성동구청 URL 감지
    ↓
테이블 전체 또는 soup 전체 저장 (첨부파일 검색용)
    ↓
본문 컨테이너 찾기
    ├─ .ntt_cn_container 발견 → 해당 컨테이너만 사용
    └─ .ntt_cn_container 없음 → 테이블 메타데이터 제거
    ↓
본문 텍스트 추출 (.ntt_cn_container에서)
    ↓
첨부파일 검색 (테이블 전체 또는 soup 전체에서)
    ├─ downloadBbsFile 링크 찾기
    ├─ 이미지 확대보기 링크 필터링 (제외)
    └─ span 요소에서 파일명 추출
    ↓
결과 반환 (본문 + 첨부파일 목록)
```

---

## 📝 참고사항

### HTML 구조 예시

```html
<table class="p-table block">
  <tr class="p-table__subject">
    <td colspan="2">
      <span class="p-table__subject_text">2025년 서울런 신청 안내</span>
    </td>
  </tr>
  <tr>
    <th>담당부서</th>
    <td>교육지원과</td>
  </tr>
  <tr>
    <th>문의처</th>
    <td>02-2286-5848</td>
  </tr>
  <tr>
    <th>첨부파일</th>
    <td>
      <ul class="p-attach">
        <li class="p-attach__item">
          <a
            class="p-attach__link download"
            href="/main/downloadBbsFile.do?..."
          >
            <span class="p-icon p-icon__jpg">jpg파일</span>
            <span>서울런 포스터.jpg</span>
          </a>
        </li>
      </ul>
    </td>
  </tr>
  <tr>
    <td class="p-table__content" colspan="2">
      <div class="ntt_cn_container">
        서울형 교육플랫폼 '서울런（Seoul Learn)' ...
      </div>
    </td>
  </tr>
</table>
```

### 주요 CSS 선택자

- `.ntt_cn_container`: 본문 컨테이너
- `table.p-table`: 테이블 전체
- `.p-attach__link.download`: 첨부파일 다운로드 링크
- `span.p-icon`: 파일 아이콘 (파일명 아님)
- 마지막 `span`: 실제 파일명

---

## ✅ 테스트 결과

### 성공 케이스

- ✅ 본문 내용 정상 추출
- ✅ 첨부파일 3개 정상 추출
- ✅ 파일명 정확히 추출 (아이콘 텍스트 제외)
- ✅ 테이블 메타데이터 제거됨
- ✅ 이미지 확대보기 링크 제외됨

### 적용 범위

- `extract_static_content()`: requests 기반 정적 페이지
- `extract_selenium_content()`: Selenium 기반 동적 페이지

---

---

## 📝 추가 개선 사항 (2025-11-06 업데이트)

### 이미지 확대보기 링크 필터링

성동구청 공지사항에서 "사진 확대보기" 같은 이미지 확대 링크가 첨부파일로 잘못 포함되는 문제를 해결했습니다.

**문제 예시**:

```json
{
  "filename": "사진 확대보기",
  "original_url": "https://www.sd.go.kr/DATA/bbs/183/2025/11/05/202511050918489703A06C97DFEE0B17D.jpg"
}
```

**해결 방법**:

- 링크 텍스트에 특정 키워드가 포함된 경우 첨부파일에서 제외
- 키워드: `사진 확대보기`, `이미지 확대`, `확대보기`, `원본보기`, `이미지보기`, `사진보기`, `크게보기`, `view image`, `zoom`, `preview`

**결과**:

- ✅ 실제 첨부파일만 추출됨
- ✅ 이미지 확대보기 링크는 제외됨

---

**작성일**: 2025-11-06  
**최종 수정일**: 2025-11-06  
**작성자**: AI Assistant  
**버전**: 1.1
