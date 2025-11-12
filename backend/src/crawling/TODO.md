# 크롤링 시스템 TODO

## 🔍 추가 확인 및 개선 사항

### 1. Dead Code 정리

- [ ] **`_run_crawling_sync()` 함수 제거 또는 리팩토링**
  - 현재 위치: `backend/src/crawling/service.py`
  - 상태: 더 이상 호출되지 않는 dead code
  - 조치: 사용 여부 확인 후 제거 또는 주석 처리
  - 참고: 현재는 `_run_single_site_crawling()`을 사용하여 사이트별 순차 처리

### 2. 레거시 코드 정리

- [ ] **`local_sites.csv` 기반 코드 처리**
  - 현재 위치: `backend/src/crawling/content_extractor_with_rules.py`의 `main()` 함수
  - 상태: `if __name__ == "__main__"` 블록에서만 사용됨
  - 조치 옵션:
    - 옵션 A: 완전 제거 (현재 시스템은 DB 기반)
    - 옵션 B: 독립 스크립트로 유지 (테스트용)
    - 옵션 C: 주석으로 용도 명시
  - 결정 필요: 독립 실행 스크립트가 필요한지 확인

### 3. 성능 최적화

- [ ] **`save_crawling_results_to_db()` 중복 체크 최적화**
  - 현재 문제:
    - 매번 DB의 모든 `Announcement.origin_url`을 조회
    - 대용량 DB에서 성능 저하 가능성
  - 위치: `backend/src/crawling/db_service.py` (line 324-327)
  - 개선 방안:
    - 옵션 A: 배치 조회 시 필요한 URL만 필터링하여 조회
    - 옵션 B: 정규화된 URL을 인덱싱하여 빠른 조회
    - 옵션 C: 캐싱 메커니즘 도입
  - 우선순위: 데이터가 많아질 때 (현재는 문제 없음)

### 4. 로그 시스템 검토

- [ ] **`crawl_logs` 테이블 사용 방식 검토**
  - 현재: 각 작업마다 여러 로그 레코드 생성 (작업 시작, 단계별 진행, 종료 등)
  - 질문: 한 작업당 하나의 로그만 남겨야 하는지 확인 필요
  - 옵션:
    - 현재 방식 유지: 상세한 진행 상황 추적 가능
    - 요약 로그만 저장: `crawl_jobs` 테이블의 필드로 충분한지 검토

## 📝 참고 사항

- 현재 시스템은 정상 동작 중
- 위 항목들은 장기적인 개선 사항
- 커밋 전 필수 사항은 아님
