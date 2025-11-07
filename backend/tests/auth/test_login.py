import pytest
from fastapi.testclient import TestClient
from unittest.mock import MagicMock, AsyncMock
from datetime import datetime, timezone
from typing import Optional
from sqlalchemy.ext.asyncio import AsyncSession

from src.main import app
from src.database import get_db
from src.auth.models import User as DBUser
from src.auth.utils import get_password_hash

# --- 테스트 데이터 ---
TEST_USERNAME = "testuser"
TEST_PASSWORD = "SecurePassword123!"
TEST_EMAIL = "test@example.com"
HASHED_PASSWORD = get_password_hash(TEST_PASSWORD)

EXISTING_USER = DBUser(
    id=1,
    username="existinguser",
    email="existing@example.com",
    password_hash=get_password_hash("correctpassword123"),
    is_email_verified=True,
    role='user',
    email_opt_in=True,
    created_at=datetime.now(timezone.utc),
    location="서울 강남구"
)

UNVERIFIED_USER = DBUser(
    id=2,
    username="unverifieduser",
    email="unverified@example.com",
    password_hash=get_password_hash("correctpassword123"),
    is_email_verified=False,
    role='user',
    email_opt_in=True,
    created_at=datetime.now(timezone.utc),
    location="서울 강남구"
)

def create_login_data(**overrides):
    """로그인 요청 데이터를 생성하는 헬퍼 함수."""
    data = {
        "username": TEST_USERNAME,
        "password": TEST_PASSWORD
    }
    data.update(overrides)
    return data

@pytest.fixture(scope="module")
def client():
    """
    FastAPI TestClient 픽스처.
    """
    return TestClient(app)

def create_mock_session(user_to_return: Optional[DBUser] = None):
    """모의 AsyncSession을 생성하는 헬퍼 함수."""
    mock_session = MagicMock(spec=AsyncSession)

    async def mock_execute(*args, **kwargs):
        mock_result = MagicMock()
        mock_result.scalars.return_value.first.return_value = user_to_return
        return mock_result

    mock_session.execute = mock_execute
    mock_session.add = MagicMock()
    mock_session.refresh = AsyncMock()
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

# --- 테스트 케이스 ---

@pytest.mark.parametrize("override_db_dependency", [EXISTING_USER], indirect=True)
def test_login_success(client, override_db_dependency):
    """
    유효한 사용자 이름과 비밀번호로 로그인 성공 테스트
    """
    login_data = create_login_data(
        username=EXISTING_USER.username,
        password="correctpassword123"
    )
    response = client.post("/api/users/login", json=login_data)

    assert response.status_code == 200
    data = response.json()
    assert "access_token" in data
    assert "username" in data
    assert "region" in data
    assert isinstance(data["access_token"], str)
    assert isinstance(data["username"], str)
    assert isinstance(data["region"], str)
    assert len(data["access_token"]) > 0
    assert data["username"] == EXISTING_USER.username
    assert data["region"] == EXISTING_USER.location

@pytest.mark.parametrize("override_db_dependency", [None], indirect=True)
def test_login_user_not_found(client, override_db_dependency):
    """
    존재하지 않는 사용자로 로그인 실패 테스트
    """
    login_data = create_login_data(
        username="nonexistentuser",
        password="anypassword"
    )
    response = client.post("/api/users/login", json=login_data)

    assert response.status_code == 401
    assert response.json()["detail"] == "사용자 이름 또는 비밀번호가 올바르지 않습니다."

@pytest.mark.parametrize("override_db_dependency", [EXISTING_USER], indirect=True)
def test_login_wrong_password(client, override_db_dependency):
    """
    잘못된 비밀번호로 로그인 실패 테스트
    """
    login_data = create_login_data(
        username=EXISTING_USER.username,
        password="wrongpassword"
    )
    response = client.post("/api/users/login", json=login_data)

    assert response.status_code == 401
    assert response.json()["detail"] == "사용자 이름 또는 비밀번호가 올바르지 않습니다."

# @pytest.mark.parametrize("override_db_dependency", [UNVERIFIED_USER], indirect=True)
# def test_login_unverified_user(client, override_db_dependency):
#     """
#     이메일 인증되지 않은 사용자 로그인 실패 테스트
#     """
#     login_data = create_login_data(
#         username=UNVERIFIED_USER.username,
#         password="correctpassword123"
#     )
#     response = client.post("/api/users/login", json=login_data)

#     assert response.status_code == 401
#     assert response.json()["detail"] == "이메일 인증이 필요합니다."

@pytest.mark.parametrize("override_db_dependency", [None], indirect=True)
def test_login_missing_username(client, override_db_dependency):
    """
    사용자 이름 누락 시 로그인 실패 테스트
    """
    login_data = {
        "password": TEST_PASSWORD
    }
    response = client.post("/api/users/login", json=login_data)

    assert response.status_code == 422  # Validation error

@pytest.mark.parametrize("override_db_dependency", [None], indirect=True)
def test_login_missing_password(client, override_db_dependency):
    """
    비밀번호 누락 시 로그인 실패 테스트
    """
    login_data = {
        "username": TEST_USERNAME
    }
    response = client.post("/api/users/login", json=login_data)

    assert response.status_code == 422  # Validation error

@pytest.mark.parametrize("override_db_dependency", [None], indirect=True)
def test_login_empty_username(client, override_db_dependency):
    """
    빈 사용자 이름으로 로그인 실패 테스트
    """
    login_data = create_login_data(username="")
    response = client.post("/api/users/login", json=login_data)

    assert response.status_code == 401  # Validation error

@pytest.mark.parametrize("override_db_dependency", [None], indirect=True)
def test_login_empty_password(client, override_db_dependency):
    """
    빈 비밀번호로 로그인 실패 테스트
    """
    login_data = create_login_data(password="")
    response = client.post("/api/users/login", json=login_data)

    assert response.status_code == 401  # Validation error

# @pytest.mark.parametrize("override_db_dependency", [None], indirect=True)
# def test_login_invalid_json(client, override_db_dependency):
#     """
#     유효하지 않은 JSON 형식으로 로그인 실패 테스트
#     """
#     response = client.post(
#         "/api/users/login",
#         data="invalid json",
#         headers={"Content-Type": "application/json"}
#     )

#     assert response.status_code == 422

# @pytest.mark.parametrize("override_db_dependency", [EXISTING_USER], indirect=True)
# def test_login_case_insensitive_username(client, override_db_dependency):
#     """
#     사용자 이름 대소문자 구분 없이 로그인 성공 테스트
#     """
#     login_data = create_login_data(
#         username=EXISTING_USER.username.upper(),
#         password="correctpassword123"
#     )
#     response = client.post("/api/users/login", json=login_data)

#     # 이 테스트는 구현 방식에 따라 성공하거나 실패할 수 있음
#     # 현재는 성공할 것으로 예상하지만, 필요에 따라 수정 가능
#     assert response.status_code in [200, 401]

# @pytest.mark.parametrize("override_db_dependency", [EXISTING_USER], indirect=True)
# def test_login_whitespace_handling(client, override_db_dependency):
#     """
#     사용자 이름 앞뒤 공백 처리 테스트
#     """
#     login_data = create_login_data(
#         username=f"  {EXISTING_USER.username}  ",
#         password="correctpassword123"
#     )
#     response = client.post("/api/users/login", json=login_data)

#     # 이 테스트도 구현 방식에 따라 결과가 달라질 수 있음
#     assert response.status_code in [200, 401]
