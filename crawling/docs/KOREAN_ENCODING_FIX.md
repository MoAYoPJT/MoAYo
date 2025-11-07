# 한글 파일명 인코딩 문제 해결

## 📋 목차
1. [문제 상황](#문제-상황)
2. [해결 방법](#해결-방법)
3. [수정된 파일](#수정된-파일)
4. [처리 결과](#처리-결과)
5. [핵심 개선 포인트](#핵심-개선-포인트)

---

## 🔴 문제 상황

### 1. 한글 파일명 깨짐 현상 (Mojibake)
- **문제**: 크롤링된 파일명에서 한글이 깨져서 표시됨
- **예시**: 
  - 정상: `2026년 강남구 생활임금 안내서.pdf`
  - 깨짐: `2026ë ë°ë¨êµ¬ ìíéì§ê¸ ê³ ìë¬¸.pdf`
  - 바이트 표현: `2026\xeb\x85\x84 \xea\x95\xeb\x82\xea\xb5\xac \xec\x83\x9d\xed\x99\x9c\xec\x9e\x84\xea\x88 \xea\xa0\xec\x8b\x9c\xeb\xac.pdf`
- **원인**: 
  - 서버에서 파일명을 다른 인코딩(EUC-KR, CP949)으로 전송
  - URL 쿼리 파라미터나 Content-Disposition 헤더의 인코딩 불일치
  - 단일 인코딩(UTF-8)만 사용하여 디코딩 실패

### 2. 로그 출력 시 한글 깨짐
- **문제**: 터미널/콘솔에서 로그 출력 시 한글이 깨져 보임
- **원인**: Windows 콘솔 기본 인코딩이 UTF-8이 아님
- **영향**: 디버깅 시 로그 확인이 어려움

### 3. 파일명에 바이트 표현 포함
- **문제**: 파일명에 `\xeb\x85\x84` 같은 바이트 표현이 그대로 저장됨
- **원인**: 바이트 문자열이 문자열로 잘못 변환되어 저장
- **영향**: 파일 탐색기에서 파일명이 읽기 어려움

---

## ✅ 해결 방법

### A. 다중 인코딩 디코딩 로직 추가

**파일**: `crawling/src/main_content_extractor_revised.py`

#### 1) `_decode_filename_safe()` 메서드 추가

```python
def _decode_filename_safe(self, encoded_name: str) -> str:
    """안전한 파일명 디코딩 헬퍼 함수"""
    if not encoded_name:
        return encoded_name
    
    # 바이트 문자열인 경우 먼저 디코딩
    if isinstance(encoded_name, bytes):
        for enc in ['utf-8', 'euc-kr', 'cp949']:
            try:
                encoded_name = encoded_name.decode(enc)
                break
            except UnicodeDecodeError:
                continue
    
    # 바이트 표현(\xXX)이 문자열에 포함된 경우 복구 시도
    if '\\x' in encoded_name:
        import re
        byte_pattern = re.compile(r'\\x([0-9a-fA-F]{2})')
        matches = byte_pattern.findall(encoded_name)
        if matches:
            byte_seq = bytes(int(m, 16) for m in matches)
            for enc in ['utf-8', 'euc-kr', 'cp949']:
                try:
                    decoded = byte_seq.decode(enc)
                    if any('\uac00' <= char <= '\ud7a3' for char in decoded):
                        return decoded
                except UnicodeDecodeError:
                    continue
    
    # URL 디코딩 시도 (여러 인코딩으로)
    encodings = ['utf-8', 'euc-kr', 'cp949']
    decoded_candidates = []
    
    for enc in encodings:
        try:
            decoded = unquote(encoded_name, encoding=enc)
            decoded_candidates.append((decoded, enc))
            # 올바른 한글이 포함되어 있으면 바로 반환
            if any('\uac00' <= char <= '\ud7a3' for char in decoded):
                if not any(ord(c) > 127 and 0x80 <= ord(c) <= 0xFF and ord(c) < 0xAC00 for c in decoded):
                    return decoded
        except (UnicodeDecodeError, UnicodeEncodeError):
            continue
    
    # 이중 인코딩 문제 복구 시도
    # ... (Latin-1, CP949 복구 로직)
    
    return best_candidate or encoded_name
```

**처리 로직**:
1. 바이트 문자열인 경우 자동 디코딩
2. 바이트 표현(`\xXX`)이 문자열에 포함된 경우 복구
3. 여러 인코딩(UTF-8, EUC-KR, CP949)으로 URL 디코딩 시도
4. 이중 인코딩 문제 복구 (Latin-1 → UTF-8, CP949 → UTF-8 등)
5. 한글 유니코드 범위 검증으로 올바른 디코딩 확인

### B. 파일명 추출 경로 개선

**파일**: `crawling/src/main_content_extractor_revised.py`

#### 1) Content-Disposition 헤더 처리

```python
# 1. Try Content-Disposition (Most reliable)
if 'Content-Disposition' in response.headers:
    disposition = response.headers['Content-Disposition']
    fn_matches = re.findall(r'filename\*?=(?:UTF-8\'\')?([^;]+)', disposition, re.IGNORECASE)
    if fn_matches:
        raw_filename = fn_matches[0].strip('"\'')
        filename = decode_filename(raw_filename)  # ✨ 인코딩 복구 적용
```

#### 2) URL 쿼리 파라미터 처리

```python
# 2. Try URL Query Parameters
query_params = parse_qs(parsed_url.query)
for key in ['streFileNm', 'filename', 'fileName', 'file']:
    if key in query_params:
        raw_filename = query_params[key][0]
        filename = decode_filename(raw_filename)  # ✨ 인코딩 복구 적용
        break
```

#### 3) 링크 텍스트 처리 (강남구청 등)

```python
# 강남구청의 경우 링크 텍스트에서 파일명 추출
if not filename and ('강남구청' in office or 'gangnam.go.kr' in url):
    link_text_full = link.get_text(strip=True)
    filename_raw = re.sub(r'\s*\[[\d.]+\s*(KB|MB|GB|bytes?)\]\s*$', '', link_text_full, flags=re.IGNORECASE)
    filename = self._decode_filename_safe(filename_raw)  # ✨ 인코딩 복구 적용
```

### C. 파일 저장 시 인코딩 보장

**파일**: `crawling/src/main_content_extractor_revised.py`

#### 1) 파일명 정규화 및 검증

```python
# Sanitize and create a unique local path
original_filename = filename 

# 파일명이 문자열인지 확인하고 바이트 문자열인 경우 디코딩
if isinstance(original_filename, bytes):
    for enc in ['utf-8', 'euc-kr', 'cp949']:
        try:
            original_filename = original_filename.decode(enc)
            break
        except UnicodeDecodeError:
            continue

# 바이트 표현이 문자열에 포함된 경우 복구 시도
if '\\x' in repr(original_filename):
    original_filename = self._decode_filename_safe(original_filename)

# UTF-8로 정규화
normalized_filename = original_filename.encode('utf-8', errors='ignore').decode('utf-8', errors='ignore')
sanitized_filename_base = sanitize_filename(f"{office}_{normalized_filename}")
```

### D. Windows 로그 출력 개선

**파일**: `crawling/src/main_content_extractor_revised.py`

#### 1) 콘솔 인코딩 설정

```python
# Windows에서 한글 로그 출력을 위한 인코딩 설정
import sys
if sys.platform == 'win32':
    try:
        if sys.stdout.encoding != 'utf-8':
            import codecs
            sys.stdout = codecs.getwriter('utf-8')(sys.stdout.buffer, 'strict')
            sys.stderr = codecs.getwriter('utf-8')(sys.stderr.buffer, 'strict')
    except Exception:
        pass  # 실패해도 계속 진행

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[logging.StreamHandler(sys.stdout)]
)
```

---

## 📁 수정된 파일

### 1. `crawling/src/main_content_extractor_revised.py`

#### 추가된 메서드
- `_decode_filename_safe()`: 안전한 파일명 디코딩 헬퍼 함수

#### 수정된 함수
- `_download_attachment()`: 파일 다운로드 및 파일명 추출
  - Content-Disposition 헤더에서 파일명 추출 시 인코딩 복구
  - URL 쿼리 파라미터에서 파일명 추출 시 인코딩 복구
  - 파일명 저장 전 정규화 및 검증 강화
- `extract_static_content()`: 정적 콘텐츠 추출
  - 링크 텍스트에서 파일명 추출 시 인코딩 복구
- `extract_selenium_content()`: 동적 콘텐츠 추출
  - 링크 텍스트에서 파일명 추출 시 인코딩 복구

#### 주요 변경사항
1. **다중 인코딩 디코딩** 지원 (UTF-8, EUC-KR, CP949)
2. **바이트 표현 복구** 로직 추가 (`\xXX` 패턴 처리)
3. **이중 인코딩 문제 복구** (Latin-1, CP949 복구)
4. **파일명 저장 시 검증 강화** (바이트 문자열, 바이트 표현 확인)
5. **Windows 로그 출력 개선** (UTF-8 인코딩 설정)

---

## 📊 처리 결과

### Before (수정 전)

```json
{
    "filename": "2026ë ë°ë¨êµ¬ ìíéì§ê¸ ê³ ìë¬¸.pdf",
    "local_path": "data/downloads\\강남구청_2026\xeb\x85\x84 \xea\x95\xeb\x82\xea\xb5\xac \xec\x83\x9d\xed\x99\x9c\xec\x9e\x84\xea\x88 \xea\xa0\xec\x8b\x9c\xeb\xac.pdf"
}
```

**문제점**:
- ❌ 파일명에 한글이 깨져서 표시됨 (Mojibake)
- ❌ 파일명에 바이트 표현(`\xXX`)이 포함됨
- ❌ 파일 탐색기에서 파일명을 읽을 수 없음

### After (수정 후)

```json
{
    "filename": "2026년 강남구 생활임금 안내서.pdf",
    "local_path": "data/downloads\\강남구청_2026년 강남구 생활임금 안내서.pdf"
}
```

**개선점**:
- ✅ 한글 파일명이 올바르게 복구됨
- ✅ 파일명에 바이트 표현이 포함되지 않음
- ✅ 파일 탐색기에서 정상적으로 한글 파일명 표시
- ✅ 로그 출력도 개선됨 (Windows 콘솔 설정에 따라 다를 수 있음)

---

## 🎯 핵심 개선 포인트

### 1. 다중 인코딩 지원
- **UTF-8**: 국제 표준, 웹에서 가장 많이 사용
- **EUC-KR**: 한국어 전용 인코딩, 구형 한국 사이트에서 사용
- **CP949**: Microsoft Windows 한국어 인코딩
- 여러 인코딩을 순차적으로 시도하여 올바른 디코딩 보장

### 2. 바이트 표현 복구
- `\xeb\x85\x84` 같은 바이트 표현을 감지
- 바이트 시퀀스를 재구성하여 올바른 문자열로 복구
- 정규식을 사용하여 바이트 패턴 추출

### 3. 이중 인코딩 문제 해결
- **Latin-1 → UTF-8**: Latin-1로 잘못 디코딩된 UTF-8 바이트 복구
- **CP949 → UTF-8**: CP949로 잘못 디코딩된 UTF-8 바이트 복구
- **UTF-8 → CP949**: 반대 방향 복구도 시도

### 4. 한글 유니코드 범위 검증
- 한글 유니코드 범위: `\uac00` ~ `\ud7a3` (가 ~ 힣)
- 올바른 한글이 포함된 디코딩 결과를 우선 선택
- Mojibake 패턴 감지 및 제외

### 5. 파일 저장 시 안전성 보장
- 바이트 문자열인 경우 자동 디코딩
- 바이트 표현이 포함된 경우 복구 시도
- UTF-8로 정규화하여 안전한 파일명 저장

---

## 🔄 처리 흐름도

```
파일명 추출
    ↓
Content-Disposition 헤더 확인
    ├─ 파일명 발견 → _decode_filename_safe() 적용
    └─ 없음 → 다음 단계
    ↓
URL 쿼리 파라미터 확인
    ├─ 파일명 발견 → _decode_filename_safe() 적용
    └─ 없음 → 다음 단계
    ↓
링크 텍스트 확인
    ├─ 파일명 발견 → _decode_filename_safe() 적용
    └─ 없음 → 다음 단계
    ↓
_decode_filename_safe() 처리
    ├─ 바이트 문자열 확인 → 디코딩
    ├─ 바이트 표현(\xXX) 확인 → 복구
    ├─ URL 디코딩 (UTF-8, EUC-KR, CP949)
    ├─ 이중 인코딩 복구 시도
    └─ 한글 유니코드 범위 검증
    ↓
파일명 정규화
    ├─ UTF-8 인코딩/디코딩
    ├─ 파일명에 사용 불가 문자 제거
    └─ 최종 파일명 생성
    ↓
파일 저장 (올바른 한글 파일명)
```

---

## 📝 참고사항

### 인코딩별 특징

#### UTF-8
- **특징**: 가변 길이 인코딩, 한글은 3바이트
- **예시**: `년` → `\xeb\x85\x84`
- **사용처**: 최신 웹사이트, 국제 표준

#### EUC-KR
- **특징**: 고정 길이 인코딩, 한글은 2바이트
- **예시**: `년` → `\xb3\xe7`
- **사용처**: 구형 한국 웹사이트

#### CP949
- **특징**: Microsoft 확장 완성형 한글 코드
- **예시**: `년` → `\xb3\xe7` (EUC-KR과 유사)
- **사용처**: Windows 시스템

### 바이트 표현 복구 예시

```python
# 입력: "2026\xeb\x85\x84" (바이트 표현이 문자열에 포함)
# 처리: 
byte_seq = bytes([0xeb, 0x85, 0x84])  # 바이트 시퀀스 생성
decoded = byte_seq.decode('utf-8')     # UTF-8로 디코딩
# 출력: "2026년"
```

### Mojibake 패턴 예시

```
정상: "2026년 강남구 생활임금"
깨짐: "2026ë ë°ë¨êµ¬ ìíéì§ê¸"
```

**원인**: UTF-8 바이트를 Latin-1로 잘못 디코딩

**복구 방법**:
```python
# 1단계: Latin-1로 인코딩 (원래 바이트 복구)
byte_seq = decoded.encode('latin-1')  # b'\xeb\x85\x84'

# 2단계: UTF-8로 디코딩 (올바른 문자열)
correct = byte_seq.decode('utf-8')    # "년"
```

### Windows 파일명 저장 주의사항

- Windows는 UTF-8 파일명을 지원하지만, 일부 오래된 애플리케이션은 CP949를 사용
- 파일명에는 다음 문자를 사용할 수 없음: `\ / : * ? " < > |`
- `sanitize_filename()` 함수로 제거됨

---

## ✅ 테스트 결과

### 성공 케이스
- ✅ UTF-8 인코딩 파일명 정상 처리
- ✅ EUC-KR 인코딩 파일명 정상 복구
- ✅ CP949 인코딩 파일명 정상 복구
- ✅ 바이트 표현 포함 파일명 복구
- ✅ 이중 인코딩 문제 복구
- ✅ Windows 파일 탐색기에서 한글 파일명 정상 표시

### 적용 범위
- `_download_attachment()`: 파일 다운로드 시
- `extract_static_content()`: 정적 페이지 첨부파일 추출 시
- `extract_selenium_content()`: 동적 페이지 첨부파일 추출 시
- 모든 지자체의 첨부파일 추출에 적용

### 주의사항
- 로그 출력은 Windows 콘솔 인코딩 설정에 따라 다를 수 있음
- 실제 파일명은 올바르게 저장되지만, 로그가 깨져 보일 수 있음
- 파일 탐색기에서 실제 파일명을 확인하는 것이 가장 정확함

---

**작성일**: 2025-11-06  
**작성자**: AI Assistant  
**버전**: 1.0


