import pytest
from fastapi.testclient import TestClient
from unittest.mock import MagicMock, AsyncMock
from datetime import datetime
from typing import Optional

from sqlalchemy.ext.asyncio import AsyncSession

from src.main import app
from src.database import get_db
from src.auth.models import User as DBUser
from src.auth.utils import get_password_hash

EXISTING_USER = DBUser(
    id=1,
    username="existinguser",
    email="existing@example.com",
    password_hash=get_password_hash("anypassword"),
    is_email_verified=False,
    role='user',
    email_opt_in=False
)

@pytest.fixture(scope="module")
def client():
    return TestClient(app)

def create_mock_session(user_to_return: Optional[DBUser] = None):
    """모의 AsyncSession을 생성하는 헬퍼 함수."""
    mock_session = MagicMock(spec=AsyncSession)

    # create_user 서비스는 기존 사용자 이름이나 이메일을 확인하기 위해
    # 단일 `execute` 호출을 수행합니다. 해당 호출의 반환 값을 모의 처리합니다.
    # 이 모의 객체는 비동기 함수 내에서 사용됩니다.
    async def mock_execute(*args, **kwargs):
        # `result = await db.execute(...)`를 시뮬레이션합니다.
        mock_result = MagicMock()
        # `result.scalars().first()`를 시뮬레이션합니다.
        mock_result.scalars.return_value.first.return_value = user_to_return
        return mock_result

    mock_session.execute = mock_execute

    # Mock other async methods
    mock_session.add = MagicMock()

    # create_user가 성공하면 새 사용자 객체에 대해 refresh를 호출합니다.
    # 모의 객체가 이를 처리할 수 있도록 해야 합니다.
    # 이 모의 객체는 DB에서 생성된 데이터로 인스턴스를 채우는 것을 시뮬레이션합니다.
    async def mock_refresh(instance, *args, **kwargs):
        if isinstance(instance, DBUser):
            # 데이터베이스가 기본/생성된 값을 설정하는 것을 시뮬레이션합니다.
            instance.id = instance.id or 1
            instance.is_email_verified = instance.is_email_verified or False
            instance.created_at = instance.created_at or datetime.utcnow()
            # User 스키마에는 email_opt_in과 role도 필요합니다.
            instance.email_opt_in = getattr(instance, 'email_opt_in', False)
            instance.role = instance.role or 'user'
        return instance

    mock_session.refresh = mock_refresh
    mock_session.commit = AsyncMock()

    return mock_session

@pytest.fixture
def override_db_dependency(request):
    """테스트를 위해 get_db 의존성을 재정의하는 픽스처."""
    user_to_return = request.param if hasattr(request, 'param') else None
    mock_session = create_mock_session(user_to_return)

    async def override_get_db():
        yield mock_session

    app.dependency_overrides[get_db] = override_get_db
    yield
    app.dependency_overrides.pop(get_db)


# Test function to check if a username is available
@pytest.mark.parametrize("override_db_dependency", [None], indirect=True)
def test_username_avaliable(client, override_db_dependency):
    """
    사용 가능한 사용자 이름 테스트.
    """
    response = client.get("/api/auth/username/check", params={"username": "newuser"})
    assert response.status_code == 200
    assert response.json() == {"available": True}


# Test function to check if a username is taken
@pytest.mark.parametrize("override_db_dependency", [EXISTING_USER], indirect=True)
def test_username_taken(client, override_db_dependency):
    """
    이미 사용 중인 사용자 이름 테스트.
    `override_db_dependency`가 `EXISTING_USER`를 반환하도록 설정하여
    데이터베이스에 사용자가 이미 존재하는 상황을 시뮬레이션합니다.
    """
    response = client.get("/api/auth/username/check", params={"username": EXISTING_USER.username})
    assert response.status_code == 200
    assert response.json() == {"available": False}
