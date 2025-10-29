from pydantic import BaseModel, HttpUrl, Field, field_validator
from typing import Optional, List, Dict, Any
from datetime import datetime

class SiteCreateRequest(BaseModel):
    """크롤링 사이트 생성 요청 스키마"""
    name: str = Field(..., min_length=1, max_length=255, description="사이트명")
    base_url: str = Field(..., description="사이트 URL")
    region_code: Optional[str] = Field(None, description="지역 코드")
    is_active: Optional[bool] = Field(True, description="수집 활성 여부")
    crawl_rule_json: Optional[Dict[str, Any]] = Field(default=None, description="크롤링 규칙 JSON")
    
    @field_validator('base_url')
    @classmethod
    def validate_url(cls, v):
        """URL 형식 검증"""
        if not v or not v.strip():
            raise ValueError('URL은 비어있을 수 없습니다')
        
        # 기본적인 URL 형식 검증
        if not (v.startswith('http://') or v.startswith('https://')):
            # http:// 또는 https://가 없으면 자동으로 추가
            v = 'https://' + v
        
        # 간단한 URL 형식 검증
        if '.' not in v.replace('://', ''):
            raise ValueError('올바른 URL 형식이 아닙니다')
        
        return v
    
    @field_validator('name')
    @classmethod
    def validate_site_name(cls, v):
        """사이트명 검증"""
        if not v or not v.strip():
            raise ValueError('사이트명은 비어있을 수 없습니다')
        return v.strip()
    
    @field_validator('crawl_rule_json')
    @classmethod
    def validate_crawl_rule_json(cls, v):
        """크롤링 규칙 JSON 검증"""
        if v is None:
            return None
        
        # JSON 객체 검증
        if isinstance(v, dict):
            return v
        
        return None

class SiteResponse(BaseModel):
    """크롤링 사이트 응답 스키마"""
    id: int = Field(..., description="크롤링 사이트 ID")
    name: str = Field(..., description="사이트 표시명")
    base_url: str = Field(..., description="목록 기준 URL")
    region_code: Optional[str] = Field(None, description="지자체/동/면/읍 코드")
    is_active: bool = Field(..., description="수집 활성 여부")
    crawl_rule_json: Optional[Dict[str, Any]] = Field(None, description="크롤링 규칙 JSON")
    created_at: datetime = Field(..., description="생성 시각")
    updated_at: datetime = Field(..., description="수정 시각")
    
    model_config = {"from_attributes": True}

class SiteUpdateRequest(BaseModel):
    """크롤링 사이트 수정 요청 스키마"""
    name: Optional[str] = Field(None, min_length=1, max_length=255, description="사이트명")
    base_url: Optional[str] = Field(None, description="사이트 URL")
    region_code: Optional[str] = Field(None, description="지역 코드")
    is_active: Optional[bool] = Field(None, description="수집 활성 여부")
    crawl_rule_json: Optional[Dict[str, Any]] = Field(None, description="크롤링 규칙 JSON")
    
    @field_validator('base_url')
    @classmethod
    def validate_url(cls, v):
        """URL 형식 검증"""
        if v is None:
            return v
        
        if not v or not v.strip():
            raise ValueError('URL은 비어있을 수 없습니다')
        
        # 기본적인 URL 형식 검증
        if not (v.startswith('http://') or v.startswith('https://')):
            # http:// 또는 https://가 없으면 자동으로 추가
            v = 'https://' + v
        
        # 간단한 URL 형식 검증
        if '.' not in v.replace('://', ''):
            raise ValueError('올바른 URL 형식이 아닙니다')
        
        return v
    
    @field_validator('name')
    @classmethod
    def validate_site_name(cls, v):
        """사이트명 검증"""
        if v is None:
            return v
        
        if not v or not v.strip():
            raise ValueError('사이트명은 비어있을 수 없습니다')
        return v.strip()
    
    @field_validator('crawl_rule_json')
    @classmethod
    def validate_crawl_rule_json(cls, v):
        """크롤링 규칙 JSON 검증"""
        if v is None:
            return v
        
        # JSON 객체 검증
        if isinstance(v, dict):
            return v
        
        return None

class SiteListResponse(BaseModel):
    """크롤링 사이트 목록 응답 스키마"""
    sites: List[SiteResponse] = Field(..., description="크롤링 사이트 목록")
    total: int = Field(..., description="전체 사이트 수")
    page: int = Field(..., description="현재 페이지")
    size: int = Field(..., description="페이지 크기")
    
    model_config = {"from_attributes": True}
