"""
크롤링 사이트 조회(READ) 테스트
"""
import pytest
from .conftest import TEST_SITE_DB


# --- 조회(GET) 테스트 ---

@pytest.mark.parametrize("override_db_dependency_for_site", 
                        [{"site": TEST_SITE_DB, "exception": False}], indirect=True)
def test_get_site_success(client, override_db_dependency_for_site, override_auth_dependency, admin_auth_headers):
    """
    특정 사이트 조회 성공 테스트
    존재하는 사이트 ID로 조회 시 정상적으로 데이터를 반환하는지 확인
    """
    site_id = 1
    response = client.get(f"/api/admin/site/{site_id}", headers=admin_auth_headers)
    
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == site_id
    assert data["name"] == TEST_SITE_DB.name
    assert data["base_url"] == TEST_SITE_DB.base_url
    assert "created_at" in data
    assert "updated_at" in data


@pytest.mark.parametrize("override_db_dependency_for_site", 
                        [{"site": None, "exception": False}], indirect=True)
def test_get_site_not_found(client, override_db_dependency_for_site, override_auth_dependency, admin_auth_headers):
    """
    존재하지 않는 사이트 조회 테스트
    없는 사이트 ID로 조회 시 404 에러를 반환하는지 확인
    """
    site_id = 999
    response = client.get(f"/api/admin/site/{site_id}", headers=admin_auth_headers)
    
    assert response.status_code == 404
    data = response.json()
    assert "detail" in data


@pytest.mark.parametrize("override_db_dependency_for_site", 
                        [{"site": None, "exception": False}], indirect=True)
def test_get_sites_list_success(client, override_db_dependency_for_site, override_auth_dependency, admin_auth_headers):
    """
    사이트 목록 조회 성공 테스트
    사이트 목록을 페이지네이션과 함께 정상적으로 반환하는지 확인
    """
    response = client.get("/api/admin/site?skip=0&limit=10", headers=admin_auth_headers)
    
    assert response.status_code == 200
    data = response.json()
    assert "sites" in data
    assert "total" in data
    assert "page" in data
    assert "size" in data
    assert isinstance(data["sites"], list)


@pytest.mark.parametrize("override_db_dependency_for_site", 
                        [{"site": None, "exception": False}], indirect=True)
def test_get_sites_with_filter(client, override_db_dependency_for_site, override_auth_dependency, admin_auth_headers):
    """
    사이트 목록 필터링 조회 테스트
    is_active 필터를 적용하여 활성 사이트만 조회하는지 확인
    """
    response = client.get("/api/admin/site?is_active=true&skip=0&limit=10", headers=admin_auth_headers)
    
    assert response.status_code == 200
    data = response.json()
    assert "sites" in data


@pytest.mark.parametrize("override_db_dependency_for_site", 
                        [{"site": None, "exception": False}], indirect=True)
def test_get_sites_pagination(client, override_db_dependency_for_site, override_auth_dependency, admin_auth_headers):
    """
    페이지네이션 테스트
    skip과 limit 파라미터가 정상적으로 작동하는지 확인
    """
    response = client.get("/api/admin/site?skip=5&limit=5", headers=admin_auth_headers)
    
    assert response.status_code == 200
    data = response.json()
    assert data["page"] == 2  # skip=5, limit=5 → page 2
    assert data["size"] == 5

