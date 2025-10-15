import pytest
from fastapi.testclient import TestClient
from unittest.mock import MagicMock
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Optional, List
from datetime import datetime, timezone, timedelta

# --- App & Dependency ---
from src.main import app
from src.database import get_db

# --- Minimal domain stubs for mocking (posts 전용) ---
class MockPost:
    """
    게시글(Post) 최소 필드 스텁.
    실제 ORM 모델 전체가 아니라, 라우터 응답 스키마에 필요한 최소 필드만 제공합니다.
    """
    def __init__(
        self,
        id: int,
        user_id: int,
        title: str,
        content: str,
        created_at: Optional[datetime] = None,
        updated_at: Optional[datetime] = None,
    ):
        self.id = id
        self.user_id = user_id
        self.title = title
        self.content = content
        self.created_at = created_at
        self.updated_at = updated_at

# --- Test Data (init.sql의 posts 더미 레코드에 맞춤) ---
NOW = datetime.now(timezone.utc)
TEST_POST_1 = MockPost(
    id=1,
    user_id=1,
    title="First Post",
    content="This is the first post content.",
    created_at=NOW - timedelta(minutes=2),
)
TEST_POST_2 = MockPost(
    id=2,
    user_id=2,
    title="두 번째 게시물",
    content="이것은 두 번째 게시물의 내용입니다.",
    created_at=NOW - timedelta(minutes=1),
)

# --- Helpers to create mocked DB sessions ---
def create_mock_session_for_posts_list(posts_to_return: List[MockPost]):
    """
    Helper to create a mock AsyncSession for posts list endpoint.
    리스트 엔드포인트에서 사용되는 .execute().scalars().all() 호출 체인을 모의합니다.

    Args:
        posts_to_return: 모의 세션이 반환할 게시글 리스트(ORM 유사 객체 리스트)

    Returns:
        MagicMock: 모의된 AsyncSession
    """
    mock_result = MagicMock()
    # 라우터/서비스에서 db.execute(...).scalars().all() 형태를 쓴다고 가정
    mock_result.scalars.return_value.all.return_value = posts_to_return

    mock_session = MagicMock(spec=AsyncSession)
    mock_session.execute.return_value = mock_result
    return mock_session

@pytest.fixture(scope="module")
def client():
    """
    FastAPI TestClient fixture.
    테스트 클라이언트를 생성하는 pytest fixture
    FastAPI 애플리케이션에 HTTP 요청을 보내기 위한 테스트용 클라이언트
    """
    return TestClient(app)

@pytest.fixture
def override_db_dependency(request):
    """
    Fixture to override the get_db dependency for a test.
    posts 리스트 조회 테스트를 위해 get_db 종속성을 재정의합니다.
    request.param으로 어떤 게시글 리스트를 반환할지 제어합니다.
    """
    posts = request.param if hasattr(request, "param") else [TEST_POST_2, TEST_POST_1]
    mock_session = create_mock_session_for_posts_list(posts)

    async def override_get_db():
        yield mock_session

    # 설정: 종속성 재정의
    app.dependency_overrides[get_db] = override_get_db
    yield
    # 정리: 재정의 제거
    app.dependency_overrides.pop(get_db)

# --- Tests ---

@pytest.mark.parametrize(
    "override_db_dependency",
    [[TEST_POST_2, TEST_POST_1]],  # created_at DESC 가정: TEST_POST_2(더 최신) -> TEST_POST_1
    indirect=True
)
def test_posts_list_returns_200_and_contains_dummy_data(client, override_db_dependency):
    """
    전체 공지(임시로 posts 테이블 기반) 조회 성공 케이스.
    - 200 OK
    - init.sql 더미 데이터(First Post / 두 번째 게시물) 포함
    - 응답 필수 필드(id, title, content, created_at) 포함
    - 기본 정렬은 created_at DESC(최신 우선)로 가정
    """
    response = client.get("/post/")
    assert response.status_code == 200

    data = response.json()
    assert isinstance(data, list)
    assert len(data) >= 2

    # 정렬 검증: 첫 번째가 더 최근 게시글(TEST_POST_2: '두 번째 게시물')
    assert data[0]["title"] == "두 번째 게시물"
    assert data[0]["content"] == "이것은 두 번째 게시물의 내용입니다."
    assert data[1]["title"] == "First Post"
    assert data[1]["content"] == "This is the first post content."

    # 필드 최소 검증
    for item in data[:2]:
        assert "id" in item
        assert "title" in item
        assert "content" in item
        assert "created_at" in item  # ISO8601 문자열 기대

@pytest.mark.parametrize("override_db_dependency", [[]], indirect=True)
def test_posts_list_returns_empty_when_no_data(client, override_db_dependency):
    """
    데이터가 없을 때 빈 리스트를 반환해야 합니다.
    """
    response = client.get("/post/")
    assert response.status_code == 200
    assert response.json() == []
