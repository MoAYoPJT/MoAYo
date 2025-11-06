# 크롤링 프로젝트

## 1) 가상환경 설정 (권장)

```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv/Scripts/activate
```

## 2) 의존성 설치

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## 3) 실행 방법

### 방법 1: 통합 스크립트 실행 (권장)

전체 크롤링 프로세스를 한 번에 실행합니다:

```bash
python run_crawling.py
```

**실행 단계:**

1. 테이블 분석 (Table Analysis)
2. 콘텐츠 목록 추출 (Content List Extraction)
3. 상세 콘텐츠 추출 (Content Detail Extraction)

**결과 파일:**

- `data/table_analysis_results.json` - 테이블 분석 결과
- `data/extracted_contents.json` - 추출된 공지사항 목록
- `data/extracted_contents_with_content.json` - 상세 내용 포함 최종 결과

### 방법 2: 개별 스크립트 실행

#### 지자체 정보 수집

```bash
python -m src.api
# 또는
python src/api.py
```

→ `data/local_sites.csv` 생성

#### RSS 피드 검색 (선택)

```bash
python src/rss_search.py
```

#### 테이블 분석

```bash
python src/table_analyzer_selenium.py
# 또는
python src/table_analyzer.py
```

#### 콘텐츠 추출

```bash
python src/content_extractor.py
python src/main_content_extractor_revised.py
```

## 4) 필수 파일

- `data/local_sites.csv` - 지자체 정보 (기관명, 홈페이지, 공지사항 URL 등)

## 5) 설정 옵션

### 추출 개수 제한

각 지자체당 추출할 공지사항 개수를 제한할 수 있습니다 (기본값: 10개):

```bash
# Windows
set MAX_ITEMS_PER_OFFICE=5
python run_crawling.py

# Linux/Mac
export MAX_ITEMS_PER_OFFICE=5
python run_crawling.py
```

## 6) 주의사항

- Chrome 브라우저가 설치되어 있어야 합니다 (Selenium 사용)
- 각 단계는 순차적으로 실행되어야 합니다 (이전 단계의 결과가 다음 단계의 입력)
- 네트워크 연결이 필요합니다
- 기본적으로 각 지자체당 최대 10개의 공지사항만 추출합니다
