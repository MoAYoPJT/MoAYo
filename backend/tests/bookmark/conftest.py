"""
북마크 테스트 공통 설정 및 Fixture
"""
import pytest
import re
from fastapi.testclient import TestClient
from unittest.mock import MagicMock, AsyncMock
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Optional, Dict, Any
from datetime import datetime

from src.main import app
from src.database import get_db
from src.auth.models import User
from src.auth.dependencies import get_current_user
from src.bookmark.models import Bookmark
from src.announcements.models import Announcement


# --- Test Data ---

# 테스트용 사용자 데이터
TEST_USER = User(
    id=1,
    email="test@example.com",
    username="testuser",
    password_hash="hashed_password",
    is_email_verified=True,
    role="user",
    email_opt_in=True,
    created_at=datetime.now(),
    updated_at=datetime.now()
)

# 테스트용 공지사항 데이터
TEST_ANNOUNCEMENT = Announcement(
    id=101,
    origin_url="https://example.com/announcement/101",
    title="테스트 공지사항",
    content_text="테스트 내용",
    announcement_type="notice",
    status="active",
    created_at=datetime.now(),
    updated_at=datetime.now()
)


# --- Fixtures ---

@pytest.fixture(scope="module")
def client():
    """
    FastAPI TestClient fixture.
    테스트 클라이언트를 생성하는 pytest fixture
    """
    return TestClient(app)


@pytest.fixture
def auth_headers():
    """
    인증 헤더를 제공하는 fixture
    """
    return {"Authorization": "Bearer test_token"}


@pytest.fixture
def override_auth_dependency():
    """
    인증 의존성을 모의 사용자로 재정의하는 fixture
    """
    async def override_get_current_user():
        return TEST_USER
    
    # 설정: 인증 의존성 재정의
    app.dependency_overrides[get_current_user] = override_get_current_user
    
    yield  # 테스트 실행
    
    # 정리: 재정의 제거
    app.dependency_overrides.pop(get_current_user)


def create_mock_session_for_bookmark(
    bookmark_to_return: Any = None,
    announcement_exists: bool = True,
    should_raise_exception: bool = False
):
    """
    북마크 관련 모의 AsyncSession을 생성하는 헬퍼 함수
    
    Args:
        bookmark_to_return: 모의 세션이 반환할 북마크 객체 (또는 "exists" 문자열)
        announcement_exists: 공지사항이 존재하는지 여부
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
            
            # 공지사항 조회 쿼리인지 북마크 조회 쿼리인지 구분
            query_str = str(args[0]) if args else ""
            
            if "announcements" in query_str.lower():
                # Announcement 조회 - id=101만 존재
                if announcement_exists:
                    # chaining을 위해 각 메서드를 모의
                    mock_scalar_result = MagicMock()
                    mock_scalar_result.return_value = TEST_ANNOUNCEMENT
                    mock_result.scalar_one_or_none = mock_scalar_result
                    mock_result.scalar_one = mock_scalar_result
                else:
                    mock_scalar_result = MagicMock()
                    mock_scalar_result.return_value = None
                    mock_result.scalar_one_or_none = mock_scalar_result
                    mock_result.scalar_one = mock_scalar_result
            else:
                # Bookmark 조회
                # "exists" 문자열인 경우 Mock Bookmark 반환
                if bookmark_to_return == "exists":
                    mock_bookmark = Bookmark(
                        user_id=1,
                        announcement_id=101,
                        created_at=datetime.now()
                    )
                    mock_scalar_result = MagicMock()
                    mock_scalar_result.return_value = mock_bookmark
                    mock_result.scalar_one_or_none = mock_scalar_result
                    mock_result.scalar_one = mock_scalar_result
                elif bookmark_to_return:
                    mock_scalar_result = MagicMock()
                    mock_scalar_result.return_value = bookmark_to_return
                    mock_result.scalar_one_or_none = mock_scalar_result
                    mock_result.scalar_one = mock_scalar_result
                else:
                    mock_scalar_result = MagicMock()
                    mock_scalar_result.return_value = None
                    mock_result.scalar_one_or_none = mock_scalar_result
                    mock_result.scalar_one = mock_scalar_result
            
            return mock_result
        
        mock_session.execute = mock_execute
        
        def mock_add(bookmark_obj):
            bookmark_obj.created_at = datetime.now()
        
        mock_session.add = mock_add
        mock_session.commit = AsyncMock()
        mock_session.refresh = AsyncMock()
        mock_session.rollback = AsyncMock()
        mock_session.delete = AsyncMock()
    
    return mock_session


@pytest.fixture
def override_db_dependency_for_bookmark(request):
    """
    북마크 테스트에 대한 get_db 종속성을 재정의하는 fixture
    """
    bookmark_to_return = getattr(request, 'param', {}).get('bookmark', None)
    bookmarks_to_return = getattr(request, 'param', {}).get('bookmarks', None)
    announcement_exists = getattr(request, 'param', {}).get('announcement_exists', True)
    should_raise_exception = getattr(request, 'param', {}).get('exception', False)
    
    mock_session = create_mock_session_for_bookmark(
        bookmark_to_return, 
        announcement_exists, 
        should_raise_exception
    )
    
    # 북마크 목록 조회를 위한 추가 처리
    if bookmarks_to_return is not None:
        async def mock_execute_for_bookmarks_list(*args, **kwargs):
            mock_result = MagicMock()
            
            # 모든 북마크 생성
            all_mock_bookmarks = []
            for bm_data in bookmarks_to_return:
                announcement_id = bm_data.get('announcement_id', 101)
                mock_bookmark = Bookmark(
                    user_id=1,
                    announcement_id=announcement_id,
                    created_at=datetime.now(),
                    announcement=TEST_ANNOUNCEMENT  # 공지사항 정보 포함
                )
                all_mock_bookmarks.append(mock_bookmark)
            
            # 페이징은 쿼리 파싱 대신 항상 전체를 반환하도록 함
            # (실제 DB에서는 SQLAlchemy가 offset/limit을 처리하므로)
            paginated_bookmarks = all_mock_bookmarks
            
            # unique().scalars().all() 체이닝을 위한 모의 설정
            mock_scalars = MagicMock()
            mock_scalars.all.return_value = paginated_bookmarks
            
            mock_unique = MagicMock()
            mock_unique.scalars.return_value = mock_scalars
            
            mock_result.unique.return_value = mock_unique
            
            return mock_result
        
        # 기존 execute를 대체
        async def new_execute(*args, **kwargs):
            # 북마크 목록 조회 쿼리 체크
            query_str = str(args[0]) if args else ""
            if "joinedload" in query_str.lower() or "select" in query_str.lower():
                return await mock_execute_for_bookmarks_list(*args, **kwargs)
            else:
                # 기존 로직 실행
                return await mock_session.execute(*args, **kwargs)
        
        mock_session.execute = new_execute
    
    async def override_get_db():
        yield mock_session
    
    # 설정: 종속성 재정의
    app.dependency_overrides[get_db] = override_get_db
    
    yield  # 테스트 실행
    
    # 정리: 재정의 제거
    app.dependency_overrides.pop(get_db)

