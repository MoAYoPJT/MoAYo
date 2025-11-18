from typing import Optional, List, Dict, Any
from datetime import datetime

from pydantic import BaseModel, Field, field_validator

from . import utils

class CrawlingSiteResponse(BaseModel):
    id: int = Field(..., description="크롤링 대상 ID")
    crawlsite_name: str = Field(..., description="크롤링 대상 이름")
    crawlsite_url: str = Field(..., description="크롤링 대상 URL")
    category: Optional[str] = Field(None, description="카테고리")
    crawl_rule_json: Optional[Dict[str, Any]] = Field(None, description="크롤링 규칙 JSON")
    is_active: bool = Field(..., description="수집 활성 여부")
    created_at: datetime = Field(..., description="생성 시각")
    updated_at: datetime = Field(..., description="수정 시각")

    model_config = {"from_attributes": True}

class CrawlingSiteBase(BaseModel):
    """크롤링 대상 공통 스키마"""
    crawlsite_name: str = Field(..., min_length=1, max_length=255, description="크롤링 대상 이름")
    crawlsite_url: str = Field(..., description="크롤링 대상 URL")
    category: Optional[str] = Field(None, description="카테고리")
    crawl_rule_json: Optional[Dict[str, Any]] = Field(None, description="크롤링 규칙 JSON (JSON 타입)", json_schema_extra={"type": "object"})
    is_active: Optional[bool] = Field(True, description="수집 활성 여부")

    @field_validator('crawlsite_url')
    @classmethod
    def validate_crawlsite_url(cls, v):
        if not v or not v.strip():
            raise ValueError('크롤링 대상 URL은 비어있을 수 없습니다')
        if not (v.startswith('http://') or v.startswith('https://')):
            v = 'https://' + v
        if '.' not in v.replace('://', ''):
            raise ValueError('올바른 URL 형식이 아닙니다')
        return v

    @field_validator('crawl_rule_json')
    @classmethod
    def validate_crawl_rule_json(cls, v):
        """크롤링 규칙 JSON 검증"""
        return utils.validate_crawl_rule_json_for_schema(v)

class CrawlingSiteCreateItem(CrawlingSiteBase):
    """크롤링 대상 생성용 스키마"""
    pass

class CrawlingSiteUpsertItem(CrawlingSiteBase):
    """크롤링 대상 수정/생성용 스키마"""
    id: Optional[int] = Field(None, description="기존 크롤링 대상 ID(없으면 생성)")

class SiteCreateRequest(BaseModel):
    """크롤링 사이트 생성 요청 스키마"""
    name: str = Field(..., min_length=1, max_length=255, description="사이트명")
    base_url: str = Field(..., description="사이트 URL")
    region_name: Optional[str] = Field(None, description="지역명")
    crawl_rule_json: Optional[Dict[str, Any]] = Field(None, description="크롤링 규칙 JSON (JSON 타입)", json_schema_extra={"type": "object"})
    # 중첩 생성용: 하위 크롤링 대상 게시판들
    crawling_sites: Optional[List[CrawlingSiteCreateItem]] = Field(default=None, description="생성 시 함께 추가할 크롤링 대상들")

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
        return utils.validate_crawl_rule_json_for_schema(v)



class SiteResponse(BaseModel):
    """크롤링 사이트 응답 스키마"""
    id: int = Field(..., description="크롤링 사이트 ID")
    name: str = Field(..., description="사이트 표시명")
    base_url: str = Field(..., description="목록 기준 URL")
    region_name: Optional[str] = Field(None, description="지역명")
    created_at: datetime = Field(..., description="생성 시각")
    updated_at: datetime = Field(..., description="수정 시각")
    # 하위 크롤링 대상 목록 포함
    crawling_sites: Optional[List[CrawlingSiteResponse]] = Field(default=None, description="하위 크롤링 대상들")

    model_config = {"from_attributes": True}

class SiteUpdateRequest(BaseModel):
    """크롤링 사이트 수정 요청 스키마"""
    name: Optional[str] = Field(None, min_length=1, max_length=255, description="사이트명")
    base_url: Optional[str] = Field(None, description="사이트 URL")
    region_name: Optional[str] = Field(None, description="지역 코드")
    crawl_rule_json: Optional[Dict[str, Any]] = Field(None, description="크롤링 규칙 JSON (JSON 타입)", json_schema_extra={"type": "object"})
    # 중첩 수정용: 하위 크롤링 대상 게시판들(없으면 변경하지 않음)
    crawling_sites: Optional[List[CrawlingSiteUpsertItem]] = Field(default=None, description="하위 크롤링 대상 upsert 및 삭제 반영 목록")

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
        return utils.validate_crawl_rule_json_for_schema(v)



class SiteListResponse(BaseModel):
    """크롤링 사이트 목록 응답 스키마"""
    sites: List[SiteResponse] = Field(..., description="크롤링 사이트 목록")
    total: int = Field(..., description="전체 사이트 수")
    page: int = Field(..., description="현재 페이지")
    size: int = Field(..., description="페이지 크기")

    model_config = {"from_attributes": True}


# 스케줄 관리
class CrawlingScheduleItem(BaseModel):
    """스케줄 항목"""
    region_pattern: str = Field(..., min_length=1, description="지역 패턴 (예: '서울')")
    hour: int = Field(..., ge=0, le=23, description="크롤링 실행 시각(시)")
    minute: int = Field(..., ge=0, le=59, description="크롤링 실행 시각(분)")
    enabled: bool = Field(True, description="스케줄 활성 여부")


class CrawlingScheduleListResponse(BaseModel):
    """스케줄 목록 응답"""
    schedules: List[CrawlingScheduleItem]


class CrawlingScheduleUpdateRequest(BaseModel):
    """스케줄 전체 덮어쓰기 요청"""
    schedules: List[CrawlingScheduleItem] = Field(..., description="전체 스케줄 목록")


class CrawlLogItem(BaseModel):
    """크롤링 로그 단일 항목"""
    id: int = Field(..., description="로그 ID")
    crawl_job_id: Optional[int] = Field(None, description="연결된 크롤링 작업 ID")
    level: Optional[str] = Field(None, description="로그 레벨 (INFO/WARNING/ERROR 등)")
    message: str = Field(..., description="로그 메시지")
    created_at: datetime = Field(..., description="로그 생성 시각")
    crawl_job_status: Optional[str] = Field(None, description="크롤링 작업 상태")
    crawling_site_id: Optional[int] = Field(None, description="크롤링 대상 사이트 ID")
    crawling_site_name: Optional[str] = Field(None, description="크롤링 대상 사이트 이름")


class CrawlLogListResponse(BaseModel):
    """크롤링 로그 목록 응답"""
    items: List[CrawlLogItem] = Field(..., description="크롤링 로그 목록")
    total: int = Field(..., description="전체 로그 수")
    page: int = Field(..., description="현재 페이지")
    size: int = Field(..., description="페이지 크기")


# 크롤링 룰 자동 생성
class GenerateCrawlRuleRequest(BaseModel):
    """크롤링 룰 자동 생성 요청 스키마"""
    crawling_site_id: int = Field(..., description="크롤링 대상 사이트 ID")
    list_url: str = Field(..., description="목록 페이지 URL")
    max_items: Optional[int] = Field(5, ge=1, le=20, description="크롤링할 최대 항목 수 (기본값: 5)")


class GenerateCrawlRuleResponse(BaseModel):
    """크롤링 룰 자동 생성 응답 스키마"""
    success: bool = Field(..., description="성공 여부")
    message: str = Field(..., description="응답 메시지")
    workflow_id: Optional[str] = Field(None, description="n8n 워크플로우 실행 ID")
    crawl_rule_json: Optional[Dict[str, Any]] = Field(None, description="생성된 크롤링 룰 JSON (완료 시)")


class UpdateCrawlRuleRequest(BaseModel):
    """크롤링 룰 업데이트 요청 스키마 (n8n에서 콜백용)"""
    crawling_site_id: int = Field(..., description="크롤링 대상 사이트 ID")
    crawl_rule_json: Dict[str, Any] = Field(..., description="생성된 크롤링 룰 JSON")
    status: str = Field(..., description="상태 (success/failed)")
    error_message: Optional[str] = Field(None, description="에러 메시지 (실패 시)")