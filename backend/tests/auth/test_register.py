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

# --- Test Data ---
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

@pytest.fixture(scope="module")
def client():
    """
    FastAPI TestClient fixture.
    """
    return TestClient(app)

def create_mock_session(user_to_return: Optional[DBUser] = None):
    """Helper to create a mock AsyncSession."""
    mock_session = MagicMock(spec=AsyncSession)

    # The create_user service makes a single `execute` call to check for
    # existing username or email. We mock the return value for that call.
    # This mock will be used inside an async function.
    async def mock_execute(*args, **kwargs):
        # This simulates `result = await db.execute(...)`
        mock_result = MagicMock()
        # This simulates `result.scalars().first()`
        mock_result.scalars.return_value.first.return_value = user_to_return
        return mock_result

    mock_session.execute = mock_execute

    # Mock other async methods
    mock_session.add = MagicMock()

    # When create_user is successful, it calls refresh on the new user object.
    # We need to make sure the mock can handle this.
    # This mock simulates populating the instance with DB-generated data.
    async def mock_refresh(instance, *args, **kwargs):
        if isinstance(instance, DBUser):
            # Simulate the database setting default/generated values
            instance.id = instance.id or 1
            instance.is_email_verified = instance.is_email_verified or False
            instance.created_at = instance.created_at or datetime.utcnow()
            # The User schema needs email_opt_in and role as well.
            instance.email_opt_in = getattr(instance, 'email_opt_in', False)
            instance.role = instance.role or 'user'
        return instance

    mock_session.refresh = mock_refresh
    mock_session.commit = AsyncMock()

    return mock_session

@pytest.fixture
def override_db_dependency(request):
    """Fixture to override the get_db dependency for a test."""
    user_to_return = request.param if hasattr(request, 'param') else None
    mock_session = create_mock_session(user_to_return)

    async def override_get_db():
        yield mock_session

    app.dependency_overrides[get_db] = override_get_db
    yield
    app.dependency_overrides.pop(get_db)

# --- Tests ---

@pytest.mark.parametrize("override_db_dependency", [None], indirect=True)
def test_register_success(client, override_db_dependency):
    """
    Test successful user registration with all required fields.
    The mock DB returns no existing users.
    """
    register_data = {
        "email": TEST_EMAIL,
        "password": TEST_PASSWORD,
        "confirmPassword": TEST_PASSWORD,
        "username": TEST_USERNAME,
        "emailAlarm": True,
        "bio": "This is a test user.",
        "region": "서울 강남구"
    }
    response = client.post("/auth/register", json=register_data)

    assert response.status_code == 201
    data = response.json()
    assert data["email"] == register_data["email"]
    assert data["username"] == register_data["username"]
    # The response model `User` does not include password_hash, email_opt_in, bio, or region.

@pytest.mark.parametrize("override_db_dependency", [None], indirect=True)
def test_register_missing_required_fields(client, override_db_dependency):
    """
    Test registration failure when required fields are missing.
    """
    register_data = {
        "email": TEST_EMAIL,
        # Missing password, username
    }
    response = client.post("/auth/register", json=register_data)
    assert response.status_code == 422  # Unprocessable Entity for validation errors

@pytest.mark.parametrize("override_db_dependency", [None], indirect=True)
def test_register_invalid_email_format(client, override_db_dependency):
    """
    Test registration failure with an invalid email format.
    """
    register_data = {
        "email": "invalid-email",
        "password": TEST_PASSWORD,
        "confirmPassword": TEST_PASSWORD,
        "username": TEST_USERNAME,
        "emailAlarm": True,
        "bio": "This is a test user.",
        "region": "서울 강남구"
    }
    response = client.post("/auth/register", json=register_data)
    assert response.status_code == 422

@pytest.mark.parametrize("override_db_dependency", [None], indirect=True)
def test_register_password_mismatch(client, override_db_dependency):
    """
    Test registration failure when password and confirmPassword do not match.
    """
    register_data = {
        "email": TEST_EMAIL,
        "password": TEST_PASSWORD,
        "confirmPassword": "mismatchedpassword",
        "username": TEST_USERNAME,
        "emailAlarm": True,
        "bio": "This is a test user.",
        "region": "서울 강남구"
    }
    response = client.post("/auth/register", json=register_data)
    assert response.status_code == 400
    assert response.json()["detail"] == "비밀번호가 일치하지 않습니다."

@pytest.mark.parametrize("override_db_dependency", [EXISTING_USER], indirect=True)
def test_register_existing_username(client, override_db_dependency):
    """
    Test registration failure when a username already exists.
    The mock DB is configured to return an existing user for the combined check.
    """
    user_data = {
        "email": "new@example.com", # A different email
        "password": TEST_PASSWORD,
        "confirmPassword": TEST_PASSWORD,
        "username": EXISTING_USER.username, # Use the username from the mocked existing user
        "emailAlarm": True,
        "bio": "This is a test user.",
        "region": "서울 강남구"
    }
    response = client.post("/auth/register", json=user_data)
    assert response.status_code == 400
    assert response.json()["detail"] == "이미 등록된 사용자 이름입니다."

@pytest.mark.parametrize("override_db_dependency", [EXISTING_USER], indirect=True)
def test_register_existing_email(client, override_db_dependency):
    """
    Test registration failure when an email already exists.
    The mock DB is configured to return an existing user for the combined check.
    """
    user_data = {
        "email": EXISTING_USER.email, # Use the email from the mocked existing user
        "password": TEST_PASSWORD,
        "confirmPassword": TEST_PASSWORD,
        "username": "newuser", # A different username
        "emailAlarm": True,
        "bio": "This is a test user.",
        "region": "서울 강남구"
    }
    response = client.post("/auth/register", json=user_data)
    assert response.status_code == 400
    assert response.json()["detail"] == "이미 등록된 이메일입니다."
