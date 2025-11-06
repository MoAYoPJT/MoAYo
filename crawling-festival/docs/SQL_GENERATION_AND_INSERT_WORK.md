# SQL 생성 및 데이터 삽입 작업 정리

## 📋 목차

1. [작업 개요](#작업-개요)
2. [생성된 파일](#생성된-파일)
3. [해결한 문제들](#해결한-문제들)
4. [주요 기능](#주요-기능)
5. [최종 결과](#최종-결과)
6. [사용 방법](#사용-방법)
7. [핵심 개선 포인트](#핵심-개선-포인트)

---

## 📝 작업 개요

`data/extracted_contents_with_content.json` 파일에서 announcements와 attachments 데이터를 추출하여 SQL INSERT 문을 생성하고, 데이터베이스에 삽입하는 작업을 수행했습니다.

**작업 기간**: 2025-11-06  
**작업 목표**: JSON 데이터를 SQL로 변환하여 데이터베이스에 안전하게 삽입

---

## 📁 생성된 파일

### Python 스크립트

#### 1. `generate_announcements_from_json.py`
- **목적**: `data/extracted_contents_with_content.json`에서 announcements 데이터 추출
- **출력**: `insert_announcements.sql`
- **주요 기능**:
  - `extraction_status`가 'error' 또는 'failed'인 항목 제외
  - 동적 `crawling_site_id` 서브쿼리 생성
  - `content_hash` MD5 해시 생성
  - 날짜 파싱 (다양한 형식 지원)
  - `location` 코드 매핑

#### 2. `generate_attachments_from_json.py`
- **목적**: `data/extracted_contents_with_content.json`에서 attachments 데이터 추출
- **출력**: `insert_attachments.sql`
- **주요 기능**:
  - `announcement_id`를 `origin_url` 패턴으로 동적 매칭
  - `INSERT ... SELECT` 방식으로 생성
  - `NOT EXISTS` 조건 자동 추가
  - `file_url` 기반 중복 방지

### SQL 파일

#### 1. `insert_announcements.sql`
- **내용**: announcements 테이블 INSERT 문
- **특징**: 동적 서브쿼리로 `crawling_site_id` 매칭

#### 2. `insert_attachments.sql`
- **내용**: 총 28개의 attachments 데이터 INSERT 문
- **특징**:
  - `INSERT ... SELECT` 방식 사용
  - `NOT EXISTS` 조건으로 중복 방지
  - `BEGIN/COMMIT` 트랜잭션으로 묶음

---

## 🔴 해결한 문제들

### 문제 1: SQL 구문 오류

**증상**:
- Trailing comma 오류: 마지막 `VALUES` 절에 세미콜론 대신 쉼표
- `CURRENT TIMESTAMP` vs `CURRENT_TIMESTAMP` 오타

**해결**:
- 올바른 구문으로 수정
- Python 스크립트에서 마지막 항목 처리 로직 개선

### 문제 2: NULL 값 문제

**증상**:
- `announcement_id` 서브쿼리가 NULL 반환
- `NOT NULL` 제약조건 위반으로 전체 INSERT 실패

**해결**:
- `INSERT ... SELECT` 방식으로 변경
- 매칭 실패 시 해당 행만 건너뛰도록 개선

**코드 예시**:
```sql
-- 변경 전 (VALUES 방식)
INSERT INTO attachments (...) VALUES
    ((SELECT id FROM ...), 'url', 'name', CURRENT_TIMESTAMP),
    ((SELECT id FROM ...), 'url2', 'name2', CURRENT_TIMESTAMP);

-- 변경 후 (INSERT ... SELECT 방식)
INSERT INTO attachments (...) 
SELECT id, 'url', 'name', CURRENT_TIMESTAMP
FROM announcements 
WHERE ... AND NOT EXISTS (...)
LIMIT 1;

INSERT INTO attachments (...) 
SELECT id, 'url2', 'name2', CURRENT_TIMESTAMP
FROM announcements 
WHERE ... AND NOT EXISTS (...)
LIMIT 1;
```

### 문제 3: 대소문자 매칭 문제

**증상**:
- `origin_url LIKE '%www.sd.go.kr%'` 매칭 실패
- PostgreSQL은 기본적으로 대소문자를 구분

**해결**:
- `LOWER(origin_url) LIKE '%sd.go.kr%'` 적용
- 모든 URL 매칭 조건에 `LOWER()` 함수 적용

**코드 예시**:
```sql
-- 변경 전
WHERE origin_url LIKE '%www.sd.go.kr%'

-- 변경 후
WHERE LOWER(origin_url) LIKE '%sd.go.kr%'
```

### 문제 4: 도메인 패턴 문제

**증상**:
- `'%www.sd.go.kr%'` 패턴이 일부 URL과 매칭 실패
- `www`가 없는 URL도 존재

**해결**:
- `'%sd.go.kr%'`로 변경하여 더 넓은 범위 매칭
- `www` 유무와 관계없이 매칭 가능

**코드 예시**:
```sql
-- 변경 전
WHERE LOWER(origin_url) LIKE '%www.sd.go.kr%'

-- 변경 후
WHERE LOWER(origin_url) LIKE '%sd.go.kr%'
```

### 문제 5: 중복 삽입 문제

**증상**:
- 이미 존재하는 데이터 재삽입 시도
- UNIQUE 제약조건 위반 가능성

**해결**:
- `NOT EXISTS` 조건 추가
- `file_url` 기반 중복 체크

**코드 예시**:
```sql
INSERT INTO attachments (...) 
SELECT id, 'url', 'name', CURRENT_TIMESTAMP
FROM announcements 
WHERE LOWER(origin_url) LIKE '%nttno=353384%' 
  AND LOWER(origin_url) LIKE '%sd.go.kr%'
  AND NOT EXISTS (
    SELECT 1 FROM attachments
    WHERE file_url = 'url'
  )
LIMIT 1;
```

### 문제 6: 전체 INSERT 실패 문제

**증상**:
- 하나의 행 실패 시 전체 실패
- `VALUES` 절에서 하나라도 NULL이면 전체 실패

**해결**:
- 각 행을 개별 `INSERT ... SELECT` 문으로 분리
- 하나의 행이 실패해도 다른 행은 삽입됨

### 문제 7: 트랜잭션 문제

**증상**:
- DBeaver에서 Auto-commit 모드로 인해 트랜잭션 인식 실패
- "there is no transaction in progress" 메시지

**해결**:
- `BEGIN/COMMIT`으로 트랜잭션 명시적으로 묶음
- 모든 INSERT가 성공하거나 모두 롤백되도록 보장

**코드 예시**:
```sql
BEGIN;

-- 모든 INSERT 문들...

COMMIT;
```

### 문제 8: 프론트엔드 다운로드 문제

**증상**:
- 첨부파일 다운로드 버튼 클릭 시 다운로드 안 됨
- `window.open()`으로 새 창만 열림

**해결**:
- `<a>` 태그로 변경하여 하이퍼링크 방식으로 동작
- `target="_blank"`로 새 탭에서 열리도록 설정

**코드 예시**:
```tsx
// 변경 전
onClick={() => window.open(attachment.file_url, '_blank')}

// 변경 후
<Box
  as="a"
  href={attachment.file_url}
  target="_blank"
  rel="noopener noreferrer"
>
  ...
</Box>
```

---

## 🎯 주요 기능

### `generate_announcements_from_json.py`

#### 1. 필터링 및 검증
- `extraction_status` 필터링 (error/failed 제외)
- 필수 필드 검증 (url, title, office)
- `crawling_site_id` 서브쿼리 검증

#### 2. 동적 서브쿼리 생성
- 성동구청: `LOWER(crawlsite_url) LIKE '%sd.go.kr%'`
- 강남구청: `LOWER(crawlsite_url) LIKE '%gangnam.go.kr%'`
- 서울시청: `LOWER(crawlsite_url) LIKE '%seoul.go.kr%'`

#### 3. 데이터 변환
- `content_hash`: MD5 해시 생성
- 날짜 파싱: 다양한 형식 지원 (`YYYY-MM-DD`, `YYYY-MM-DD HH:MM:SS` 등)
- `location` 코드 매핑

### `generate_attachments_from_json.py`

#### 1. 동적 매칭 로직
- **성동구청**: `nttNo` 파라미터 추출
  ```python
  # file_url에서 nttNo 추출
  match = re.search(r'nttno=(\d+)', file_url.lower())
  # origin_url에서 매칭
  WHERE LOWER(origin_url) LIKE '%nttno={ntt_no}%' AND LOWER(origin_url) LIKE '%sd.go.kr%'
  ```

- **강남구청**: board ID 추출
  ```python
  # origin_url에서 board ID 추출
  match = re.search(r'/(\d+)/view\.do', current_url.lower())
  # origin_url에서 매칭
  WHERE LOWER(origin_url) LIKE '%/{board_id}/view.do%' AND LOWER(origin_url) LIKE '%gangnam.go.kr%'
  ```

- **서울시청**: category/archive ID 추출
  ```python
  # origin_url에서 category/archive 추출
  match = re.search(r'/(\w+)/archives/(\d+)', current_url.lower())
  # origin_url에서 매칭
  WHERE LOWER(origin_url) LIKE '%/{category}/archives/{archive_id}%' AND LOWER(origin_url) LIKE '%seoul.go.kr%'
  ```

#### 2. SQL 생성 방식
- `INSERT ... SELECT` 방식으로 생성
- `NOT EXISTS` 조건 자동 추가
- 각 행을 개별 INSERT 문으로 분리

---

## 📊 최종 결과

### `insert_announcements.sql`
- ✅ 성공적으로 생성 및 실행
- ✅ announcements 데이터 삽입 완료

### `insert_attachments.sql`
- ✅ 총 28개 attachments 데이터 삽입 완료
  - 성동구청: 18개
  - 강남구청: 9개
  - 서울시청: 1개
- ✅ 모든 `announcement_id` 정상 매칭
- ✅ 중복 없이 삽입 완료

**삽입된 데이터 예시**:
```
ID  | announcement_id | file_url                                                    | file_name
----|-----------------|-------------------------------------------------------------|----------------------------------------
31  | 108             | https://www.sd.go.kr/main/downloadBbsFile.do?...           | MBN서울마라톤 교통통제 안내 전단지.pdf
32  | 109             | https://www.sd.go.kr/main/downloadBbsFile.do?...           | 2025년 제14차 건축위원회 명단 （공개）.pdf
...
48  | 118             | http://www.gangnam.go.kr/file/1/get/.../download.do        | 2026년 강남구 생활임금 고시문.pdf
...
58  | 132             | https://news.seoul.go.kr/env/files/2025/11/...xlsx        | 690c2194f00b03.16783273.xlsx
```

---

## 🚀 사용 방법

### 1. SQL 파일 생성

```bash
# announcements SQL 생성
python generate_announcements_from_json.py

# attachments SQL 생성
python generate_attachments_from_json.py
```

### 2. DBeaver에서 실행

#### `insert_announcements.sql` 실행
1. DBeaver에서 파일 열기
2. "Execute SQL Script" 버튼 클릭 또는 `Ctrl + Alt + X`
3. 실행 결과 확인

#### `insert_attachments.sql` 실행
1. DBeaver에서 파일 열기
2. "Execute SQL Script" 버튼 클릭 또는 `Ctrl + Alt + X`
3. 트랜잭션으로 묶여 있어 모든 INSERT가 성공하거나 모두 롤백됨
4. 실행 결과 확인

### 3. 실행 결과 확인

```sql
-- announcements 개수 확인
SELECT COUNT(*) FROM announcements;

-- attachments 개수 확인
SELECT COUNT(*) FROM attachments;

-- 특정 announcement의 attachments 확인
SELECT a.*, att.file_name, att.file_url
FROM announcements a
LEFT JOIN attachments att ON a.id = att.announcement_id
WHERE a.id = 108;
```

---

## 🎯 핵심 개선 포인트

### 1. 동적 서브쿼리
- 하드코딩된 ID 대신 URL 패턴 기반 매칭
- 지자체별 고유 패턴 인식
- 확장 가능한 구조

### 2. 대소문자 무시 매칭
- `LOWER()` 함수로 안정적인 매칭
- 다양한 URL 형식 지원

### 3. 중복 방지
- `NOT EXISTS` 조건으로 안전한 삽입
- `file_url` 기반 중복 체크

### 4. 트랜잭션 보장
- `BEGIN/COMMIT`으로 원자성 보장
- 모든 INSERT가 성공하거나 모두 롤백

### 5. 오류 처리
- 필터링 및 검증 로직 추가
- 매칭 실패 시 해당 행만 건너뛰기

### 6. 개별 INSERT 분리
- `INSERT ... SELECT` 방식으로 각 행을 개별 처리
- 하나의 행 실패가 전체에 영향 주지 않음

---

## 🔄 처리 흐름도

```
JSON 파일 읽기
    ↓
데이터 추출 및 검증
    ├─ extraction_status 필터링
    ├─ 필수 필드 검증
    └─ crawling_site_id 서브쿼리 생성
    ↓
SQL 생성
    ├─ announcements: VALUES 방식
    └─ attachments: INSERT ... SELECT 방식
    ↓
중복 체크 조건 추가
    └─ NOT EXISTS 조건 추가
    ↓
트랜잭션 묶기
    └─ BEGIN/COMMIT 추가
    ↓
SQL 파일 저장
    ↓
DBeaver에서 실행
    ↓
데이터 삽입 완료
```

---

## 📝 참고사항

### URL 패턴 예시

#### 성동구청
- **origin_url**: `https://www.sd.go.kr/main/selectBbsNttView.do?bbsNo=183&nttNo=353384&...`
- **file_url**: `https://www.sd.go.kr/main/downloadBbsFile.do?key=1472&atchmnflNo=304050&bbsNo=183&nttNo=353384`
- **매칭 조건**: `LOWER(origin_url) LIKE '%nttno=353384%' AND LOWER(origin_url) LIKE '%sd.go.kr%'`

#### 강남구청
- **origin_url**: `http://www.gangnam.go.kr/board/B_000001/1076129/view.do?mid=ID05_040101`
- **file_url**: `http://www.gangnam.go.kr/file/1/get/83720009-f698-4dd0-9098-0c564aa1b97e/download.do`
- **매칭 조건**: `LOWER(origin_url) LIKE '%/1076129/view.do%' AND LOWER(origin_url) LIKE '%gangnam.go.kr%'`

#### 서울시청
- **origin_url**: `https://news.seoul.go.kr/env/archives/565170`
- **file_url**: `https://news.seoul.go.kr/env/files/2025/11/690c2194f00b03.16783273.xlsx`
- **매칭 조건**: `LOWER(origin_url) LIKE '%/env/archives/565170%' AND LOWER(origin_url) LIKE '%seoul.go.kr%'`

### 주의사항

1. **트랜잭션 모드**: DBeaver에서 Auto-commit 모드를 끄는 것이 좋습니다.
2. **중복 실행**: `NOT EXISTS` 조건이 있어도 중복 실행 시 불필요한 쿼리가 실행됩니다.
3. **URL 변경**: 원본 사이트의 URL 구조가 변경되면 매칭 로직 수정이 필요합니다.

---

## ✅ 테스트 결과

### 성공 케이스
- ✅ announcements 데이터 정상 삽입
- ✅ attachments 데이터 28개 모두 정상 삽입
- ✅ 모든 `announcement_id` 정상 매칭
- ✅ 중복 없이 삽입 완료
- ✅ 트랜잭션 정상 작동

### 적용 범위
- `generate_announcements_from_json.py`: announcements SQL 생성
- `generate_attachments_from_json.py`: attachments SQL 생성
- `insert_announcements.sql`: announcements 데이터 삽입
- `insert_attachments.sql`: attachments 데이터 삽입

---

## 🔧 프론트엔드 개선 사항

### 첨부파일 다운로드 링크 수정

**파일**: `frontend/src/components/features/detail/AttachmentList.tsx`

**변경 사항**:
- `window.open()` 방식에서 `<a>` 태그 방식으로 변경
- 하이퍼링크처럼 동작하여 다운로드 가능

**코드 예시**:
```tsx
// 변경 전
<HStack onClick={() => window.open(attachment.file_url, '_blank')}>
  ...
</HStack>

// 변경 후
<Box
  as="a"
  href={attachment.file_url}
  target="_blank"
  rel="noopener noreferrer"
>
  <HStack>
    ...
  </HStack>
</Box>
```

---

**작성일**: 2025-11-06  
**작성자**: AI Assistant  
**버전**: 1.0

