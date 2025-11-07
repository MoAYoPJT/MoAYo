import pytest
from fastapi.testclient import TestClient
from unittest.mock import MagicMock
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.exc import SQLAlchemyError
from datetime import datetime, timezone, timedelta

from src.main import app
from src.database import get_db

# ---- 공통 상수/헬퍼 ----

EXPECTED_FIELDS = {
    "title",
    "summary",
    "location",
    "posted_at",
    "announcement_type",
    "thumbnail_url",
    "view_count",
}

NOW = datetime(2025, 10, 9, 12, 0, tzinfo=timezone.utc)

def row_notice(title: str, minutes_ago: int, location="서울", summary="요약", thumb=None, views=0):
    return {
        "title": title,
        "summary": summary,
        "location": location,
        "posted_at": NOW - timedelta(minutes=minutes_ago),
        "announcement_type": "NOTICE",
        "thumbnail_url": thumb,
        "view_count": views,
    }

def create_mock_session_for_notice(count: int, rows: list[dict]) -> AsyncSession:
    """
    /search/notice 서비스는 db.execute를 두 번 호출합니다.
      1) count 쿼리: .scalar_one()
      2) list  쿼리: .mappings().all()
    이를 side_effect로 순차 모킹합니다.
    """
    # 1) 카운트 결과
    mock_res_count = MagicMock()
    mock_res_count.scalar_one.return_value = count

    # 2) 목록 결과
    mock_res_list = MagicMock()
    mock_res_list.mappings.return_value.all.return_value = rows

    mock_session = MagicMock(spec=AsyncSession)
    mock_session.execute.side_effect = [mock_res_count, mock_res_list]
    return mock_session

@pytest.fixture(scope="module")
def client():
    return TestClient(app)

@pytest.fixture
def override_db_dependency(request):
    """
    request.param: {"count": int, "rows": list[dict]}
    """
    params = request.param if hasattr(request, "param") else {"count": 0, "rows": []}
    mock_session = create_mock_session_for_notice(params["count"], params["rows"])

    async def override_get_db():
        yield mock_session

    app.dependency_overrides[get_db] = override_get_db
    yield
    app.dependency_overrides.pop(get_db)

# -----------------------------
# TC1: 기본 페이지(1, size=10) 성공
# -----------------------------
@pytest.mark.parametrize(
    "override_db_dependency",
    [
        {
            "count": 12,
            "rows": [
                row_notice("공지-3", 1, views=33),
                row_notice("공지-2", 2, views=22),
                row_notice("공지-1", 3, views=11),
            ],
        }
    ],
    indirect=True,
)
def test_notice_search_default_ok(client, override_db_dependency):
    res = client.get("/search/notice")
    assert res.status_code == 200

    body = res.json()
    assert "items" in body and "meta" in body

    items = body["items"]
    meta = body["meta"]

    # 필드/타입 검증
    assert all(set(x.keys()) == EXPECTED_FIELDS for x in items)
    assert all(x["announcement_type"] == "NOTICE" for x in items)

    # 메타 검증
    assert meta["page"] == 1
    assert meta["page_size"] == 10
    assert meta["total"] == 12

# ---------------------------------
# TC2: 커스텀 페이지/사이즈 파라미터
# ---------------------------------
@pytest.mark.parametrize(
    "override_db_dependency",
    [
        {
            "count": 42,
            "rows": [row_notice(f"p2-{i}", i) for i in range(5)],  # page_size=5
        }
    ],
    indirect=True,
)
def test_notice_search_with_params(client, override_db_dependency):
    res = client.get("/search/notice", params={"page": 2, "page_size": 5})
    assert res.status_code == 200

    body = res.json()
    assert body["meta"]["page"] == 2
    assert body["meta"]["page_size"] == 5
    assert body["meta"]["total"] == 42
    assert len(body["items"]) == 5

# --------------------------
# TC3: 유효성 오류(페이지 0)
# --------------------------
def test_notice_search_validation_error(client):
    res = client.get("/search/notice", params={"page": 0})
    assert res.status_code == 422  # Query(ge=1) 검증

# --------------------------
# TC4: DB 예외 → 500 반환
# --------------------------
def test_notice_search_db_error_returns_500(client, monkeypatch):
    """
    db.execute 첫 호출(count)에서 SQLAlchemyError 발생을 강제로 유도
    """
    mock_session = MagicMock(spec=AsyncSession)
    mock_session.execute.side_effect = SQLAlchemyError()

    async def override_get_db():
        yield mock_session

    app.dependency_overrides[get_db] = override_get_db

    res = client.get("/search/notice")
    assert res.status_code == 500
    body = res.json()
    assert "detail" in body

    app.dependency_overrides.pop(get_db)
