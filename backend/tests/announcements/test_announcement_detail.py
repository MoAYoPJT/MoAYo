import pytest
from fastapi.testclient import TestClient
from unittest.mock import MagicMock
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.exc import SQLAlchemyError
from datetime import datetime, timezone, timedelta

from src.main import app
from src.database import get_db

# ---------- 공통 ----------
NOW = datetime(2025, 10, 9, 12, 0, tzinfo=timezone.utc)

EXPECTED_FIELDS = {
    "title",
    "content_text",
    "location",
    "origin_url",
    "posted_at",
    "announcement_type",
    "view_count",
    "start_at",
    "end_at",
}

def detail_row_base(
    a_type: str,
    view_count: int,
    has_dates: bool = False,
):
    row = {
        "title": "제목",
        "content_text": "본문 내용",
        "location": "서울",
        "origin_url": "https://example.com/post/1",
        "posted_at": NOW - timedelta(days=1),
        "announcement_type": a_type,
        "view_count": view_count,
        "start_at": None,
        "end_at": None,
    }
    if has_dates:
        row["start_at"] = NOW + timedelta(days=1)
        row["end_at"] = NOW + timedelta(days=2)
    return row

def mock_session_for_detail(row: dict | None, new_view_count: int | None):
    """
    서비스 로직은 db.execute()를 두 번 호출합니다.
      1) SELECT ... WHERE id = :id      -> .mappings().first()
      2) UPDATE ... RETURNING view_count -> .scalar_one()
    new_view_count가 None이면 2번째 호출을 하지 않거나 예외를 유도하는 테스트에서 사용합니다.
    """
    # 1) select 결과
    select_result = MagicMock()
    select_result.mappings.return_value.first.return_value = row

    mock_session = MagicMock(spec=AsyncSession)

    if row is None:
        # 첫 번째 호출까지만 필요
        mock_session.execute.side_effect = [select_result]
    elif new_view_count is None:
        # 2번째에서 예외를 유도하는 경우는 테스트에서 side_effect를 재지정
        mock_session.execute.side_effect = [select_result]
    else:
        # 정상: select -> update
        update_result = MagicMock()
        update_result.scalar_one.return_value = new_view_count
        mock_session.execute.side_effect = [select_result, update_result]

    return mock_session

@pytest.fixture(scope="module")
def client():
    return TestClient(app)

@pytest.fixture
def override_db_dependency(request):
    """
    request.param: MagicMock(spec=AsyncSession)
    """
    mock_session = request.param

    async def override_get_db():
        yield mock_session

    app.dependency_overrides[get_db] = override_get_db
    yield
    app.dependency_overrides.pop(get_db)

# -------------------------------------------
# TC1: NOTICE 상세 성공 + 조회수 +1 반영 (200)
# -------------------------------------------
@pytest.mark.parametrize(
    "override_db_dependency",
    [mock_session_for_detail(detail_row_base("NOTICE", view_count=7), new_view_count=8)],
    indirect=True,
)
def test_detail_notice_success_increments(client, override_db_dependency):
    res = client.get("/announcements/1")
    assert res.status_code == 200
    body = res.json()

    # 필드 셰이프
    assert set(body.keys()) == EXPECTED_FIELDS
    # 타입/증가 확인
    assert body["announcement_type"] == "NOTICE"
    assert body["view_count"] == 8
    # NOTICE는 날짜 필드가 None
    assert body["start_at"] is None and body["end_at"] is None

# ----------------------------------------------------
# TC2: FESTIVAL 상세 성공 + start/end 포함 + 조회수 +1
# ----------------------------------------------------
@pytest.mark.parametrize(
    "override_db_dependency",
    [mock_session_for_detail(detail_row_base("FESTIVAL", view_count=99, has_dates=True), new_view_count=100)],
    indirect=True,
)
def test_detail_festival_success_with_dates_and_increment(client, override_db_dependency):
    res = client.get("/announcements/2")
    assert res.status_code == 200
    body = res.json()

    assert set(body.keys()) == EXPECTED_FIELDS
    assert body["announcement_type"] == "FESTIVAL"
    assert body["view_count"] == 100
    # FESTIVAL은 날짜가 채워져 있어야 함
    assert body["start_at"] is not None and body["end_at"] is not None

# -------------------------------------------
# TC3: 존재하지 않는 id -> 404
# -------------------------------------------
@pytest.mark.parametrize(
    "override_db_dependency",
    [mock_session_for_detail(row=None, new_view_count=None)],
    indirect=True,
)
def test_detail_not_found_404(client, override_db_dependency):
    res = client.get("/announcements/404")
    assert res.status_code == 404
    assert "detail" in res.json()

# ---------------------------------------------------------
# TC4: SELECT 단계에서 DB 오류 -> 500 (첫 execute에서 예외)
# ---------------------------------------------------------
def test_detail_select_db_error_500(client):
    mock_session = MagicMock(spec=AsyncSession)
    mock_session.execute.side_effect = SQLAlchemyError()

    async def override_get_db():
        yield mock_session

    app.dependency_overrides[get_db] = override_get_db

    res = client.get("/announcements/3")
    assert res.status_code == 500
    assert "detail" in res.json()

    app.dependency_overrides.pop(get_db)

# ----------------------------------------------------------------
# TC5: UPDATE(조회수 증가) 단계에서 DB 오류 -> 200, 기존 조회수 반환
# ----------------------------------------------------------------
def test_detail_update_error_returns_old_viewcount(client):
    # 1) select은 성공, 2) update에서 SQLAlchemyError
    row = detail_row_base("NOTICE", view_count=12)
    select_result = MagicMock()
    select_result.mappings.return_value.first.return_value = row

    mock_session = MagicMock(spec=AsyncSession)
    mock_session.execute.side_effect = [select_result, SQLAlchemyError()]

    async def override_get_db():
        yield mock_session

    app.dependency_overrides[get_db] = override_get_db

    res = client.get("/announcements/5")
    assert res.status_code == 200
    body = res.json()
    # 증가 실패 시 서비스는 기존 값을 반환
    assert body["view_count"] == 12

    app.dependency_overrides.pop(get_db)
