import re
from typing import List, Dict, Any, Optional
from urllib.parse import urlparse

from .constants import MAX_SITE_NAME_LENGTH, MAX_SITE_DESCRIPTION_LENGTH, MAX_CRAWL_RULE_JSON_SIZE

def validate_url_format(url: str) -> bool:
    """
    URL 형식 검증

    Args:
        url: 검증할 URL

    Returns:
        bool: 유효한 URL인지 여부
    """
    try:
        result = urlparse(url)
        return all([result.scheme, result.netloc])
    except Exception:
        return False

def normalize_url(url: str) -> str:
    """
    URL 정규화 (프로토콜 자동 추가)

    Args:
        url: 정규화할 URL

    Returns:
        str: 정규화된 URL
    """
    if not url:
        return url

    # 이미 프로토콜이 있으면 그대로 반환
    if url.startswith(('http://', 'https://')):
        return url

    # 프로토콜이 없으면 https:// 추가
    return f"https://{url}"

def sanitize_site_name(name: str) -> str:
    """
    사이트명 정리 (앞뒤 공백 제거, 길이 제한)

    Args:
        name: 정리할 사이트명

    Returns:
        str: 정리된 사이트명
    """
    if not name:
        return name

    # 앞뒤 공백 제거
    cleaned_name = name.strip()

    # 길이 제한
    if len(cleaned_name) > MAX_SITE_NAME_LENGTH:
        cleaned_name = cleaned_name[:MAX_SITE_NAME_LENGTH]

    return cleaned_name

def sanitize_site_description(description: str) -> str:
    """
    사이트 설명 정리 (길이 제한)

    Args:
        description: 정리할 사이트 설명

    Returns:
        str: 정리된 사이트 설명
    """
    if not description:
        return description

    # 길이 제한
    if len(description) > MAX_SITE_DESCRIPTION_LENGTH:
        description = description[:MAX_SITE_DESCRIPTION_LENGTH]

    return description

def validate_crawl_rule_json_for_schema(v: Any) -> Optional[Dict[str, Any]]:
    """
    크롤링 규칙 JSON 검증 (Pydantic field_validator용)
    
    Args:
        v: 검증할 값 (dict, str, None 등)
    
    Returns:
        Optional[Dict[str, Any]]: 검증된 JSON 객체 또는 None
    
    Raises:
        ValueError: 유효하지 않은 JSON 형식인 경우
    """
    import json
    
    if v is None:
        return None

    # JSON 객체 검증
    if isinstance(v, dict):
        return v

    # 문자열인 경우 JSON 파싱 시도
    if isinstance(v, str):
        try:
            return json.loads(v)
        except json.JSONDecodeError:
            raise ValueError('crawl_rule_json은 유효한 JSON 형식이어야 합니다')

    raise ValueError('crawl_rule_json은 dict 또는 JSON 문자열이어야 합니다')

def validate_crawl_rule_json(crawl_rule_json: Dict[str, Any]) -> Dict[str, Any]:
    """
    크롤링 규칙 JSON 검증 및 정리 (서비스 로직용)

    Args:
        crawl_rule_json: 검증할 크롤링 규칙 JSON

    Returns:
        Dict[str, Any]: 정리된 크롤링 규칙 JSON
    """
    if not crawl_rule_json:
        return None

    if not isinstance(crawl_rule_json, dict):
        return None

    # JSON 크기 검증
    import json
    json_str = json.dumps(crawl_rule_json, ensure_ascii=False)
    if len(json_str.encode('utf-8')) > MAX_CRAWL_RULE_JSON_SIZE:
        return None

    # 기본적인 JSON 구조 검증
    validated_rules = {}

    # 필요한 필드들 검증 (예시)
    if 'selectors' in crawl_rule_json:
        validated_rules['selectors'] = crawl_rule_json['selectors']

    if 'pagination' in crawl_rule_json:
        validated_rules['pagination'] = crawl_rule_json['pagination']

    if 'filters' in crawl_rule_json:
        validated_rules['filters'] = crawl_rule_json['filters']

    return validated_rules if validated_rules else None

def format_site_response_data(site_data: Dict[str, Any]) -> Dict[str, Any]:
    """
    사이트 응답 데이터 포맷팅

    Args:
        site_data: 포맷팅할 사이트 데이터

    Returns:
        Dict[str, Any]: 포맷팅된 사이트 데이터
    """
    if not site_data:
        return site_data

    # 사이트명 정리
    if 'name' in site_data:
        site_data['name'] = sanitize_site_name(site_data['name'])

    # 설명 정리
    if 'description' in site_data:
        site_data['description'] = sanitize_site_description(site_data['description'])

    # URL 정규화
    if 'base_url' in site_data:
        site_data['base_url'] = normalize_url(site_data['base_url'])



    return site_data
