# tests/test_announcements_list.py

import pytest
from fastapi.testclient import TestClient
from unittest.mock import MagicMock
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Optional, List
from datetime import datetime, timezone, timedelta

# --- App & Dependency ---
from src.main import app
from src.database import get_db

# --- Minimal domain stubs for mocking ---
class MockSite:
    """
    공지 출처 사이트 최소 필드 스텁.
    실제 ORM 전체가 아닌, 응답 스키마에 필요한 필드만 포함합니다.
    """
    def __init__(self, id: int, name: str):
        self.id = id
        self.name = name

class MockAnnouncement:
    """
    공지(Announcement) 최소 필드 스텁.
    테스트에서 db.execute(...).scalars().all()로 반환될 ORM 유사 객체를 흉내냅니다.
    """
    def __init__(
        self,
        id: int,
        title: Optional[str],
        content_text: Optional[str],
        posted_at: Optional[datetime],
        site: Optional[MockSite],
    ):
        self.id = id
        self.title = title
        self.content_text = content_text
        self.posted_at = posted_at
        self.site = site

# --- Test Data ---
NOW = datetime.now(timezone.utc)
SITE_DAEDEOK = MockSite(id=1, name="대전광역시 대덕구청")
SITE_YUSEONG = MockSite(id=2, name="대전광역시 유성구청")

ANN_NEW = MockAnnouncement(
    id=1002,
    title="유성구 문화 축제 안내",
    content_text="가을 문화 축제 안내입니다.",
    posted_at=NOW,
    site=SITE_YUSEONG,
)
ANN_OLD = MockAnnouncement(
    id=1001,
    title="대덕구 청년 채용 공고",
    content_text="청년 채용 관련 공고입니다.",
    posted_at=NOW - timedelta(days=2),
    site=SITE_DAEDEOK,
)
ANN_NULL = MockAnnouncement(
    id=1003,
    title="게시 예정 공지",
    content_text="게시 예정으로 날짜 미정",
    posted_at=None,            # NULL 은 정렬상 맨 뒤( NULLS LAST ) 기대
    site=SITE_DAEDEOK,
)

# --- Helpers ---
def create_mock_session_for_list(announcements_to_return: List[MockAnnouncement]):
    """
    리스트 엔드포인트에서 사용되는 .execute().scalars().all() 호출 체인을 모의합니다.
    """
    mock_result = MagicMock()
    mock_result.scalars.return_value.all.return_value = announcements_to_return

    mock_session = MagicMock(spec=AsyncSession)
    mock_session.execute.return_value = mock_result
    return mock_session

@pytest.fixture(scope="module")
def client():
    """
    FastAPI TestClient fixture.
    테스트 클라이언트를 생성하는 pytest fixture
    """
    return TestClient(app)

@pytest.fixture
def override_db_dependency(request):
    """
    get_db 의존성을 모의 세션으로 재정의하는 fixture.
    request.param 으로 반환할 공지 리스트를 주입합니다.
    """
    anns = request.param if hasattr(request, "param") else [ANN_NEW, ANN_OLD, ANN_NULL]
    mock_session = create_mock_session_for_list(anns)

    async def override_get_db():
        yield mock_session

    app.dependency_overrides[get_db] = override_get_db
    yield
    app.dependency_overrides.pop(get_db)

# --- Tests ---

@pytest.mark.parametrize(
    "override_db_dependency",
    [[ANN_NEW, ANN_OLD, ANN_NULL]],   # posted_at DESC + NULLS LAST 기대: NEW -> OLD -> NULL
    indirect=True
)
def test_announcements_list_200_and_sorted_with_nulls_last(client, override_db_dependency):
    """
    전체 공지 조회 성공 케이스
    - 200 OK
    - posted_at 내림차순 정렬 및 NULLS LAST
    - 필수 필드(title, content_text, posted_at, site.name) 포함
    """
    res = client.get("/announcements/")
    assert res.status_code == 200

    data = res.json()
    assert isinstance(data, list)
    assert len(data) >= 3

    # 정렬 검증: 최신 -> 오래됨 -> posted_at NULL
    assert data[0]["title"] == ANN_NEW.title
    assert data[1]["title"] == ANN_OLD.title
    assert data[2]["title"] == ANN_NULL.title
    assert data[2]["posted_at"] is None  # NULLS LAST

    # 필드 검증(최소)
    for item in data[:3]:
        assert "id" in item
        assert "title" in item
        assert "content_text" in item
        assert "posted_at" in item
        assert "site" in item and isinstance(item["site"], dict)
        assert "name" in item["site"]  # source_sites.name

@pytest.mark.parametrize("override_db_dependency", [[]], indirect=True)
def test_announcements_list_empty(client, override_db_dependency):
    """
    데이터가 없을 때 빈 리스트를 반환해야 합니다.
    """
    res = client.get("/announcements/")
    assert res.status_code == 200
    assert res.json() == []
