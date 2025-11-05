# file: src/api_laiis.py
import time
import csv, os
import requests

URL = "https://www.laiis.go.kr/lips/mlo/lcl/representationListAjax.json"
UA = "LocalCrawler/1.0 (+contact: your-email@example.com)"
HEADERS = {
    "User-Agent": UA,
    "Content-Type": "application/x-www-form-urlencoded; charset=UTF-8",
}

# 시·도별 areaCode (행정표준코드 앞 2자리 + '00000000')
SIDO2 = ["11","26","27","28","29","30","31","36","41","42","43","44","45","46","47","48","50", "51", "52"]
AREA_CODES = [f"{s}00000000" for s in SIDO2]

def fetch_area(area_code: str) -> list[dict]:
    """areaCode로 JSON을 요청해 원본 리스트를 돌려줍니다."""
    resp = requests.post(URL, headers=HEADERS, data={"areaCode": area_code}, timeout=10)
    resp.raise_for_status()
    js = resp.json()
    print(area_code, resp.status_code, resp.text[:200])
    # 응답 구조가 리스트 또는 {"resultList":[...]} 둘 다를 대비
    return js.get("list", [])

# 1) 모든 항목 보존: 아이템을 그대로 복사 + AREA_CODE 추가
def normalize_all(items: list[dict], area_code: str) -> list[dict]:
    def sanitize(v):
        if v is None:
            return ""
        if isinstance(v, str):
            # 셀 안에서 줄바꿈/제어문자 제거 → 한 셀에 1개 값만 들어가도록
            return " ".join(v.splitlines()).strip()
        return v

    out = []
    for it in items:
        rec = dict(it)  # shallow copy
        rec["AREA_CODE"] = area_code
        # 값 정제
        for k, v in rec.items():
            rec[k] = sanitize(v)
        out.append(rec)
    return out

# 2) 모든 키의 합집합으로 컬럼 생성 + UTF-8 with BOM 저장(엑셀 한글 깨짐 방지)
def save_csv_all(rows: list[dict], path: str = "data/local_sites.csv"):
    if not rows:
        return

    # 🔸 한글 컬럼명 매핑
    header_map = {
        "AREA_CODE": "지역코드",
        "DIST_CODE": "행정구역코드",
        "LV_RANK": "레벨",
        "DIST_NM": "지자체명",
        "HP_NM": "기관명",
        "HP_URL": "홈페이지",
        "NEWS_URL": "공지사항",
        "TURSM_URL": "관광정보",
        "ASMBLY_URL": "의회사이트",
        "ASMBLY_MR_CNCR_JOB_URL": "의회회의록",
        "JOB_PLN_MNEY_EXCT_URL": "예산집행내역",
        "PLAN_URL": "도시계획",
        "BASIC_URL": "조직도",
        "ORGNZT_URL": "기관현황",
        "RPRSNTV_NM": "대표자명",
        "RPRSNTV_RSPOFC": "직책",
        "RPRSNTV_URL": "대표자페이지",
        "FNANC_URL": "재정정보",
        "ADMNSTRTV_ADT_URL": "행정감사",
    }

    # 모든 키의 합집합
    all_keys = set()
    for r in rows:
        all_keys.update(r.keys())

    # 🔸 최종 컬럼 순서
    preferred = [
        "AREA_CODE","DIST_CODE","LV_RANK","DIST_NM","HP_NM",
        "HP_URL","NEWS_URL","TURSM_URL","ASMBLY_URL","PLAN_URL","BASIC_URL","ORGNZT_URL",
        "RPRSNTV_NM","RPRSNTV_RSPOFC","RPRSNTV_URL",
        "FNANC_URL","ADMNSTRTV_ADT_URL",
    ]
    cols = [c for c in preferred if c in all_keys] + [c for c in sorted(all_keys) if c not in preferred]
    
    os.makedirs(os.path.dirname(path), exist_ok=True)
    # ▶ UTF-8 with BOM: 엑셀에서 한글 깨짐 방지
    with open(path, "w", newline="", encoding="utf-8-sig") as f:
        # 첫 줄(헤더)은 한글명으로 출력
        writer = csv.writer(f)
        writer.writerow([header_map.get(c, c) for c in cols])

        # 데이터 행 작성
        for r in rows:
            writer.writerow([r.get(c, "") for c in cols])

def run_all():
    all_rows: list[dict] = []
    for code in AREA_CODES:
        print(f"[+] Fetch areaCode={code}")
        items = fetch_area(code)           # {"list":[...]} → fetch_area는 그대로
        all_rows.extend(normalize_all(items, code))
        time.sleep(0.25)
    save_csv_all(all_rows)                 # ← 전체 필드 보존 저장
    print("총 건수:", len(all_rows))

if __name__ == "__main__":
    run_all()
