import pytest
from fastapi.testclient import TestClient
from unittest.mock import MagicMock
from sqlalchemy.ext.asyncio import AsyncSession
from datetime import datetime, timezone, timedelta
from typing import Optional, List

# --- App & Dependency ---
from src.main import app
from src.database import get_db

# --- Domain stubs (상세용 최소 필드) ---
class MockAttachment:
    """
    첨부파일/이미지 최소 스텁
    """
    def __init__(self, attachment_id: int, announcement_id: int,
                 file_url: str, file_type: Optional[str],
                 file_name: Optional[str], file_size_bytes: Optional[int]):
        self.attachment_id = attachment_id
        self.announcement_id = announcement_id
        self.file_url = file_url
        self.file_type = file_type
        self.file_name = file_name
        self.file_size_bytes = file_size_bytes

class MockAnnouncement:
    """
    공지 상세 최소 스텁 (필요 필드 + 첨부 목록)
    """
    def __init__(
        self,
        announcement_id: int,
        origin_url: str,
        title: Optional[str],
        content_text: Optional[str],
        posted_at: Optional[datetime],
        status: str,
        view_count: int,
        attachments: Optional[List[MockAttachment]] = None,
    ):
        # DB 컬럼 네이밍과 내부 일관성을 위해 id도 설정
        self.id = announcement_id
        self.announcement_id = announcement_id
        self.origin_url = origin_url
        self.title = title
        self.content_text = content_text
        self.posted_at = posted_at
        self.status = status
        self.view_count = view_count
        # 관계 컬렉션(서비스가 join/relationship으로 로드한다고 가정)
        self.attachments = attachments or []

# --- Test data ---
NOW = datetime.now(timezone.utc)
ANN_ID = 9001

ATT_1 = MockAttachment(
    attachment_id=1, announcement_id=ANN_ID,
    file_url="https://example.com/a.pdf", file_type="application/pdf",
    file_name="안내문.pdf", file_size_bytes=123456,
)
ATT_2 = MockAttachment(
    attachment_id=2, announcement_id=ANN_ID,
    file_url="https://example.com/b.jpg", file_type="image/jpeg",
    file_name="포스터.jpg", file_size_bytes=456789,
)

ANN_PUBLISHED_WITH_FILES = MockAnnouncement(
    announcement_id=ANN_ID,
    origin_url="https://origin.site/post/9001",
    title="유성구 문화 축제 상세 안내",
    content_text="상세 본문 텍스트",
    posted_at=NOW - timedelta(days=1),
    status="PUBLISHED",
    view_count=42,
    attachments=[ATT_1, ATT_2],
)
ANN_PUBLISHED_NO_FILES = MockAnnouncement(
    announcement_id=ANN_ID + 1,
    origin_url="https://origin.site/post/9002",
    title="파일 없는 공지",
    content_text="본문",
    posted_at=NOW - timedelta(days=2),
    status="PUBLISHED",
    view_count=0,
    attachments=[],
)
ANN_HIDDEN = MockAnnouncement(
    announcement_id=ANN_ID + 2,
    origin_url="https://origin.site/post/9003",
    title="숨김 공지",
    content_text="숨김",
    posted_at=NOW - timedelta(days=3),
    status="HIDDEN",
    view_count=0,
    attachments=[],
)
ANN_DELETED = MockAnnouncement(
    announcement_id=ANN_ID + 3,
    origin_url="https://origin.site/post/9004",
    title="삭제 공지",
    content_text="삭제",
    posted_at=NOW - timedelta(days=3),
    status="DELETED",
    view_count=0,
    attachments=[],
)

# --- Helpers ---
def create_mock_session_for_detail(announcement: Optional[MockAnnouncement]):
    """
    상세 엔드포인트에서 사용할 .execute().scalars().first() 호출 체인을 모의합니다.
    서비스가 join/relationship으로 첨부파일을 함께 로드한다고 가정합니다.
    """
    mock_result = MagicMock()
    mock_result.scalars.return_value.first.return_value = announcement

    mock_session = MagicMock(spec=AsyncSession)
    mock_session.execute.return_value = mock_result
    return mock_session

@pytest.fixture(scope="module")
def client():
    """
    FastAPI TestClient
    """
    return TestClient(app)

@pytest.fixture
def override_db_dependency(request):
    """
    get_db 의존성을 모킹 세션으로 대체합니다.
    request.param으로 어떤 Announcement를 반환할지 지정합니다.
    """
    ann = request.param if hasattr(request, "param") else ANN_PUBLISHED_WITH_FILES
    mock_session = create_mock_session_for_detail(ann)

    async def override_get_db():
        yield mock_session

    app.dependency_overrides[get_db] = override_get_db
    yield
    app.dependency_overrides.pop(get_db)

# --- Tests ---

@pytest.mark.parametrize("override_db_dependency", [ANN_PUBLISHED_WITH_FILES], indirect=True)
def test_detail_published_with_attachments_ok(client, override_db_dependency):
    """
    PUBLISHED 상태의 공지 상세 조회 성공 + 첨부 포함
    """
    res = client.get(f"/post/{ANN_PUBLISHED_WITH_FILES.announcement_id}")
    assert res.status_code == 200

    data = res.json()
    # 본문 필드
    assert data["announcement_id"] == ANN_PUBLISHED_WITH_FILES.announcement_id
    assert data["origin_url"] == ANN_PUBLISHED_WITH_FILES.origin_url
    assert data["title"] == ANN_PUBLISHED_WITH_FILES.title
    assert data["content_text"] == ANN_PUBLISHED_WITH_FILES.content_text
    assert data["status"] == "PUBLISHED"
    assert "posted_at" in data  # ISO8601 문자열 기대
    assert data["view_count"] == ANN_PUBLISHED_WITH_FILES.view_count

    # 첨부 리스트
    assert "attachments" in data and isinstance(data["attachments"], list)
    assert len(data["attachments"]) == 2
    assert {a["file_url"] for a in data["attachments"]} == {
        ATT_1.file_url, ATT_2.file_url
    }
    # 필수 첨부 필드 확인
    for a in data["attachments"]:
        assert "file_url" in a
        assert "file_type" in a
        assert "file_name" in a
        assert "file_size_bytes" in a

@pytest.mark.parametrize("override_db_dependency", [ANN_PUBLISHED_NO_FILES], indirect=True)
def test_detail_published_without_attachments_ok(client, override_db_dependency):
    """
    첨부가 없을 때도 200 OK, attachments는 빈 배열
    """
    res = client.get(f"/post/{ANN_PUBLISHED_NO_FILES.announcement_id}")
    assert res.status_code == 200
    data = res.json()
    assert data["announcement_id"] == ANN_PUBLISHED_NO_FILES.announcement_id
    assert data["attachments"] == []

@pytest.mark.parametrize("override_db_dependency", [ANN_HIDDEN], indirect=True)
def test_detail_hidden_returns_404(client, override_db_dependency):
    """
    HIDDEN 상태는 조회 불가 → 404
    """
    res = client.get(f"/post/{ANN_HIDDEN.announcement_id}")
    assert res.status_code == 404
    assert res.json()["detail"] in ("공지사항을 찾을 수 없습니다.", "Not Found")

@pytest.mark.parametrize("override_db_dependency", [ANN_DELETED], indirect=True)
def test_detail_deleted_returns_404(client, override_db_dependency):
    """
    DELETED 상태는 조회 불가 → 404
    """
    res = client.get(f"/post/{ANN_DELETED.announcement_id}")
    assert res.status_code == 404
    assert res.json()["detail"] in ("공지사항을 찾을 수 없습니다.", "Not Found")

@pytest.mark.parametrize("override_db_dependency", [None], indirect=True)
def test_detail_not_found_returns_404(client, override_db_dependency):
    """
    존재하지 않는 공지 → 404
    """
    res = client.get("/post/9999999")
    assert res.status_code == 404
    assert res.json()["detail"] in ("공지사항을 찾을 수 없습니다.", "Not Found")
