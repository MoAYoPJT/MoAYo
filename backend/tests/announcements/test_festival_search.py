import pytest
from fastapi.testclient import TestClient
from unittest.mock import MagicMock
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.exc import SQLAlchemyError
from datetime import datetime, timezone, timedelta

from src.main import app
from src.database import get_db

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

def row_festival(title: str, minutes_ago: int, location="부산", summary="요약", thumb=None, views=0):
    return {
        "title": title,
        "summary": summary,
        "location": location,
        "posted_at": NOW - timedelta(minutes=minutes_ago),
        "announcement_type": "FESTIVAL",
        "thumbnail_url": thumb,
        "view_count": views,
    }

def create_mock_session_for_festival(count: int, rows: list[dict]) -> AsyncSession:
    mock_res_count = MagicMock()
    mock_res_count.scalar_one.return_value = count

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
    params = request.param if hasattr(request, "param") else {"count": 0, "rows": []}
    mock_session = create_mock_session_for_festival(params["count"], params["rows"])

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
            "count": 17,
            "rows": [
                row_festival("행사-3", 1, views=33),
                row_festival("행사-2", 2, views=22),
                row_festival("행사-1", 3, views=11),
            ],
        }
    ],
    indirect=True,
)
def test_festival_search_default_ok(client, override_db_dependency):
    res = client.get("/search/festival")
    assert res.status_code == 200

    body = res.json()
    assert "items" in body and "meta" in body

    items = body["items"]
    meta = body["meta"]

    assert all(set(x.keys()) == EXPECTED_FIELDS for x in items)
    assert all(x["announcement_type"] == "FESTIVAL" for x in items)

    assert meta["page"] == 1
    assert meta["page_size"] == 10
    assert meta["total"] == 17

# ---------------------------------
# TC2: 커스텀 페이지/사이즈 파라미터
# ---------------------------------
@pytest.mark.parametrize(
    "override_db_dependency",
    [
        {
            "count": 31,
            "rows": [row_festival(f"p3-{i}", i) for i in range(7)],  # page_size=7
        }
    ],
    indirect=True,
)
def test_festival_search_with_params(client, override_db_dependency):
    res = client.get("/search/festival", params={"page": 3, "page_size": 7})
    assert res.status_code == 200

    body = res.json()
    assert body["meta"]["page"] == 3
    assert body["meta"]["page_size"] == 7
    assert body["meta"]["total"] == 31
    assert len(body["items"]) == 7

# --------------------------
# TC3: 유효성 오류(페이지 0)
# --------------------------
def test_festival_search_validation_error(client):
    res = client.get("/search/festival", params={"page": 0})
    assert res.status_code == 422

# --------------------------
# TC4: DB 예외 → 500 반환
# --------------------------
def test_festival_search_db_error_returns_500(client):
    mock_session = MagicMock(spec=AsyncSession)
    mock_session.execute.side_effect = SQLAlchemyError()

    async def override_get_db():
        yield mock_session

    app.dependency_overrides[get_db] = override_get_db

    res = client.get("/search/festival")
    assert res.status_code == 500
    assert "detail" in res.json()

    app.dependency_overrides.pop(get_db)
