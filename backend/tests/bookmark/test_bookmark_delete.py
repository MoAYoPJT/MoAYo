"""
북마크 삭제(DELETE) 테스트
"""
import pytest


# --- 단일 북마크 삭제 테스트 (DELETE) ---

@pytest.mark.usefixtures("override_auth_dependency")
@pytest.mark.parametrize("override_db_dependency_for_bookmark",
                        [{"bookmark": "exists", "announcement_exists": True, "exception": False}], indirect=True)
def test_delete_bookmark_success(client, auth_headers, override_db_dependency_for_bookmark):
    """
    북마크 삭제 성공 테스트 (단일)
    """
    delete_response = client.delete(
        "/api/notifications/bookmark/101",
        headers=auth_headers
    )
    
    assert delete_response.status_code == 200
    data = delete_response.json()
    assert "message" in data
    assert "user_id" in data
    assert "announcement_id" in data
    assert data["announcement_id"] == 101


@pytest.mark.usefixtures("override_auth_dependency")
@pytest.mark.parametrize("override_db_dependency_for_bookmark",
                        [{"bookmark": None, "announcement_exists": False, "exception": False}], indirect=True)
def test_delete_bookmark_not_found(client, auth_headers, override_db_dependency_for_bookmark):
    """
    존재하지 않는 북마크 삭제 테스트
    """
    response = client.delete(
        "/api/notifications/bookmark/99999",
        headers=auth_headers
    )
    
    assert response.status_code == 404


def test_delete_bookmark_without_auth(client):
    """
    인증 없이 북마크 삭제 테스트
    """
    delete_response = client.delete("/api/notifications/bookmark/101")
    
    assert delete_response.status_code == 401


# --- 일괄 북마크 삭제 테스트 (PATCH) ---

@pytest.mark.usefixtures("override_auth_dependency")
@pytest.mark.parametrize("override_db_dependency_for_bookmark",
                        [{"bookmark": "exists", "announcement_exists": True, "exception": False}], indirect=True)
def test_delete_bookmarks_bulk_success(client, auth_headers, override_db_dependency_for_bookmark):
    """
    북마크 일괄 삭제 성공 테스트
    """
    response = client.patch(
        "/api/notifications/bookmark/delete",
        json={"announcement_ids": [101, 102, 103]},
        headers=auth_headers
    )
    
    assert response.status_code == 200
    data = response.json()
    assert "deleted_count" in data
    assert "failed_announcement_ids" in data
    assert "message" in data


@pytest.mark.usefixtures("override_auth_dependency")
@pytest.mark.parametrize("override_db_dependency_for_bookmark",
                        [{"bookmark": None, "announcement_exists": False, "exception": False}], indirect=True)
def test_delete_bookmarks_bulk_all_not_found(client, auth_headers, override_db_dependency_for_bookmark):
    """
    모두 존재하지 않는 북마크 일괄 삭제 테스트
    """
    response = client.patch(
        "/api/notifications/bookmark/delete",
        json={"announcement_ids": [999, 998, 997]},
        headers=auth_headers
    )
    
    assert response.status_code == 200
    data = response.json()
    assert data["deleted_count"] == 0
    assert len(data["failed_announcement_ids"]) == 3


def test_delete_bookmarks_bulk_without_auth(client):
    """
    인증 없이 북마크 일괄 삭제 테스트
    """
    response = client.patch(
        "/api/notifications/bookmark/delete",
        json={"announcement_ids": [101, 102, 103]}
    )
    
    assert response.status_code == 401


@pytest.mark.usefixtures("override_auth_dependency")
def test_delete_bookmarks_bulk_missing_announcement_ids(client, auth_headers):
    """
    announcement_ids 파라미터 누락 테스트
    """
    response = client.patch(
        "/api/notifications/bookmark/delete",
        json={},
        headers=auth_headers
    )
    
    assert response.status_code == 422


@pytest.mark.usefixtures("override_auth_dependency")
def test_delete_bookmarks_bulk_empty_list(client, auth_headers):
    """
    빈 리스트로 북마크 삭제 테스트
    """
    response = client.patch(
        "/api/notifications/bookmark/delete",
        json={"announcement_ids": []},
        headers=auth_headers
    )
    
    assert response.status_code == 422


@pytest.mark.usefixtures("override_auth_dependency")
@pytest.mark.parametrize("override_db_dependency_for_bookmark",
                        [{"bookmark": "exists", "announcement_exists": True, "exception": False}], indirect=True)
def test_delete_bookmarks_bulk_response_structure(client, auth_headers, override_db_dependency_for_bookmark):
    """
    일괄 북마크 삭제 응답 구조 테스트
    """
    response = client.patch(
        "/api/notifications/bookmark/delete",
        json={"announcement_ids": [101, 102]},
        headers=auth_headers
    )
    
    assert response.status_code == 200
    data = response.json()
    
    assert "deleted_count" in data
    assert "failed_announcement_ids" in data
    assert "message" in data
    
    assert isinstance(data["deleted_count"], int)
    assert isinstance(data["failed_announcement_ids"], list)
    assert isinstance(data["message"], str)
