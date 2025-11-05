# 강남구청 크롤링 개선 사항 정리

## 📋 목차
1. [문제 상황](#문제-상황)
2. [해결 방법](#해결-방법)
3. [수정된 파일](#수정된-파일)
4. [처리 결과](#처리-결과)
5. [핵심 개선 포인트](#핵심-개선-포인트)

---

## 🔴 문제 상황

### 1. 첨부파일 추출 실패
- **문제**: 강남구청 첨부파일이 추출되지 않음
- **원인**: 강남구청의 첨부파일 링크 패턴이 다른 지자체와 다름
- **링크 패턴**: `/file/1/get/{uuid}/download.do` 형식
- **기존**: `downloadBbsFile` 패턴만 확인 (성동구청 전용)

### 2. 파일명 추출 실패
- **문제**: 첨부파일 파일명 추출 시 파일 크기 정보가 포함됨
- **예시**: `2026년 강남구 생활임금 고시문.pdf [53.59 KB]`
- **원인**: 링크 텍스트 전체에서 파일명을 추출하여 파일 크기 정보도 함께 추출됨

### 3. 이미지 확대보기 링크 포함
- **문제**: "사진 확대보기" 같은 이미지 확대 링크가 첨부파일로 잘못 포함됨
- **원인**: 이미지 URL을 가리키는 링크가 첨부파일로 인식됨

---

## ✅ 해결 방법

### A. 첨부파일 링크 패턴 추가

**파일**: `crawling/src/main_content_extractor_revised.py`

#### 1) 강남구청 첨부파일 링크 패턴 추가

```python
# Check if href or link text indicates a file extension
is_attachment_link = (
    any(href_lower.endswith(ext) for ext in ATTACHMENT_EXTENSIONS) or
    any(link_text.endswith(ext) for ext in ATTACHMENT_EXTENSIONS) or
    'downloadBbsFile' in href_lower or  # 성동구청 첨부파일 다운로드 링크
    '/file/' in href_lower and '/download.do' in href_lower  # 강남구청 첨부파일 다운로드 링크 ✨ 추가
)
```

**처리 로직**:
- `/file/`과 `/download.do`가 모두 포함된 URL을 첨부파일 링크로 인식

### B. 파일명 추출 로직 개선

**파일**: `crawling/src/main_content_extractor_revised.py`

#### 1) 파일 크기 정보 제거 및 이미지 alt 속성 활용

```python
# 강남구청의 경우 링크 텍스트에서 파일명 추출 (파일 크기 제거)
if not filename and ('강남구청' in office or 'gangnam.go.kr' in url):
    link_text_full = link.get_text(strip=True)
    # 파일 크기 패턴 제거: [숫자 KB] 또는 [숫자 MB] 등
    filename = re.sub(r'\s*\[[\d.]+\s*(KB|MB|GB|bytes?)\]\s*$', '', link_text_full, flags=re.IGNORECASE)
    # 이미지 alt 속성에도 파일명이 있을 수 있음
    if not filename:
        img = link.find('img')
        if img:
            filename = img.get('alt', '').strip()
```

**처리 로직**:
1. 링크 텍스트에서 파일 크기 패턴 제거 (`[숫자 KB]`, `[숫자 MB]` 등)
2. 정규식을 사용하여 파일 크기 정보만 제거하고 파일명은 유지
3. 파일명을 찾지 못한 경우 이미지 `alt` 속성에서 추출 시도

### C. 이미지 확대보기 링크 필터링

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

---

## 📁 수정된 파일

### 1. `crawling/src/main_content_extractor_revised.py`

#### 수정된 함수
- `extract_static_content()`: requests 기반 정적 콘텐츠 추출
- `extract_selenium_content()`: Selenium 기반 동적 콘텐츠 추출

#### 주요 변경사항
1. **첨부파일 링크 패턴**에 `/file/.../download.do` 추가 (강남구청)
2. **강남구청 파일명 추출 로직** 추가 (파일 크기 제거, 이미지 alt 활용)
3. **이미지 확대보기 링크 필터링** 추가 (공통)

---

## 📊 처리 결과

### Before (수정 전)

```json
{
    "title": "2026년도 강남구 생활임금 안내",
    "date": "2025-11-05",
    "url": "https://www.gangnam.go.kr/board/B_000001/1076129/view.do?...",
    "office": "강남구청",
    "attachments": [],
    "content": "...",
    "extraction_status": "success"
}
```

**문제점**:
- 첨부파일이 추출되지 않음
- 첨부파일 링크 패턴을 인식하지 못함

### After (수정 후)

```json
{
    "title": "2026년도 강남구 생활임금 안내",
    "date": "2025-11-05",
    "url": "https://www.gangnam.go.kr/board/B_000001/1076129/view.do?...",
    "office": "강남구청",
    "attachments": [
        {
            "filename": "2026년 강남구 생활임금 고시문.pdf",
            "original_url": "https://www.gangnam.go.kr/file/1/get/83720009-f698-4dd0-9098-0c564aa1b97e/download.do",
            "local_path": null
        }
    ],
    "content": "...",
    "extraction_status": "success"
}
```

**개선점**:
- ✅ 첨부파일이 정상적으로 추출됨
- ✅ 파일명이 정확하게 추출됨 (파일 크기 정보 제외)
- ✅ 이미지 확대보기 링크는 제외됨

---

## 🎯 핵심 개선 포인트

### 1. 지자체별 링크 패턴 인식
- 성동구청: `downloadBbsFile` 패턴
- 강남구청: `/file/.../download.do` 패턴
- 각 지자체의 고유한 링크 패턴을 인식하여 첨부파일 추출

### 2. 파일명 정제 로직
- 정규식을 사용하여 파일 크기 정보 제거
- 이미지 `alt` 속성을 대체 파일명 소스로 활용
- 다양한 형태의 파일명 정보를 처리

### 3. 불필요한 링크 필터링
- 이미지 확대보기 링크는 실제 첨부파일이 아니므로 제외
- 키워드 기반 필터링으로 정확도 향상

---

## 🔄 처리 흐름도

```
강남구청 URL 감지
    ↓
첨부파일 링크 검색
    ├─ /file/.../download.do 패턴 확인
    └─ 링크 텍스트 확인
    ↓
이미지 확대보기 링크 필터링
    ├─ 키워드 확인 ("사진 확대보기" 등)
    └─ 포함 시 제외
    ↓
파일명 추출
    ├─ 링크 텍스트에서 파일 크기 제거
    ├─ 이미지 alt 속성 확인
    └─ 파일명 추출
    ↓
결과 반환 (첨부파일 목록)
```

---

## 📝 참고사항

### HTML 구조 예시

```html
<div class="bbs-view-file">
    <ul id="fileListCollap" class="view-file-list">
        <li id="file_li_1">
            <a href="/file/1/get/83720009-f698-4dd0-9098-0c564aa1b97e/download.do">
                <img src="/assets/images/icon/file_pdf.png" alt="2026년 강남구 생활임금 고시문.pdf"> 
                2026년 강남구 생활임금 고시문.pdf
                [53.59 KB]
            </a>
            <a href="/file/1/get/83720009-f698-4dd0-9098-0c564aa1b97e/preview.do" class="btn-preview">미리보기</a>
        </li>
    </ul>
</div>
```

### 주요 특징
- **링크 패턴**: `/file/{type}/get/{uuid}/download.do`
- **파일명 위치**: 링크 텍스트 또는 이미지 `alt` 속성
- **파일 크기**: `[숫자 KB]` 형식으로 링크 텍스트에 포함
- **이미지 아이콘**: 파일 타입에 따른 아이콘 이미지 포함

### 필터링되는 키워드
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

## ✅ 테스트 결과

### 성공 케이스
- ✅ 첨부파일 정상 추출
- ✅ 파일명 정확히 추출 (파일 크기 제외)
- ✅ 이미지 확대보기 링크 제외됨

### 적용 범위
- `extract_static_content()`: requests 기반 정적 페이지
- `extract_selenium_content()`: Selenium 기반 동적 페이지

---

**작성일**: 2025-11-06  
**작성자**: AI Assistant  
**버전**: 1.0

