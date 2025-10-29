"""
크롤링 사이트 수정(UPDATE) 테스트
"""
import pytest
from .conftest import TEST_SITE_DB


# --- 수정(PUT) 테스트 ---

@pytest.mark.parametrize("override_db_dependency_for_site", 
                        [{"site": TEST_SITE_DB, "exception": False}], indirect=True)
def test_update_site_success(client, override_db_dependency_for_site, override_auth_dependency, admin_auth_headers):
    """
    사이트 정보 수정 성공 테스트
    존재하는 사이트의 정보를 수정할 때 정상적으로 업데이트되는지 확인
    """
    site_id = 1
    update_data = {
        "name": "수정된 사이트명",
        "is_active": False,
        "crawl_rule_json": {
            "selectors": {
                "title": ".new-title",
                "content": ".new-content"
            }
        }
    }
    
    response = client.put(f"/api/admin/site/{site_id}", json=update_data, headers=admin_auth_headers)
    
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == site_id
    assert data["name"] == update_data["name"]
    assert data["is_active"] == update_data["is_active"]


@pytest.mark.parametrize("override_db_dependency_for_site", 
                        [{"site": None, "exception": False}], indirect=True)
def test_update_site_not_found(client, override_db_dependency_for_site, override_auth_dependency, admin_auth_headers):
    """
    존재하지 않는 사이트 수정 테스트
    없는 사이트 ID로 수정 시 404 에러를 반환하는지 확인
    """
    site_id = 999
    update_data = {
        "name": "수정된 사이트명"
    }
    
    response = client.put(f"/api/admin/site/{site_id}", json=update_data, headers=admin_auth_headers)
    
    assert response.status_code == 404
    data = response.json()
    assert "detail" in data


@pytest.mark.parametrize("override_db_dependency_for_site", 
                        [{"site": TEST_SITE_DB, "exception": False}], indirect=True)
def test_update_site_partial(client, override_db_dependency_for_site, override_auth_dependency, admin_auth_headers):
    """
    사이트 부분 수정 테스트
    일부 필드만 수정해도 정상적으로 업데이트되는지 확인
    """
    site_id = 1
    update_data = {
        "is_active": False
    }
    
    response = client.put(f"/api/admin/site/{site_id}", json=update_data, headers=admin_auth_headers)
    
    assert response.status_code == 200
    data = response.json()
    assert data["is_active"] == False
    # 다른 필드는 그대로 유지
    assert data["name"] == TEST_SITE_DB.name


@pytest.mark.parametrize("override_db_dependency_for_site", 
                        [{"site": TEST_SITE_DB, "exception": False}], indirect=True)
def test_update_site_url_change(client, override_db_dependency_for_site, override_auth_dependency, admin_auth_headers):
    """
    사이트 URL 변경 테스트
    사이트의 URL을 변경할 수 있는지 확인
    """
    site_id = 1
    update_data = {
        "base_url": "https://new-site.example.com"
    }
    
    response = client.put(f"/api/admin/site/{site_id}", json=update_data, headers=admin_auth_headers)
    
    assert response.status_code == 200
    data = response.json()
    assert data["base_url"] == update_data["base_url"]


@pytest.mark.parametrize("override_db_dependency_for_site", 
                        [{"site": TEST_SITE_DB, "exception": False}], indirect=True)
def test_update_site_same_url(client, override_db_dependency_for_site, override_auth_dependency, admin_auth_headers):
    """
    사이트 URL을 같은 값으로 수정 테스트
    자기 자신의 URL로 변경 시도 시 정상적으로 수정되는지 확인
    (중복 검사에서 자기 자신은 제외되어야 함)
    """
    site_id = 1
    update_data = {
        "base_url": "https://www.testsite.com"  # TEST_SITE_DB와 같은 URL
    }
    
    response = client.put(f"/api/admin/site/{site_id}", json=update_data, headers=admin_auth_headers)
    
    # 자기 자신의 URL이므로 정상 처리되어야 함
    assert response.status_code == 200
    data = response.json()
    assert data["base_url"] == update_data["base_url"]


@pytest.mark.parametrize("override_db_dependency_for_site", 
                        [{"site": TEST_SITE_DB, "exception": False}], indirect=True)
def test_update_site_invalid_url(client, override_db_dependency_for_site, override_auth_dependency, admin_auth_headers):
    """
    잘못된 URL로 수정 시도 테스트
    유효하지 않은 URL 형식으로 수정 시 422 에러를 반환하는지 확인
    """
    site_id = 1
    update_data = {
        "base_url": "invalid-url"
    }
    
    response = client.put(f"/api/admin/site/{site_id}", json=update_data, headers=admin_auth_headers)
    
    assert response.status_code == 422


@pytest.mark.parametrize("override_db_dependency_for_site", 
                        [{"site": TEST_SITE_DB, "exception": False}], indirect=True)
def test_update_site_crawl_rules(client, override_db_dependency_for_site, override_auth_dependency, admin_auth_headers):
    """
    사이트 크롤링 규칙 수정 테스트
    crawl_rule_json을 업데이트할 수 있는지 확인
    """
    site_id = 1
    update_data = {
        "crawl_rule_json": {
            "selectors": {
                "title": ".new-title",
                "content": ".new-content"
            },
            "pagination": {
                "next_page": ".next-page"
            }
        }
    }
    
    response = client.put(f"/api/admin/site/{site_id}", json=update_data, headers=admin_auth_headers)
    
    assert response.status_code == 200
    data = response.json()
    assert data["crawl_rule_json"]["selectors"]["title"] == ".new-title"

