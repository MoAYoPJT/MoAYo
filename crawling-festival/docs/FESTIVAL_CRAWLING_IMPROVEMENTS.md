# 행사소식 크롤링 개선 작업 정리

## 📋 목차
1. [작업 개요](#작업-개요)
2. [주요 개선 사항](#주요-개선-사항)
3. [파일 목록](#파일-목록)
4. [해결한 문제 및 해결 방법](#해결한-문제-및-해결-방법)
5. [사용 방법](#사용-방법)
6. [핵심 개선 포인트](#핵심-개선-포인트)

---

## 1. 작업 개요

본 문서는 행사소식 크롤링(`crawling-festival`) 관련 개선 작업을 정리합니다. 강남구청과 성동구청의 행사소식 페이지에서 본문과 첨부파일을 정확하게 추출하고, SQL 생성 및 업데이트 기능을 개선하는 작업을 수행했습니다.

---

## 2. 주요 개선 사항

### 2.1 본문 추출 개선
- **강남구청**: `.post-content` div의 내부 HTML만 추출 (div 태그 제외)
- **성동구청**: `.box_line.simple.operate` div의 내부 HTML만 추출 (div 태그 제외)
- 이미지 URL을 절대 경로로 자동 변환

### 2.2 첨부파일 추출 개선
- **강남구청**: `<!-- 첨부파일 -->` 주석 안의 `<a>` 태그에서만 추출
- `.bbs-view-file` 또는 `.view-file-list` 안의 링크만 추출

### 2.3 콘텐츠 처리 개선
- `summary`가 비어있으면 제목(`title`) 자동 사용
- hidden input과 이미지만 있는 경우에도 콘텐츠 정상 추출
- 썸네일 URL 자동 추출 (첫 번째 이미지)

### 2.4 SQL 생성 개선
- 행사소식용 `crawling_sites` 등록 SQL 생성
- `content_text`와 `thumbnail_url` 업데이트 SQL 생성
- `progrmNo` 기반 매칭 로직 추가 (성동구청)

---

## 3. 파일 목록

### 3.1 수정된 파일
- `crawling-festival/src/main_content_extractor_revised.py`
  - 강남구청/성동구청 본문 추출 로직 개선
  - 첨부파일 추출 로직 개선
  - summary 자동 생성 로직 추가

### 3.2 생성된 파일
- `crawling-festival/generate_update_content_sql.py`
  - JSON 파일에서 content와 thumbnail_url 업데이트 SQL 생성 스크립트
  
- `crawling-festival/update_announcements_content.sql`
  - announcements 테이블의 content_text와 thumbnail_url 업데이트 SQL

- `crawling-festival/insert_festival_crawling_sites.sql`
  - 행사소식용 crawling_sites 등록 SQL

### 3.3 개선된 파일
- `crawling-festival/generate_attachments_from_json.py`
  - `progrmNo` 기반 매칭 로직 추가 (성동구청)

---

## 4. 해결한 문제 및 해결 방법

### 4.1 강남구청 본문 추출 문제
**문제**: `.post-content` div 전체가 추출되어 불필요한 태그 포함  
**해결**: `decode_contents()` 메서드를 사용하여 div 태그를 제외하고 내부 HTML만 추출

```python
# 강남구청: .post-content div의 내부 HTML을 직접 추출
if ('강남구청' in office or 'gangnam.go.kr' in url) and content_element:
    html_content = content_element.decode_contents()
```

### 4.2 강남구청 첨부파일 추출 문제
**문제**: 페이지 전체에서 첨부파일 링크를 찾아 불필요한 링크 포함  
**해결**: `<!-- 첨부파일 -->` 주석을 찾아 그 이후의 HTML만 파싱하여 `.bbs-view-file` 또는 `.view-file-list` 안의 링크만 추출

```python
# 강남구청: 첨부파일은 <!-- 첨부파일 --> 주석 안의 a 태그에서 찾기
comment_pattern = r'<!--\s*첨부파일\s*-->'
comment_match = re.search(comment_pattern, original_html, re.IGNORECASE)
if comment_match:
    # 주석 이후의 HTML 부분만 파싱
    html_after_comment = original_html[comment_match.end():]
    file_list = comment_soup.select_one('.bbs-view-file, .view-file-list')
```

### 4.3 성동구청 본문 추출 문제
**문제**: `.box_line.type2`나 다른 영역까지 포함되어 추출  
**해결**: `.box_line.simple.operate` div의 내부 HTML만 추출하도록 수정

```python
# 성동구청: .box_line.simple.operate div의 내부 HTML을 직접 추출
elif ('성동구청' in office or 'sd.go.kr' in url) and content_element:
    if content_element.get('class') and 'box_line' in content_element.get('class') and 'simple' in content_element.get('class') and 'operate' in content_element.get('class'):
        html_content = content_element.decode_contents()
```

### 4.4 Summary 비어있는 문제
**문제**: `summary`가 `null`로 저장되는 경우 발생  
**해결**: `summary`가 비어있으면 제목(`title`)을 자동으로 사용

```python
# summary가 비어있으면 제목 사용
if not summary or len(summary.strip()) == 0:
    summary = notice.get('title', '')
```

### 4.5 Hidden Input과 이미지만 있는 경우
**문제**: hidden input과 이미지만 있을 때 콘텐츠를 못 가져오는 문제  
**해결**: hidden input의 `value`를 우선적으로 사용하고, 이미지만 있는 경우 처리 로직 개선

```python
# 강남구청: hidden input의 value도 확인 (우선적으로 사용)
if ('강남구청' in office or 'gangnam.go.kr' in url):
    hidden_input = soup.select_one('#content_main_text')
    if hidden_input and hidden_input.get('value'):
        hidden_text = hidden_input.get('value').strip()
        if hidden_text:
            temp_content = hidden_text
```

### 4.6 SQL 매칭 문제
**문제**: 성동구청 행사 페이지의 `progrmNo` 파라미터를 사용한 매칭이 안 됨  
**해결**: `generate_attachments_from_json.py`에서 `progrmNo` 기반 매칭 로직 추가

```python
if 'sd.go.kr' in current_url.lower():
    # 성동구청: progrmNo 추출 (bookingOnlineRcepDetail.do?progrmNo=647 형식)
    match = re.search(r'progrmno=(\d+)', current_url.lower())
    if match:
        progrm_no = match.group(1)
        where_condition = f"LOWER(origin_url) LIKE '%progrmno={progrm_no}%' AND LOWER(origin_url) LIKE '%sd.go.kr%'"
```

### 4.7 썸네일 추출 문제
**문제**: 썸네일이 사라지는 문제  
**해결**: `html_content`에서 첫 번째 `img` 태그의 `src`를 추출하여 썸네일로 사용

```python
# thumbnail_url 추출 (content에서 첫 번째 img 태그의 src)
if html_content:
    html_soup = BeautifulSoup(html_content, 'lxml')
    first_img = html_soup.find('img')
    if first_img and first_img.get('src'):
        img_src = first_img.get('src')
        # 상대 경로인 경우 절대 경로로 변환
        if img_src and not img_src.startswith('http'):
            thumbnail_url = urljoin(url, img_src)
```

---

## 5. 사용 방법

### 5.1 크롤링 실행
```bash
cd crawling-festival
python run_crawling.py
```

### 5.2 SQL 생성
```bash
# announcements INSERT SQL 생성
python generate_announcements_from_json.py

# attachments INSERT SQL 생성
python generate_attachments_from_json.py

# content와 thumbnail_url 업데이트 SQL 생성
python generate_update_content_sql.py
```

### 5.3 SQL 실행 순서
1. `insert_festival_crawling_sites.sql` - 행사소식용 crawling_sites 등록
2. `insert_announcements.sql` - announcements 데이터 삽입
3. `insert_attachments.sql` - attachments 데이터 삽입
4. `update_announcements_content.sql` - content_text와 thumbnail_url 업데이트

---

## 6. 핵심 개선 포인트

### 6.1 본문 추출 정확도 향상
- **이전**: 전체 div 태그 포함하여 추출
- **개선**: 내부 HTML만 추출하여 불필요한 태그 제거
- **효과**: 프론트엔드에서 렌더링 시 깔끔한 HTML 구조

### 6.2 첨부파일 추출 정확도 향상
- **이전**: 페이지 전체에서 링크 검색
- **개선**: 주석 기반으로 특정 영역만 검색
- **효과**: 불필요한 링크 제거, 정확한 첨부파일 추출

### 6.3 데이터 완성도 향상
- **이전**: summary가 null인 경우 발생
- **개선**: summary가 비어있으면 제목 자동 사용
- **효과**: 모든 항목에 summary 정보 보장

### 6.4 SQL 매칭 정확도 향상
- **이전**: URL 전체 매칭만 사용
- **개선**: 사이트별 특화 매칭 로직 (progrmNo, board ID 등)
- **효과**: 매칭 실패율 감소, 데이터 정확도 향상

### 6.5 썸네일 자동 추출
- **이전**: 썸네일이 수동으로 설정되어야 함
- **개선**: 본문의 첫 번째 이미지를 자동으로 썸네일로 사용
- **효과**: 모든 항목에 썸네일 정보 자동 제공

---

## 7. 처리 흐름도

```
1. 크롤링 실행 (run_crawling.py)
   ↓
2. JSON 파일 생성 (extracted_contents_with_content.json)
   ↓
3. SQL 생성
   ├─ generate_announcements_from_json.py → insert_announcements.sql
   ├─ generate_attachments_from_json.py → insert_attachments.sql
   └─ generate_update_content_sql.py → update_announcements_content.sql
   ↓
4. 데이터베이스에 적용
   ├─ insert_festival_crawling_sites.sql (행사소식 사이트 등록)
   ├─ insert_announcements.sql (공지사항 삽입)
   ├─ insert_attachments.sql (첨부파일 삽입)
   └─ update_announcements_content.sql (콘텐츠 및 썸네일 업데이트)
```

---

## 8. 참고 사항

### 8.1 대상 사이트
- **강남구청**: `https://www.gangnam.go.kr/board/B_000045/list.do?mid=ID05_040103`
- **성동구청**: `https://www.sd.go.kr/main/selectTnOnlineRceptListU.do?key=4169`

### 8.2 데이터 타입
- `announcement_type`: `FESTIVAL` (행사소식)
- `location`: 행정구역코드 (예: `1120000000` - 성동구, `1168000000` - 강남구)

### 8.3 주의사항
- SQL 실행 시 트랜잭션(`BEGIN; ... COMMIT;`)으로 묶여 있어 원자성 보장
- 중복 삽입 방지를 위해 `WHERE NOT EXISTS` 절 사용
- URL 매칭은 대소문자 구분 없이 `LOWER()` 함수 사용

---

## 9. 향후 개선 방향

1. **에러 처리 강화**: 크롤링 실패 시 재시도 로직 추가
2. **성능 최적화**: 대량 데이터 처리 시 배치 처리 개선
3. **로깅 개선**: 더 상세한 로그 기록 및 모니터링
4. **테스트 자동화**: 크롤링 결과 검증 자동화

---

**작성일**: 2025-11-07  
**작성자**: AI Assistant  
**버전**: 1.0

