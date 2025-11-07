import pytest
from fastapi.testclient import TestClient
from unittest.mock import MagicMock, AsyncMock
from datetime import datetime
from typing import Optional, List, Coroutine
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
    password_hash=get_password_hash("anypassword"),
    is_email_verified=False,
    role='user',
    email_opt_in=False,
)

def create_register_data(**overrides):
    """회원가입 요청 데이터를 생성하는 헬퍼 함수."""
    data = {
        "email": TEST_EMAIL,
        "password": TEST_PASSWORD,
        "confirmPassword": TEST_PASSWORD,
        "username": TEST_USERNAME,
        "email_opt_in": True,
        "bio": "This is a test user.",
        "region": "서울 강남구"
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

# --- 테스트 케이스 ---

@pytest.mark.parametrize("override_db_dependency", [None], indirect=True)
def test_register_success(client, override_db_dependency):
    """
    모든 필수 필드를 포함하여 성공적인 사용자 등록을 테스트
    """
    register_data = create_register_data()
    response = client.post("/api/auth/register", json=register_data)

    assert response.status_code == 201
    data = response.json()
    assert data["email"] == register_data["email"]
    assert data["username"] == register_data["username"]
    # 응답 모델 `User`에는 password_hash, email_opt_in, bio, region이 포함되지 않습니다.

@pytest.mark.parametrize("override_db_dependency", [None], indirect=True)
def test_register_success_without_bio(client, override_db_dependency):
    """
    선택적 필드인 'bio'가 누락되었을 때 성공적인 사용자 등록을 테스트.
    """
    register_data = create_register_data(
        email="test_no_bio@example.com",
        username="testuser_no_bio"
    )
    del register_data["bio"]  # 'bio' 필드를 명시적으로 제거
    response = client.post("/api/auth/register", json=register_data)

    assert response.status_code == 201, f"Expected status 201, but got {response.status_code}. Response: {response.text}"
    data = response.json()
    assert data["email"] == register_data["email"]
    assert data["username"] == register_data["username"]
    # 서비스는 누락된 'bio'를 None으로 설정하여 정상적으로 처리해야 합니다.


@pytest.mark.parametrize("override_db_dependency", [None], indirect=True)
def test_register_success_with_email_alarm_false(client, override_db_dependency):
    """
    'email_opt_in' 값이 False일 때 성공적인 사용자 등록을 테스트
    """
    register_data = create_register_data(
        email="test_alarm_false@example.com",
        username="testuser_alarm_false",
        email_opt_in=False
    )
    response = client.post("/api/auth/register", json=register_data)

    assert response.status_code == 201
    data = response.json()
    assert data["email"] == register_data["email"]
    assert data["username"] == register_data["username"]


@pytest.mark.parametrize("override_db_dependency", [None], indirect=True)
def test_register_missing_required_fields(client, override_db_dependency):
    """
    필수 필드가 누락되었을 때 등록 실패
    """
    register_data = {
        "email": TEST_EMAIL,
        # Missing password, username
    }
    response = client.post("/api/auth/register", json=register_data)
    assert response.status_code == 422  # Unprocessable Entity for validation errors

    # email_opt_in 필드가 없는 경우도 테스트.
    register_data_no_alarm = create_register_data(
        email="test_no_alarm@example.com",
        username="testuser_no_alarm"
    )
    del register_data_no_alarm["email_opt_in"]
    response_no_alarm = client.post("/api/auth/register", json=register_data_no_alarm)
    assert response_no_alarm.status_code == 422

@pytest.mark.parametrize("override_db_dependency", [None], indirect=True)
def test_register_invalid_email_format(client, override_db_dependency):
    """
    유효하지 않은 이메일 형식으로 인한 등록 실패
    """
    register_data = create_register_data(email="invalid-email")
    response = client.post("/api/auth/register", json=register_data)
    assert response.status_code == 422

@pytest.mark.parametrize("override_db_dependency", [None], indirect=True)
def test_register_password_mismatch(client, override_db_dependency):
    """
    비밀번호와 비밀번호 확인이 일치하지 않을 때 등록 실패
    """
    register_data = create_register_data(confirmPassword="mismatchedpassword")
    response = client.post("/api/auth/register", json=register_data)
    assert response.status_code == 400
    assert response.json()["detail"] == "비밀번호가 일치하지 않습니다."

@pytest.mark.parametrize("override_db_dependency", [EXISTING_USER], indirect=True)
def test_register_existing_username(client, override_db_dependency):
    """
    사용자 이름이 이미 존재할 때 등록 실패
    """
    user_data = create_register_data(
        email="new@example.com",
        username=EXISTING_USER.username
    )
    response = client.post("/api/auth/register", json=user_data)
    assert response.status_code == 400
    assert response.json()["detail"] == "이미 등록된 사용자 이름입니다."

@pytest.mark.parametrize("override_db_dependency", [EXISTING_USER], indirect=True)
def test_register_existing_email(client, override_db_dependency):
    """
    이메일이 이미 존재할 때 등록 실패
    """
    user_data = create_register_data(
        email=EXISTING_USER.email,
        username="newuser"
    )
    response = client.post("/api/auth/register", json=user_data)
    assert response.status_code == 400
    assert response.json()["detail"] == "이미 등록된 이메일입니다."
