import re
from typing import List, Dict, Any, Optional
from urllib.parse import urlparse
from .constants import MAX_SITE_NAME_LENGTH, MAX_SITE_DESCRIPTION_LENGTH, MAX_URL_TAG_LENGTH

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

def validate_url_tags(url_tags: List[Dict[str, str]]) -> List[Dict[str, str]]:
    """
    URL 태그 리스트 검증 및 정리
    
    Args:
        url_tags: 검증할 URL 태그 리스트
        
    Returns:
        List[Dict[str, str]]: 정리된 URL 태그 리스트
    """
    if not url_tags:
        return []
    
    validated_tags = []
    seen_names = set()
    
    for tag in url_tags:
        if not isinstance(tag, dict):
            continue
            
        name = tag.get('name', '').strip()
        url = tag.get('url', '').strip()
        
        # 필수 필드 검증
        if not name or not url:
            continue
            
        # 중복 이름 제거
        if name in seen_names:
            continue
            
        # 길이 제한
        if len(name) > MAX_URL_TAG_LENGTH:
            name = name[:MAX_URL_TAG_LENGTH]
            
        # URL 형식 검증
        if not validate_url_format(url):
            continue
            
        validated_tags.append({
            'name': name,
            'url': normalize_url(url)
        })
        seen_names.add(name)
    
    return validated_tags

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
    
    # URL 태그 정리
    if 'url_tags' in site_data:
        site_data['url_tags'] = validate_url_tags(site_data['url_tags'])
    
    return site_data
