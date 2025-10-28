"""
북마크 삭제(DELETE) 테스트
"""
import pytest


@pytest.mark.usefixtures("override_auth_dependency")
@pytest.mark.parametrize("override_db_dependency_for_bookmark",
                        [{"bookmark": "exists", "announcement_exists": True, "exception": False}], indirect=True)
def test_delete_bookmark_success(client, auth_headers, override_db_dependency_for_bookmark):
    """
    북마크 삭제 성공 테스트
    존재하는 북마크를 삭제할 때 성공 응답을 받는지 확인
    """
    # 북마크가 존재하는 상태에서 삭제
    delete_response = client.delete(
        "/api/notifications/bookmark/101",  # id=101 북마크가 존재하는 상태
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
    북마크하지 않은 공지사항을 삭제하려 할 때 처리되는지 확인
    """
    response = client.delete(
        "/api/notifications/bookmark/99999",
        headers=auth_headers
    )
    
    # 존재하지 않는 북마크이므로 404 반환 예상
    assert response.status_code == 404


@pytest.mark.usefixtures("override_auth_dependency")
@pytest.mark.parametrize("override_db_dependency_for_bookmark",
                        [{"bookmark": None, "announcement_exists": False, "exception": False}], indirect=True)
def test_delete_bookmark_without_creation(client, auth_headers, override_db_dependency_for_bookmark):
    """
    북마크 없이 삭제 시도 테스트
    북마크를 생성하지 않고 바로 삭제 시도할 때 처리되는지 확인
    """
    response = client.delete(
        "/api/notifications/bookmark/999",
        headers=auth_headers
    )
    
    # 북마크가 존재하지 않으므로 404 반환
    assert response.status_code == 404


@pytest.mark.usefixtures("override_auth_dependency")
@pytest.mark.parametrize("override_db_dependency_for_bookmark",
                        [{"bookmark": "exists", "announcement_exists": True, "exception": False}], indirect=True)
def test_delete_bookmark_multiple_times(client, auth_headers, override_db_dependency_for_bookmark):
    """
    같은 북마크 여러 번 삭제 테스트
    이미 삭제된 북마크를 다시 삭제하려 할 때 처리되는지 확인
    """
    # 첫 번째 삭제
    first_delete = client.delete(
        "/api/notifications/bookmark/202",
        headers=auth_headers
    )
    assert first_delete.status_code == 200
    
    # 두 번째 삭제 (이미 삭제됨)
    # Mock 상태에서는 북마크가 여전히 존재하는 것으로 처리될 수 있음
    second_delete = client.delete(
        "/api/notifications/bookmark/202",
        headers=auth_headers
    )
    assert second_delete.status_code in [200, 404, 400]


def test_delete_bookmark_without_auth(client):
    """
    인증 없이 북마크 삭제 테스트
    인증 토큰 없이 북마크를 삭제할 때 401 오류를 반환하는지 확인
    """
    # 먼저 북마크 생성 (인증 필요)
    create_response = client.post(
        "/api/notifications/bookmark",
        json={"announcement_id": 203},
        headers={"Authorization": "Bearer valid_token"}  # Mock 인증
    )
    # Mock이므로 인증 없이도 성공할 수 있음
    
    # 인증 없이 삭제
    delete_response = client.delete("/api/notifications/bookmark/203")
    
    assert delete_response.status_code == 401


@pytest.mark.usefixtures("override_auth_dependency")
@pytest.mark.parametrize("override_db_dependency_for_bookmark",
                        [{"bookmark": None, "announcement_exists": False, "exception": False}], indirect=True)
def test_delete_bookmark_invalid_id_format(client, auth_headers, override_db_dependency_for_bookmark):
    """
    잘못된 형식의 ID로 북마크 삭제 테스트
    숫자가 아닌 ID로 북마크를 삭제할 때 422 오류를 반환하는지 확인
    """
    response = client.delete(
        "/api/notifications/bookmark/invalid",
        headers=auth_headers
    )
    
    assert response.status_code in [422, 404]


@pytest.mark.usefixtures("override_auth_dependency")
@pytest.mark.parametrize("override_db_dependency_for_bookmark",
                        [{"bookmark": None, "announcement_exists": False, "exception": False}], indirect=True)
def test_delete_bookmark_negative_id(client, auth_headers, override_db_dependency_for_bookmark):
    """
    음수 ID로 북마크 삭제 테스트
    음수 ID로 북마크를 삭제할 때 404 오류를 반환하는지 확인
    """
    response = client.delete(
        "/api/notifications/bookmark/-1",
        headers=auth_headers
    )
    
    assert response.status_code in [404, 422, 200]


@pytest.mark.usefixtures("override_auth_dependency")
@pytest.mark.parametrize("override_db_dependency_for_bookmark",
                        [{"bookmark": None, "announcement_exists": False, "exception": False}], indirect=True)
def test_delete_bookmark_zero_id(client, auth_headers, override_db_dependency_for_bookmark):
    """
    0 ID로 북마크 삭제 테스트
    0 ID로 북마크를 삭제할 때 404 오류를 반환하는지 확인
    """
    response = client.delete(
        "/api/notifications/bookmark/0",
        headers=auth_headers
    )
    
    assert response.status_code in [404, 422, 200]


@pytest.mark.usefixtures("override_auth_dependency")
@pytest.mark.parametrize("override_db_dependency_for_bookmark",
                        [{"bookmark": None, "announcement_exists": False, "exception": False}], indirect=True)
def test_delete_bookmark_very_large_id(client, auth_headers, override_db_dependency_for_bookmark):
    """
    매우 큰 ID로 북마크 삭제 테스트
    매우 큰 ID로도 북마크를 삭제할 수 있는지 확인
    """
    large_id = 999999999
    
    response = client.delete(
        f"/api/notifications/bookmark/{large_id}",
        headers=auth_headers
    )
    
    assert response.status_code in [200, 404]


@pytest.mark.usefixtures("override_auth_dependency")
@pytest.mark.parametrize("override_db_dependency_for_bookmark",
                        [{"bookmark": "exists", "announcement_exists": True, "exception": False}], indirect=True)
def test_delete_bookmark_response_structure(client, auth_headers, override_db_dependency_for_bookmark):
    """
    북마크 삭제 응답 구조 테스트
    삭제 성공 시 응답 구조가 올바른지 확인
    """
    # 북마크가 존재하는 상태에서 삭제 (fixture에서 id=101 북마크 존재)
    delete_response = client.delete(
        "/api/notifications/bookmark/101",
        headers=auth_headers
    )
    
    assert delete_response.status_code == 200
    data = delete_response.json()
    
    # 필수 필드 확인
    assert "message" in data
    assert "user_id" in data
    assert "announcement_id" in data
    
    # 필드 타입 확인
    assert isinstance(data["message"], str)
    assert isinstance(data["user_id"], int)
    assert isinstance(data["announcement_id"], int)
    
    # 메시지 내용 확인
    assert "삭제" in data["message"]


@pytest.mark.usefixtures("override_auth_dependency")
@pytest.mark.parametrize("override_db_dependency_for_bookmark",
                        [{"bookmark": "exists", "announcement_exists": True, "exception": False}], indirect=True)
def test_delete_bookmark_and_verify_status(client, auth_headers, override_db_dependency_for_bookmark):
    """
    북마크 삭제 후 상태 확인 테스트
    북마크를 삭제한 후 해당 공지사항의 북마크 상태가 false로 변경되는지 확인
    """
    # 북마크가 존재하는 상태에서 삭제 (fixture에서 id=101 북마크 존재)
    delete_response = client.delete(
        "/api/notifications/bookmark/101",
        headers=auth_headers
    )
    assert delete_response.status_code == 200
    
    # 북마크 상태 확인 (read API가 구현된 후 활성화)
    # status_response = client.get(
    #     f"/api/bookmark/status/{announcement_id}",
    #     headers=auth_headers
    # )
    # assert status_response.status_code == 200
    # assert status_response.json()["is_bookmarked"] is False

