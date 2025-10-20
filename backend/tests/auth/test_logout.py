import pytest
from fastapi.testclient import TestClient
from unittest.mock import MagicMock, AsyncMock, patch, ANY
import jwt
from datetime import datetime, timezone
from typing import Optional
from sqlalchemy.ext.asyncio import AsyncSession

from src.main import app
from src.auth.dependencies import oauth2_scheme, get_current_user
from src.database import get_db
from src.auth.models import User as DBUser, TokenBlacklist
from src.auth.utils import get_password_hash
from src.auth.service import create_access_token

# --- 테스트 데이터 ---
TEST_USERNAME = "testuser"
TEST_PASSWORD = "SecurePassword123!"
TEST_EMAIL = "test@example.com"
HASHED_PASSWORD = get_password_hash(TEST_PASSWORD)

TEST_USER = DBUser(
    id=1,
    username=TEST_USERNAME,
    email=TEST_EMAIL,
    password_hash=HASHED_PASSWORD,
    is_email_verified=True,
    role='user',
    email_opt_in=True,
    created_at=datetime.now(timezone.utc),
    location="서울 강남구"
)

def create_mock_session(user_to_return: Optional[DBUser] = None):
    """모의 AsyncSession을 생성하는 헬퍼 함수."""
    mock_session = MagicMock(spec=AsyncSession)

    async def mock_execute(*args, **kwargs):
        # is_token_blacklisted 쿼리 시뮬레이션
        mock_result = MagicMock()
        mock_result.scalars.return_value.first.return_value = user_to_return
        return mock_result

    mock_session.execute = mock_execute
    mock_session.add = MagicMock()
    # revoke_refresh_token, add_token_to_blacklist에서 호출됨
    mock_session.commit = AsyncMock()
    # logout_user 내의 서비스 함수들이 비동기이므로 모의 처리
    mock_session.refresh = AsyncMock()
    mock_session.commit = AsyncMock()

    return mock_session

@pytest.fixture(scope="module")
def client():
    """
    FastAPI TestClient 픽스처.
    """
    return TestClient(app)

@pytest.fixture
def override_db_dependency():
    """테스트를 위해 get_db 의존성을 재정의하는 픽스처."""
    mock_session = create_mock_session(TEST_USER)

    async def override_get_db():
        yield mock_session

    app.dependency_overrides[get_db] = override_get_db
    yield
    app.dependency_overrides.pop(get_db)

@pytest.fixture
def auth_token():
    """테스트용 인증 토큰을 생성하는 픽스처."""
    return create_access_token(data={"sub": TEST_USERNAME})

# --- 테스트 케이스 ---

@patch('src.users.service.revoke_refresh_token', new_callable=AsyncMock)
@patch('src.users.service.add_token_to_blacklist', new_callable=AsyncMock)
def test_logout_success(mock_add_to_blacklist, mock_revoke_token, client, override_db_dependency, auth_token):
    """
    유효한 사용자로 로그아웃 성공 테스트
    """
    # get_current_user 의존성을 모의(mock)하여 TEST_USER를 반환하도록 설정
    app.dependency_overrides[get_current_user] = lambda: TEST_USER

    response = client.get(
        "/api/users/logout",
        headers={"Authorization": f"Bearer {auth_token}"}
    )

    assert response.status_code == 200
    assert response.json() == {"message": "로그아웃 되었습니다."}

    # 서비스 함수들이 올바르게 호출되었는지 확인
    mock_revoke_token.assert_called_once_with(ANY, TEST_USER.id) # revoke_refresh_token
    mock_add_to_blacklist.assert_called_once_with(ANY, auth_token) # add_token_to_blacklist

    # 테스트가 끝나면 의존성 재정의를 원래대로 복구
    app.dependency_overrides.pop(get_current_user)

def test_logout_unauthorized(client):
    """
    인증되지 않은 사용자의 로그아웃 실패 테스트
    """
    response = client.get("/api/users/logout")

    assert response.status_code == 401
    assert response.json()["detail"] == "Not authenticated"

def test_logout_with_invalid_token(client):
    """
    유효하지 않은 토큰으로 로그아웃 실패 테스트
    """
    response = client.get(
        "/api/users/logout",
        headers={"Authorization": "Bearer invalid_token"}
    )
    assert response.status_code == 401
    assert "Could not validate credentials" in response.json()["detail"]

@patch('src.users.service.revoke_refresh_token', new_callable=AsyncMock)
@patch('src.users.service.add_token_to_blacklist', new_callable=AsyncMock)
def test_access_protected_route_with_logged_out_token(mock_add_to_blacklist, mock_revoke_token, client):
    """
    로그아웃된 토큰으로 보호된 API 접근 시 실패하는지 테스트
    """
    # 1. 유효한 사용자 및 토큰 생성
    token = create_access_token(data={"sub": TEST_USER.username})
    headers = {"Authorization": f"Bearer {token}"}

    # 2. 로그아웃을 시뮬레이션하여 토큰을 블랙리스트에 추가하는 로직이 호출되도록 함
    #    실제 DB 대신, get_current_user가 블랙리스트를 확인하도록 모의(mock) 설정
    blacklisted_jti = jwt.decode(token, options={"verify_signature": False})['jti']

    # 3. DB 모의(mock) 설정: is_token_blacklisted가 True를 반환하도록 설정
    mock_session = create_mock_session(user_to_return=TEST_USER)
    original_execute = mock_session.execute

    async def mock_execute_for_blacklist(*args, **kwargs):
        # TokenBlacklist 쿼리인 경우, 블랙리스트된 토큰 객체를 반환
        if 'token_blacklist' in str(args[0]):
            mock_result = MagicMock()
            mock_result.scalars.return_value.first.return_value = TokenBlacklist(jti=blacklisted_jti, expires_at=datetime.now(timezone.utc))
            return mock_result
        # 그 외의 쿼리는 원래대로 동작
        return await original_execute(*args, **kwargs)

    mock_session.execute = mock_execute_for_blacklist
    app.dependency_overrides[get_db] = lambda: mock_session

    # 4. 로그아웃된 토큰으로 보호된 엔드포인트(/api/users/me) 접근 시도
    response = client.get("/api/users/me", headers=headers)

    # 5. 401 Unauthorized 응답 확인
    assert response.status_code == 401
    assert response.json()["detail"] == "Could not validate credentials"

    # 의존성 재정의 원상 복구
    app.dependency_overrides.pop(get_db)
