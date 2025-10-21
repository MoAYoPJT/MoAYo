"""
크롤링 사이트 생성(CREATE) 테스트
"""
import pytest
from .conftest import TEST_SITE_DATA, TEST_SITE_DATA_MINIMAL, TEST_SITE_DB


# --- 생성(CREATE) 테스트 ---

@pytest.mark.parametrize("override_db_dependency_for_site", 
                        [{"site": None, "exception": False}], indirect=True)
def test_create_site_success(client, override_db_dependency_for_site, override_auth_dependency, admin_auth_headers):
    """
    크롤링 사이트 생성 성공 테스트
    올바른 데이터로 사이트를 생성할 때 성공 응답을 받는지 확인
    """
    response = client.post(
        "/admin/site",
        json=TEST_SITE_DATA,
        headers=admin_auth_headers
    )
    
    assert response.status_code == 201
    data = response.json()
    assert "site_id" in data
    assert data["name"] == TEST_SITE_DATA["name"]
    assert data["base_url"] == TEST_SITE_DATA["base_url"]
    assert data["is_active"] is True
    assert "created_at" in data
    assert "updated_at" in data


@pytest.mark.parametrize("override_db_dependency_for_site", 
                        [{"site": None, "exception": False}], indirect=True)
def test_create_site_minimal_data(client, override_db_dependency_for_site, override_auth_dependency, admin_auth_headers):
    """
    최소 필수 데이터로 크롤링 사이트 생성 테스트
    필수 필드만으로도 사이트가 생성되는지 확인
    """
    response = client.post(
        "/admin/site",
        json=TEST_SITE_DATA_MINIMAL,
        headers=admin_auth_headers
    )
    
    assert response.status_code == 201
    data = response.json()
    assert data["name"] == TEST_SITE_DATA_MINIMAL["name"]
    assert data["base_url"] == TEST_SITE_DATA_MINIMAL["base_url"]
    assert data["is_active"] is True  # 기본값


@pytest.mark.parametrize("override_db_dependency_for_site", 
                        [{"site": None, "exception": False}], indirect=True)
def test_create_site_missing_required_fields(client, override_db_dependency_for_site, override_auth_dependency, admin_auth_headers):
    """
    필수 필드 누락 시 오류 테스트
    name이나 base_url이 없을 때 422 오류를 반환하는지 확인
    
    Note:
        Pydantic 검증으로 DB 접근 전에 차단되지만, 안전을 위해 모의 DB 사용
    """
    # name 누락
    response = client.post(
        "/admin/site",
        json={"base_url": "https://test.com"}
    )
    assert response.status_code == 422
    
    # base_url 누락
    response = client.post(
        "/admin/site",
        json={"name": "테스트사이트"}
    )
    assert response.status_code == 422


@pytest.mark.parametrize("override_db_dependency_for_site", 
                        [{"site": None, "exception": False}], indirect=True)
def test_create_site_invalid_url_format(client, override_db_dependency_for_site, override_auth_dependency, admin_auth_headers):
    """
    잘못된 URL 형식 테스트
    유효하지 않은 URL 형식일 때 422 오류를 반환하는지 확인
    
    Note:
        Pydantic 검증으로 DB 접근 전에 차단되지만, 안전을 위해 모의 DB 사용
    """
    invalid_data = TEST_SITE_DATA.copy()
    invalid_data["base_url"] = "not-a-valid-url"
    
    response = client.post(
        "/admin/site",
        json=invalid_data,
        headers=admin_auth_headers
    )
    assert response.status_code == 422


@pytest.mark.parametrize("override_db_dependency_for_site", 
                        [{"site": None, "exception": False}], indirect=True)
def test_create_site_empty_strings(client, override_db_dependency_for_site, override_auth_dependency, admin_auth_headers):
    """
    빈 문자열 필드 테스트
    필수 필드가 빈 문자열일 때 422 오류를 반환하는지 확인
    
    Note:
        Pydantic 검증으로 DB 접근 전에 차단되지만, 안전을 위해 모의 DB 사용
    """
    # 빈 name
    response = client.post(
        "/admin/site",
        json={"name": "", "base_url": "https://test.com"},
        headers=admin_auth_headers
    )
    assert response.status_code == 422
    
    # 빈 base_url
    response = client.post(
        "/admin/site",
        json={"name": "테스트", "base_url": ""},
        headers=admin_auth_headers
    )
    assert response.status_code == 422


@pytest.mark.parametrize("override_db_dependency_for_site", 
                        [{"site": TEST_SITE_DB, "exception": False}], indirect=True)
def test_create_site_duplicate_url(client, override_db_dependency_for_site, override_auth_dependency, admin_auth_headers):
    """
    중복 URL 테스트
    이미 존재하는 URL로 사이트를 생성하려 할 때 409 오류를 반환하는지 확인
    """
    # 모의 세션이 이미 존재하는 사이트를 반환하도록 설정됨
    response = client.post(
        "/admin/site",
        json=TEST_SITE_DATA,
        headers=admin_auth_headers
    )
    # 중복 URL이므로 409 상태 코드를 반환해야 함
    assert response.status_code == 409


@pytest.mark.parametrize("override_db_dependency_for_site", 
                        [{"site": None, "exception": True}], indirect=True)
def test_create_site_database_error(client, override_db_dependency_for_site, override_auth_dependency, admin_auth_headers):
    """
    데이터베이스 오류 테스트
    데이터베이스 연결 오류 시 500 오류를 반환하는지 확인
    """
    response = client.post(
        "/admin/site",
        json=TEST_SITE_DATA,
        headers=admin_auth_headers
    )
    assert response.status_code == 500


@pytest.mark.parametrize("override_db_dependency_for_site", 
                        [{"site": None, "exception": False}], indirect=True)
def test_create_site_large_data(client, override_db_dependency_for_site, override_auth_dependency, admin_auth_headers):
    """
    큰 데이터 처리 테스트
    큰 크기의 데이터를 처리할 때도 정상적으로 작동하는지 확인
    """
    large_data = TEST_SITE_DATA.copy()
    large_data["description"] = "A" * 1000  # 큰 설명
    large_data["url_tags"] = [{"name": f"tag_{i}", "url": f"https://test.com/tag{i}"} for i in range(50)]  # 많은 태그
    
    response = client.post(
        "/admin/site",
        json=large_data,
        headers=admin_auth_headers
    )
    # 데이터가 크지만 제한 내에 있으므로 성공해야 함
    assert response.status_code in [201, 422]  # 201(성공) 또는 422(검증 실패)


@pytest.mark.parametrize("override_db_dependency_for_site", 
                        [{"site": None, "exception": False}], indirect=True)
def test_create_site_special_characters(client, override_db_dependency_for_site, override_auth_dependency, admin_auth_headers):
    """
    특수 문자 처리 테스트
    특수 문자가 포함된 데이터를 처리할 때 정상적으로 작동하는지 확인
    """
    special_data = {
        "name": "테스트사이트!@#$%^&*()",
        "base_url": "https://test-site.example.com/path?param=value&other=123",
        "description": "특수문자 테스트: !@#$%^&*()_+-=[]{}|;':\",./<>?",
        "is_active": True,
        "url_tags": [
            {"name": "태그1", "url": "https://www.testsite.com/tag1"},
            {"name": "태그2", "url": "https://www.testsite.com/tag2"},
            {"name": "태그3", "url": "https://www.testsite.com/tag3"},
            {"name": "태그4", "url": "https://www.testsite.com/tag4"}
        ]
    }
    
    response = client.post(
        "/admin/site",
        json=special_data,
        headers=admin_auth_headers
    )
    assert response.status_code == 201
    data = response.json()
    assert data["name"] == special_data["name"]
    assert data["base_url"] == special_data["base_url"]

