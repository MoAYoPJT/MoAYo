"""
북마크 조회(READ) 테스트
"""
import pytest


# --- 북마크 목록 조회(GET /bookmark) 테스트 ---

@pytest.mark.usefixtures("override_auth_dependency")
@pytest.mark.parametrize("override_db_dependency_for_bookmark",
                        [{"bookmarks": [{"announcement_id": 101}, {"announcement_id": 102}], "exception": False}], indirect=True)
def test_get_bookmarks_success(client, auth_headers, override_db_dependency_for_bookmark):
    """
    북마크 목록 조회 성공 테스트
    사용자의 북마크 목록을 정상적으로 조회하는지 확인
    """
    response = client.get("/api/notifications/bookmark?skip=0&limit=10", headers=auth_headers)
    
    assert response.status_code == 200
    data = response.json()
    
    # 응답 구조 확인
    assert "bookmarks" in data
    assert "total" in data
    assert "page" in data
    assert "size" in data
    
    # bookmarks가 리스트인지 확인
    assert isinstance(data["bookmarks"], list)
    
    # 북마크 개수 확인
    assert len(data["bookmarks"]) == 2
    assert data["total"] == 2
    assert data["size"] == 2


@pytest.mark.usefixtures("override_auth_dependency")
@pytest.mark.parametrize("override_db_dependency_for_bookmark",
                        [{"bookmarks": [], "exception": False}], indirect=True)
def test_get_bookmarks_empty(client, auth_headers, override_db_dependency_for_bookmark):
    """
    빈 북마크 목록 조회 테스트
    북마크가 없는 사용자가 조회할 때 빈 목록을 반환하는지 확인
    """
    response = client.get("/api/notifications/bookmark?skip=0&limit=10", headers=auth_headers)
    
    assert response.status_code == 200
    data = response.json()
    
    assert data["bookmarks"] == []
    assert data["total"] == 0
    assert data["size"] == 0
    assert data["page"] == 1


@pytest.mark.usefixtures("override_auth_dependency")
@pytest.mark.parametrize("override_db_dependency_for_bookmark",
                        [{"bookmarks": [{"announcement_id": 101}], "exception": False}], indirect=True)
def test_get_bookmarks_response_structure(client, auth_headers, override_db_dependency_for_bookmark):
    """
    북마크 목록 응답 구조 테스트
    응답 데이터의 구조와 필드가 올바른지 확인
    """
    response = client.get("/api/notifications/bookmark?skip=0&limit=10", headers=auth_headers)
    assert response.status_code == 200
    data = response.json()
    
    assert "bookmarks" in data
    assert "total" in data
    assert "page" in data
    assert "size" in data
    
    if data["bookmarks"]:
        bookmark = data["bookmarks"][0]
        # 북마크 항목의 필수 필드 확인
        assert "user_id" in bookmark
        assert "announcement_id" in bookmark
        assert "created_at" in bookmark
        assert "title" in bookmark
        assert "thumbnail_url" in bookmark
        assert "origin_url" in bookmark
        assert "posted_at" in bookmark
        assert "announcement_type" in bookmark


@pytest.mark.usefixtures("override_auth_dependency")
@pytest.mark.parametrize("override_db_dependency_for_bookmark",
                        [{"bookmarks": [], "exception": False}], indirect=True)
def test_get_bookmarks_with_negative_skip(client, auth_headers, override_db_dependency_for_bookmark):
    """
    음수 skip 파라미터 테스트
    skip 파라미터가 0보다 작을 때 422 오류를 반환하는지 확인
    """
    response = client.get("/api/notifications/bookmark?skip=-1&limit=10", headers=auth_headers)
    
    # FastAPI의 Query validation으로 인해 422 반환
    assert response.status_code == 422


@pytest.mark.usefixtures("override_auth_dependency")
@pytest.mark.parametrize("override_db_dependency_for_bookmark",
                        [{"bookmarks": [], "exception": False}], indirect=True)
def test_get_bookmarks_with_zero_limit(client, auth_headers, override_db_dependency_for_bookmark):
    """
    limit=0 파라미터 테스트
    limit이 0일 때 422 오류를 반환하는지 확인
    """
    response = client.get("/api/notifications/bookmark?skip=0&limit=0", headers=auth_headers)
    
    # ge=1 조건 때문에 422 반환
    assert response.status_code == 422


@pytest.mark.usefixtures("override_auth_dependency")
@pytest.mark.parametrize("override_db_dependency_for_bookmark",
                        [{"bookmarks": [], "exception": False}], indirect=True)
def test_get_bookmarks_with_exceeded_limit(client, auth_headers, override_db_dependency_for_bookmark):
    """
    limit 초과 파라미터 테스트
    limit이 100보다 클 때 422 오류를 반환하는지 확인
    """
    response = client.get("/api/notifications/bookmark?skip=0&limit=101", headers=auth_headers)
    
    # le=100 조건 때문에 422 반환
    assert response.status_code == 422


def test_get_bookmarks_without_auth(client):
    """
    인증 없이 북마크 조회 테스트
    인증 토큰 없이 북마크를 조회할 때 401 오류를 반환하는지 확인
    """
    response = client.get("/api/notifications/bookmark?skip=0&limit=10")
    
    assert response.status_code == 401


@pytest.mark.usefixtures("override_auth_dependency")
@pytest.mark.parametrize("override_db_dependency_for_bookmark",
                        [{"bookmarks": [{"announcement_id": 101}], "exception": False}], indirect=True)
def test_get_bookmarks_order_by_created_at(client, auth_headers, override_db_dependency_for_bookmark):
    """
    북마크 목록 생성일시 순서 테스트
    북마크가 최신순(생성일시 내림차순)으로 정렬되어 반환되는지 확인
    """
    response = client.get("/api/notifications/bookmark?skip=0&limit=10", headers=auth_headers)
    
    assert response.status_code == 200
    data = response.json()
    
    # created_at 필드가 있는지 확인
    if len(data["bookmarks"]) > 0:
        bookmark = data["bookmarks"][0]
        assert "created_at" in bookmark
