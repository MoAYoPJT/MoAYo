"""
크롤링 사이트 삭제(DELETE) 테스트
"""
import pytest
from .conftest import TEST_SITE_DB


# --- 삭제(DELETE) 테스트 ---

@pytest.mark.parametrize("override_db_dependency_for_site", 
                        [{"site": TEST_SITE_DB, "exception": False}], indirect=True)
def test_delete_site_success(client, override_db_dependency_for_site, override_auth_dependency, admin_auth_headers):
    """
    사이트 삭제 성공 테스트
    존재하는 사이트를 삭제할 때 정상적으로 삭제되는지 확인
    """
    site_id = 1
    response = client.delete(f"/api/admin/site/{site_id}", headers=admin_auth_headers)
    
    assert response.status_code == 200


@pytest.mark.parametrize("override_db_dependency_for_site", 
                        [{"site": None, "exception": False}], indirect=True)
def test_delete_site_not_found(client, override_db_dependency_for_site, override_auth_dependency, admin_auth_headers):
    """
    존재하지 않는 사이트 삭제 테스트
    없는 사이트 ID로 삭제 시 404 에러를 반환하는지 확인
    """
    site_id = 999
    response = client.delete(f"/api/admin/site/{site_id}", headers=admin_auth_headers)
    
    assert response.status_code == 404
    data = response.json()
    assert "detail" in data


@pytest.mark.parametrize("override_db_dependency_for_site", 
                        [{"site": TEST_SITE_DB, "exception": False}], indirect=True)
def test_delete_site_verify_response(client, override_db_dependency_for_site, override_auth_dependency, admin_auth_headers):
    """
    사이트 삭제 시 응답 테스트
    삭제 성공 시 200 OK와 성공 메시지를 반환하는지 확인
    """
    site_id = 1
    
    # 삭제
    delete_response = client.delete(f"/api/admin/site/{site_id}", headers=admin_auth_headers)
    
    # 200 OK 반환 확인
    assert delete_response.status_code == 200
    
    # 응답 메시지 확인
    data = delete_response.json()
    assert "message" in data
    assert "id" in data
    assert data["id"] == site_id


@pytest.mark.parametrize("override_db_dependency_for_site", 
                        [{"site": None, "exception": True}], indirect=True)
def test_delete_site_database_error(client, override_db_dependency_for_site, override_auth_dependency, admin_auth_headers):
    """
    사이트 삭제 시 데이터베이스 오류 테스트
    데이터베이스 오류 발생 시 500 에러를 반환하는지 확인
    """
    site_id = 1
    response = client.delete(f"/api/admin/site/{site_id}", headers=admin_auth_headers)
    
    assert response.status_code in [500, 400]
    data = response.json()
    assert "detail" in data

