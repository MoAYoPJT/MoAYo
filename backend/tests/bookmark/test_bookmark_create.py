"""
북마크 생성(CREATE) 테스트
"""
import pytest
from datetime import datetime


@pytest.mark.usefixtures("override_auth_dependency")
@pytest.mark.parametrize("override_db_dependency_for_bookmark",
                        [{"bookmark": None, "announcement_exists": True, "exception": False}], indirect=True)
def test_create_bookmark_success(client, auth_headers, override_db_dependency_for_bookmark):
    """
    북마크 생성 성공 테스트
    올바른 공지사항 ID로 북마크를 생성할 때 성공 응답을 받는지 확인
    """
    response = client.post(
        "/api/notifications/bookmark",
        json={"announcement_id": 101},
        headers=auth_headers
    )
    
    assert response.status_code == 201
    data = response.json()
    assert "user_id" in data
    assert "announcement_id" in data
    assert data["announcement_id"] == 101
    assert "created_at" in data
    assert "message" in data
    assert data["message"] == "북마크가 생성되었습니다."


@pytest.mark.usefixtures("override_auth_dependency")
@pytest.mark.parametrize("override_db_dependency_for_bookmark",
                        [{"bookmark": "exists", "announcement_exists": True, "exception": False}], indirect=True)
def test_create_bookmark_duplicate(client, auth_headers, override_db_dependency_for_bookmark):
    """
    중복 북마크 생성 테스트
    이미 북마크된 공지사항에 대해 중복 북마크 시도를 할 때 처리되는지 확인
    """
    # 북마크가 이미 있는 상태에서 다시 생성 시도 (id=101)
    response = client.post(
        "/api/notifications/bookmark",
        json={"announcement_id": 101},
        headers=auth_headers
    )
    # 중복 북마크이므로 400 또는 409 반환 예상
    assert response.status_code in [400, 409]


@pytest.mark.usefixtures("override_auth_dependency")
def test_create_bookmark_missing_announcement_id(client, auth_headers):
    """
    공지사항 ID 누락 테스트
    announcement_id 파라미터가 없을 때 422 오류를 반환하는지 확인
    """
    response = client.post(
        "/api/notifications/bookmark",
        headers=auth_headers
    )
    
    assert response.status_code == 422


@pytest.mark.usefixtures("override_auth_dependency")
@pytest.mark.parametrize("override_db_dependency_for_bookmark",
                        [{"bookmark": None, "announcement_exists": False, "exception": False}], indirect=True)
def test_create_bookmark_invalid_announcement_id(client, auth_headers, override_db_dependency_for_bookmark):
    """
    잘못된 공지사항 ID 테스트
    음수나 0인 ID로 북마크를 생성할 때 404 오류를 반환하는지 확인
    (공지사항이 존재하지 않으므로)
    """
    # 음수 ID
    response = client.post(
        "/api/notifications/bookmark",
        json={"announcement_id": -1},
        headers=auth_headers
    )
    assert response.status_code == 404
    
    # 0 ID
    response = client.post(
        "/api/notifications/bookmark",
        json={"announcement_id": 0},
        headers=auth_headers
    )
    assert response.status_code == 404


def test_create_bookmark_without_auth(client):
    """
    인증 없이 북마크 생성 테스트
    인증 토큰 없이 북마크를 생성할 때 401 오류를 반환하는지 확인
    """
    # Fixture를 적용하지 않으므로 실제 인증 오류 발생
    response = client.post(
        "/api/notifications/bookmark",
        json={"announcement_id": 101}
    )
    
    assert response.status_code == 401


@pytest.mark.usefixtures("override_auth_dependency")
@pytest.mark.parametrize("override_db_dependency_for_bookmark",
                        [{"bookmark": None, "announcement_exists": False, "exception": False}], indirect=True)
def test_create_bookmark_announcement_not_found(client, auth_headers, override_db_dependency_for_bookmark):
    """
    존재하지 않는 공지사항 북마크 생성 테스트
    존재하지 않는 공지사항 ID로 북마크를 생성할 때 404 오류를 반환하는지 확인
    """
    response = client.post(
        "/api/notifications/bookmark",
        json={"announcement_id": 99999},
        headers=auth_headers
    )
    
    assert response.status_code == 404
    data = response.json()
    assert "detail" in data
    assert "북마크를 찾을 수 없습니다" in data["detail"] or "공지사항" in data["detail"]


@pytest.mark.usefixtures("override_auth_dependency")
@pytest.mark.parametrize("override_db_dependency_for_bookmark",
                        [{"bookmark": None, "announcement_exists": False, "exception": False}], indirect=True)
def test_create_bookmark_very_large_id(client, auth_headers, override_db_dependency_for_bookmark):
    """
    매우 큰 ID로 북마크 생성 테스트
    매우 큰 공지사항 ID로도 북마크를 생성할 수 있는지 확인
    """
    large_id = 999999999
    
    # announcement_exists=False이므로 404 오류 예상
    response = client.post(
        "/api/notifications/bookmark",
        json={"announcement_id": large_id},
        headers=auth_headers
    )
    
    # 존재하지 않는 공지사항이므로 404 반환
    assert response.status_code == 404


@pytest.mark.usefixtures("override_auth_dependency")
@pytest.mark.parametrize("override_db_dependency_for_bookmark",
                        [{"bookmark": None, "announcement_exists": True, "exception": False}], indirect=True)
def test_create_bookmark_response_structure(client, auth_headers, override_db_dependency_for_bookmark):
    """
    북마크 생성 응답 구조 테스트
    생성된 북마크의 응답 구조가 올바른지 확인
    """
    response = client.post(
        "/api/notifications/bookmark",
        json={"announcement_id": 101},
        headers=auth_headers
    )
    
    assert response.status_code == 201
    data = response.json()
    
    # 필수 필드 확인
    assert "user_id" in data
    assert "announcement_id" in data
    assert "created_at" in data
    assert "message" in data
    
    # 필드 타입 확인
    assert isinstance(data["user_id"], int)
    assert isinstance(data["announcement_id"], int)
    assert isinstance(data["created_at"], str)
    assert isinstance(data["message"], str)

