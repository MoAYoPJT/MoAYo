import pytest
from fastapi.testclient import TestClient
from unittest.mock import MagicMock
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Optional

# Import the main app and dependencies
from src.main import app
from src.database import get_db
from src.auth.models import User as DBUser
from src.auth.utils import get_password_hash

# --- Test Data ---
# 테스트에 사용할 사용자 이름 정의
TEST_USERNAME = "testuser"
# 테스트에 사용할 비밀번호 정의
TEST_PASSWORD = "testpassword"
# 테스트에 사용할 이메일 주소 정의
TEST_EMAIL = "test@example.com"
# 테스트 비밀번호의 해시된 버전 생성
HASHED_PASSWORD = get_password_hash(TEST_PASSWORD)
# 테스트에 사용할 완전한 사용자 객체 정의
TEST_USER = DBUser(
    id=1,
    username=TEST_USERNAME,
    email=TEST_EMAIL,
    password_hash=HASHED_PASSWORD,
    is_email_verified=False,
    role='user',
    email_opt_in=False,
)

@pytest.fixture(scope="module")
def client():
    """
    FastAPI TestClient fixture.
    테스트 클라이언트를 생성하는 pytest fixture
    FastAPI 애플리케이션에 HTTP 요청을 보내기 위한 테스트용 클라이언트
    """
    return TestClient(app)

def create_mock_session(user_to_return: Optional[DBUser]):
    """
    Helper to create a mock AsyncSession that returns a specific user.
    특정 사용자를 반환하는 모의(mock) AsyncSession을 생성하는 헬퍼 함수
    데이터베이스 세션을 모방하여 테스트 환경에서 사용
    
    Args:
        user_to_return: 모의 세션이 반환할 사용자 객체 (없을 수도 있음)
    
    Returns:
        MagicMock: 모의된 AsyncSession 객체
    """
    mock_result = MagicMock()
    # .scalars().first()는 라우터에서 사용자를 가져올 때 호출하는 메서드
    mock_result.scalars.return_value.first.return_value = user_to_return

    mock_session = MagicMock(spec=AsyncSession)
    # select(...)에 대한 db.execute() 호출을 시뮬레이션
    mock_session.execute.return_value = mock_result
    return mock_session

@pytest.fixture
def override_db_dependency(request):
    """
    Fixture to override the get_db dependency for a test.
    테스트에 대한 get_db 종속성을 재정의하는 fixture
    request.param을 사용하여 모의 DB가 어떤 사용자(또는 없음)를 반환할지 결정
    
    Args:
        request: pytest request 객체로부터 param을 가져옴
    """
    
    # 테스트 함수의 마커에서 반환할 사용자 가져오기
    user_to_return = request.param if hasattr(request, 'param') else TEST_USER
    
    mock_session = create_mock_session(user_to_return)

    async def override_get_db():
        yield mock_session

    # 설정: 종속성 재정의
    app.dependency_overrides[get_db] = override_get_db

    yield # 테스트 실행

    # 정리: 재정의 제거
    app.dependency_overrides.pop(get_db)

# --- Tests ---

@pytest.mark.parametrize("override_db_dependency", [TEST_USER], indirect=True)
def test_successful_login(client, override_db_dependency):
    """
    Test successful login with correct credentials.
    올바른 자격 증명으로 로그인 성공 테스트
    """
    response = client.post(
        "/auth/login",
        json={"username": TEST_USERNAME, "password": TEST_PASSWORD}
    )
    
    assert response.status_code == 200
    data = response.json()
    assert "access_token" in data
    assert data["token_type"] == "bearer"

@pytest.mark.parametrize("override_db_dependency", [TEST_USER], indirect=True)
def test_login_incorrect_password(client, override_db_dependency):
    """
    Test failed login with incorrect password.
    The mock session returns the user, but the password verification fails.
    잘못된 비밀번호로 로그인 실패 테스트
    모의 세션은 사용자를 반환하지만 비밀번호 확인은 실패함
    """
    response = client.post(
        "/auth/login",
        json={"username": TEST_USERNAME, "password": "wrongpassword"}
    )
    
    assert response.status_code == 401
    assert response.json()["detail"] == "사용자 이름 또는 비밀번호가 잘못되었습니다."

@pytest.mark.parametrize("override_db_dependency", [None], indirect=True)
def test_login_non_existent_user(client, override_db_dependency):
    """
    Test failed login with a non-existent user.
    The mock session must return None for the user query.
    존재하지 않는 사용자로 로그인 실패 테스트
    모의 세션은 사용자 쿼리에 대해 None을 반환해야 함
    """
    response = client.post(
        "/auth/login",
        json={"username": "nonexistent", "password": "anypassword"}
    )
    
    assert response.status_code == 401
    assert response.json()["detail"] == "사용자 이름 또는 비밀번호가 잘못되었습니다."
