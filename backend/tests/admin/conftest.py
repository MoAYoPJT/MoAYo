"""
Admin 테스트 공통 설정 및 Fixture
"""
import pytest
from fastapi.testclient import TestClient
from unittest.mock import MagicMock, AsyncMock
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Optional, Dict, Any
from datetime import datetime

from src.main import app
from src.database import get_db
from src.admin.models import SourceSite as DBSourceSite
from src.admin.dependencies import get_admin_user
from src.auth.models import User


# --- Test Data ---
TEST_SITE_DATA = {
    "name": "테스트 사이트",
    "base_url": "https://www.testsite.com",
    "region_code": "11000",
    "description": "테스트 사이트 입니다.",
    "is_active": True,
    "url_tags": [
        {"name": "행사 및 축제", "url": "https://www.testsite.com/events"},
        {"name": "공지사항", "url": "https://www.testsite.com/notice"},
        {"name": "시정소식", "url": "https://www.testsite.com/news"}
    ]
}

TEST_SITE_DATA_MINIMAL = {
    "name": "테스트사이트",
    "base_url": "https://test.example.com"
}

# 테스트에 사용할 완전한 사이트 객체 정의 (DB 모델)
TEST_SITE_DB = DBSourceSite(
    site_id=1,
    name="테스트 사이트",
    base_url="https://www.testsite.com",
    description="테스트 사이트 입니다.",
    region_code="12345",
    is_active=True,
    url_tags=[
        {"name": "행사 및 축제", "url": "https://www.testsite.com/events"},
        {"name": "공지사항", "url": "https://www.testsite.com/notice"},
        {"name": "시정소식", "url": "https://www.testsite.com/news"}
    ],
    created_at=datetime.now(),
    updated_at=datetime.now()
)

# 테스트용 관리자 사용자 데이터
TEST_ADMIN_USER = User(
    id=1,
    email="admin@test.com",
    username="admin",
    password_hash="hashed_password",
    is_email_verified=True,
    role="admin",
    email_opt_in=True,
    created_at=datetime.now(),
    updated_at=datetime.now()
)


@pytest.fixture(scope="module")
def client():
    """
    FastAPI TestClient fixture.
    테스트 클라이언트를 생성하는 pytest fixture
    """
    return TestClient(app)


@pytest.fixture
def admin_auth_headers():
    """
    관리자 인증 헤더를 제공하는 fixture
    """
    return {"Authorization": "Bearer test_admin_token"}


def create_mock_session_for_site(site_to_return: Optional[Dict[str, Any]] = None, 
                                should_raise_exception: bool = False):
    """
    크롤링 사이트 관련 모의 AsyncSession을 생성하는 헬퍼 함수
    
    Args:
        site_to_return: 모의 세션이 반환할 사이트 객체 (없을 수도 있음)
        should_raise_exception: 예외를 발생시킬지 여부
    
    Returns:
        MagicMock: 모의된 AsyncSession 객체
    """
    mock_session = MagicMock(spec=AsyncSession)
    
    if should_raise_exception:
        mock_session.execute.side_effect = Exception("Database error")
        mock_session.commit.side_effect = Exception("Database error")
    else:
        # execute() 호출에 대한 모의 응답 설정
        async def mock_execute(*args, **kwargs):
            mock_result = MagicMock()
            
            if site_to_return:
                # scalars().first() 방식
                mock_result.scalars.return_value.first.return_value = site_to_return
                mock_result.scalars.return_value.one_or_none.return_value = site_to_return
                # scalar_one_or_none() 방식 (직접 호출)
                mock_result.scalar_one_or_none.return_value = site_to_return
                # scalars().all() 방식
                mock_result.scalars.return_value.all.return_value = [site_to_return]
            else:
                # scalars().first() 방식
                mock_result.scalars.return_value.first.return_value = None
                mock_result.scalars.return_value.one_or_none.return_value = None
                # scalar_one_or_none() 방식 (직접 호출)
                mock_result.scalar_one_or_none.return_value = None
                # scalars().all() 방식
                mock_result.scalars.return_value.all.return_value = []
            
            return mock_result
        
        mock_session.execute = mock_execute
        
        def mock_add(site_obj):
            site_obj.site_id = 1
            site_obj.created_at = datetime.now()
            site_obj.updated_at = datetime.now()
        # commit() 호출에 대한 모의 응답 설정
        mock_session.add = mock_add
        mock_session.commit = AsyncMock()
        mock_session.refresh = AsyncMock()
        mock_session.rollback = AsyncMock()
        mock_session.delete = AsyncMock()
        
    
    return mock_session


@pytest.fixture
def override_db_dependency_for_site(request):
    """
    크롤링 사이트 테스트에 대한 get_db 종속성을 재정의하는 fixture
    """
    # 테스트 함수의 마커에서 반환할 사이트와 예외 여부 가져오기
    site_to_return = getattr(request, 'param', {}).get('site', None)
    should_raise_exception = getattr(request, 'param', {}).get('exception', False)
    
    mock_session = create_mock_session_for_site(site_to_return, should_raise_exception)

    async def override_get_db():
        yield mock_session

    # 설정: 종속성 재정의
    app.dependency_overrides[get_db] = override_get_db

    yield # 테스트 실행

    # 정리: 재정의 제거
    app.dependency_overrides.pop(get_db)


@pytest.fixture
def override_auth_dependency():
    """
    인증 의존성을 모의 사용자로 재정의하는 fixture
    """
    async def override_get_admin_user():
        return TEST_ADMIN_USER
    
    # 설정: 인증 의존성 재정의
    app.dependency_overrides[get_admin_user] = override_get_admin_user
    
    yield  # 테스트 실행
    
    # 정리: 재정의 제거
    app.dependency_overrides.pop(get_admin_user)

