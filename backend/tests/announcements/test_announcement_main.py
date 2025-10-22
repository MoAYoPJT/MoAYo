import pytest
from fastapi.testclient import TestClient
from unittest.mock import MagicMock
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List, Dict, Any
from datetime import datetime, timezone, timedelta

# --- 앱/의존성 import ---
from src.main import app
from src.database import get_db

# --- 고정 계약 ---
EXPECTED_FIELDS = {"title", "summary", "location", "posted_at", "announcement_type"}

def iso(dt: datetime) -> str:
    return dt.astimezone(timezone.utc).isoformat()

def make_row(
    id: int,
    title: str,
    summary: str,
    location: str,
    posted_at: datetime,
    announcement_type: str,
    thumbnail_url: str | None = None,
) -> Dict[str, Any]:
    """컨트롤러가 반환하는 각 아이템의 shape을 고정"""
    return {
        "id": id,
        "title": title,
        "summary": summary,
        "location": location,
        "posted_at": iso(posted_at),
        "announcement_type": announcement_type,
        "thumbnail_url": thumbnail_url,
    }

def create_mock_session_for_main(
    notice_rows: List[Dict[str, Any]],
    festival_rows: List[Dict[str, Any]],
) -> AsyncSession:
    """
    메인 API(/announcements/main)가 내부적으로 DB를 2회 호출한다고 가정:
      1) NOTICE 3건 조회
      2) FESTIVAL 3건 조회
    각 호출에서 db.execute(...).mappings().all() 체인이 순서대로 다른 결과를 반환하도록 모킹
    """
    # 첫 번째 쿼리 결과(공지)
    mock_result_notice = MagicMock()
    mock_result_notice.mappings.return_value.all.return_value = notice_rows

    # 두 번째 쿼리 결과(행사)
    mock_result_festival = MagicMock()
    mock_result_festival.mappings.return_value.all.return_value = festival_rows

    mock_session = MagicMock(spec=AsyncSession)
    # execute가 2번 호출되므로 side_effect로 두 결과를 순차 반환
    mock_session.execute.side_effect = [mock_result_notice, mock_result_festival]
    return mock_session

@pytest.fixture(scope="module")
def client():
    """FastAPI 동기 TestClient"""
    return TestClient(app)

@pytest.fixture
def override_db_dependency(request):
    """
    get_db 의존성 재정의
    request.param: dict {"notices": [...], "festivals": [...]}
    """
    params = request.param or {"notices": [], "festivals": []}
    mock_session = create_mock_session_for_main(
        notice_rows=params["notices"], festival_rows=params["festivals"]
    )

    async def override_get_db():
        yield mock_session

    app.dependency_overrides[get_db] = override_get_db
    yield
    app.dependency_overrides.pop(get_db)

# =========================
# 테스트 데이터
# =========================

NOW = datetime(2025, 10, 9, 12, 0, tzinfo=timezone.utc)

NOTICES_3_DESC = [
    make_row(3, "공지-최신3", "요약", "제주", NOW - timedelta(minutes=1), "NOTICE", "thumbnail3.jpg"),
    make_row(2, "공지-최신2", "요약", "부산", NOW - timedelta(minutes=2), "NOTICE", "thumbnail2.jpg"),
    make_row(1, "공지-최신1", "요약", "서울", NOW - timedelta(minutes=3), "NOTICE", "thumbnail1.jpg"),
]  # posted_at 내림차순이라고 가정된 순서

FESTIVALS_3_DESC = [
    make_row(3, "행사-최신3", "요약", "제주", NOW - timedelta(hours=1), "FESTIVAL", "thumbnail3.jpg"),
    make_row(2, "행사-최신2", "요약", "부산", NOW - timedelta(hours=2), "FESTIVAL", "thumbnail2.jpg"),
    make_row(1, "행사-최신1", "요약", "서울", NOW - timedelta(hours=3), "FESTIVAL", "thumbnail1.jpg"),
]

# =========================
# TC1: 메인 API – 공지 3, 행사 3 / 정렬 / 필드 제한
# =========================
@pytest.mark.parametrize(
    "override_db_dependency",
    [{"notices": NOTICES_3_DESC, "festivals": FESTIVALS_3_DESC}],
    indirect=True,
)
def test_get_main_announcements_returns_3_each_sorted_and_limited_fields(
    client, override_db_dependency
):
    """
    /announcements/main
    - notices: 3건, festivals: 3건
    - 각 아이템은 지정된 5개 필드만 포함
    - posted_at 내림차순(계약상 컨트롤러가 정렬해서 주는 것으로 가정)
    """
    res = client.get("/announcements/main")
    assert res.status_code == 200

    body = res.json()
    assert "notices" in body and "festivals" in body

    notices = body["notices"]
    festivals = body["festivals"]

    # 개수 검증
    assert len(notices) == 3
    assert len(festivals) == 3

    # 필드 제한 검증
    assert all(set(item.keys()) == EXPECTED_FIELDS for item in notices)
    assert all(set(item.keys()) == EXPECTED_FIELDS for item in festivals)

    # 타입 검증
    assert all(n["announcement_type"] == "NOTICE" for n in notices)
    assert all(f["announcement_type"] == "FESTIVAL" for f in festivals)

    # 정렬 검증(내림차순)
    def is_desc(items):
        posted = [it["posted_at"] for it in items]
        return posted == sorted(posted, reverse=True)

    assert is_desc(notices)
    assert is_desc(festivals)

# =========================
# TC2: 데이터가 3건 미만이어도 정상 동작(경계값)
# =========================
@pytest.mark.parametrize(
    "override_db_dependency",
    [
        {
            "notices": NOTICES_3_DESC[:2],     # 2건
            "festivals": FESTIVALS_3_DESC[:1], # 1건
        }
    ],
    indirect=True,
)
def test_get_main_announcements_handles_less_than_3_items(client, override_db_dependency):
    """
    소스 데이터가 3건 미만이어도 있는 만큼 반환
    """
    res = client.get("/announcements/main")
    assert res.status_code == 200

    body = res.json()
    assert len(body["notices"]) == 2
    assert len(body["festivals"]) == 1
    assert all(set(item.keys()) == EXPECTED_FIELDS for item in body["notices"])
    assert all(set(item.keys()) == EXPECTED_FIELDS for item in body["festivals"])
