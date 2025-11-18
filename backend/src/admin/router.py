from typing import List, Optional
import logging

from fastapi import APIRouter, Depends, Query, status, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession


from . import service, schemas, exceptions
from .dependencies import (
    get_db,
    get_site_by_id_dependency,
    get_pagination_params,
    get_site_filter_params,
    get_crawl_log_filter_params,
    get_admin_user
)
from ..auth.models import User

# 로거 설정
logger = logging.getLogger(__name__)

router = APIRouter()


# 사이트 생성
@router.post("/site", response_model=schemas.SiteResponse, status_code=status.HTTP_201_CREATED)
async def create_site(
    site_data: schemas.SiteCreateRequest,
    db: AsyncSession = Depends(get_db),
    admin_user: User = Depends(get_admin_user)
):
    """
    **역할**: 새로운 크롤링 사이트를 생성합니다.\n
    **사용처**: 관리자가 새로운 정보 소스를 시스템에 추가할 때 사용됩니다.\n
    **권한**: 관리자 전용\n

    **Args**:
    - `site_data` (schemas.SiteCreateRequest): 생성할 사이트의 데이터.
      - `name` (str): 사이트의 표시 이름.
      - `base_url` (str): 사이트의 기본 URL.
      - `region_name` (Optional[str]): 사이트와 연관된 지역명.
      - `crawl_rule_json` (Optional[Dict]): 크롤링 규칙을 정의하는 JSON 객체.
      - `crawling_sites` (Optional[List[CrawlingSiteCreateItem]]): 하위 크롤링 대상 목록.

    **Returns**:
    - `schemas.SiteResponse`: 성공적으로 생성된 사이트의 상세 정보.

    **Raises**:
    - `DuplicateSiteUrlException`: 제공된 `base_url`이 이미 존재하는 경우 (HTTP 409 Conflict).
    - `SiteValidationException`: `site_data`의 유효성 검사에 실패한 경우 (HTTP 422 Unprocessable Entity).
    - `HTTPException` (500): 데이터베이스 오류 등 예상치 못한 서버 오류 발생 시.
    """
    logger.info(f"사이트 생성 API 호출: admin_user={admin_user.username}, site_name={site_data.name}")
    new_site = await service.create_site(db, site_data)
    logger.info(f"사이트 생성 API 완료: site_id={new_site.id}")
    return schemas.SiteResponse.model_validate(new_site)

# 사이트 목록
@router.get("/site", response_model=schemas.SiteListResponse, status_code=status.HTTP_200_OK)
async def get_sites(
    pagination: dict = Depends(get_pagination_params),
    filters: dict = Depends(get_site_filter_params),
    db: AsyncSession = Depends(get_db),
    admin_user: User = Depends(get_admin_user)
):
    """
    **역할**: 등록된 크롤링 사이트 목록을 조회합니다.\n
    **사용처**: 관리자 페이지에서 전체 또는 필터링된 사이트 목록을 확인할 때 사용됩니다.\n
    **권한**: 관리자 전용\n

    **Args**:
    - `pagination` (dict): 페이지네이션 관련 파라미터.
      - `page` (int): 건너뛸 항목의 수 (기본값: 0).
      - `page_size` (int): 한 페이지에 반환할 항목의 최대 수 (기본값: 10, 최대: 100).
    - `filters` (dict): 사이트 목록 필터링 관련 파라미터.
      - `is_active` (Optional[bool]): 사이트의 활성 상태로 필터링 (True: 활성, False: 비활성, None: 전체).
      - `find` (Optional[str]): 검색어 (사이트명, URL에서 검색).

    **Returns**:
    - `schemas.SiteListResponse`: 조회된 사이트 목록과 페이지네이션 메타데이터.
      - `sites` (List[schemas.SiteResponse]): 사이트 정보 리스트.
      - `total` (int): 전체 사이트 수.
      - `page` (int): 현재 페이지 번호.
      - `size` (int): 페이지당 항목 수.

    **Raises**:
    - `HTTPException` (403): 관리자 권한이 없는 경우.
    - `HTTPException` (500): 데이터베이스 오류 등 예상치 못한 서버 오류 발생 시.
    """
    page = pagination["page"]
    page_size = pagination["page_size"]
    logger.info(
        "사이트 목록 조회 API 호출: admin_user=%s, page=%d, page_size=%d, is_active=%s, find=%s",
        admin_user.username,
        page,
        page_size,
        filters["is_active"],
        filters["find"],
    )

    is_active = filters["is_active"]
    find = filters["find"]

    # 사이트 목록 조회
    sites = await service.get_sites(
        db,
        page=page,
        page_size=page_size,
        is_active=is_active,
        find=find,
    )

    # 전체 개수 조회
    total = await service.get_sites_count(db, is_active=is_active, find=find)

    logger.info(f"사이트 목록 조회 API 완료: total={total}, returned={len(sites)}")

    return schemas.SiteListResponse(
        sites=[schemas.SiteResponse.model_validate(site) for site in sites],
        total=total,
        page=page,
        size=page_size
    )

# 사이트 단건
@router.get("/site/{site_id}", response_model=schemas.SiteResponse, status_code=status.HTTP_200_OK)
async def get_site(
    site: schemas.SiteResponse = Depends(get_site_by_id_dependency),
    admin_user: User = Depends(get_admin_user)
):
    """
    **역할**: 특정 ID를 가진 크롤링 사이트의 상세 정보를 조회합니다.\n
    **사용처**: 관리자 페이지에서 특정 사이트의 상세 정보를 확인할 때 사용됩니다.\n
    **권한**: 관리자 전용\n

    **Args**:
    - `site_id` (int): 조회할 사이트의 고유 ID (경로 파라미터).

    **Returns**:
    - `SiteResponse`: 요청된 사이트의 상세 정보.

    **Raises**:
    - `SiteNotFoundException`: 지정된 `site_id`에 해당하는 사이트를 찾을 수 없는 경우 (HTTP 404 Not Found).
    - `HTTPException` (403): 관리자 권한이 없는 경우.
    - `HTTPException` (500): 데이터베이스 오류 등 예상치 못한 서버 오류 발생 시.
    """
    logger.info(f"사이트 단일 조회 API 호출: admin_user={admin_user.username}, site_id={site.id}")
    logger.info(f"사이트 단일 조회 API 완료: site_name={site.name}")
    return site

# 사이트 수정
@router.put("/site/{site_id}", response_model=schemas.SiteResponse, status_code=status.HTTP_200_OK)
async def update_site(
    site_id: int,
    site_data: schemas.SiteUpdateRequest,
    db: AsyncSession = Depends(get_db),
    admin_user: User = Depends(get_admin_user)
):
    """
    **역할**: 특정 ID를 가진 크롤링 사이트의 정보를 수정합니다.\n
    **사용처**: 관리자 페이지에서 기존 사이트의 정보를 업데이트할 때 사용됩니다.\n
    **권한**: 관리자 전용\n

    **Args**:
    - `site_id` (int): 수정할 사이트의 고유 ID (경로 파라미터).
    - `site_data` (schemas.SiteUpdateRequest): 업데이트할 사이트의 데이터. 부분 업데이트를 지원합니다.
      - `name` (Optional[str]): 사이트의 표시 이름.
      - `base_url` (Optional[str]): 사이트의 기본 URL.
      - `region_name` (Optional[str]): 사이트와 연관된 지역명.
      - `crawl_rule_json` (Optional[Dict]): 크롤링 규칙을 정의하는 JSON 객체.
      - `crawling_sites` (Optional[List[CrawlingSiteUpsertItem]]): 하위 크롤링 대상 목록 (upsert 및 삭제 반영).

    **Returns**:
    - `SiteResponse`: 성공적으로 수정된 사이트의 상세 정보.

    **Raises**:
    - `SiteNotFoundException`: 지정된 `site_id`에 해당하는 사이트를 찾을 수 없는 경우 (HTTP 404 Not Found).
    - `DuplicateSiteUrlException`: 제공된 `base_url`이 이미 다른 사이트에 의해 사용 중인 경우 (HTTP 409 Conflict).
    - `SiteValidationException`: `site_data`의 유효성 검사에 실패한 경우 (HTTP 422 Unprocessable Entity).
    - `HTTPException` (403): 관리자 권한이 없는 경우.
    - `HTTPException` (500): 데이터베이스 오류 등 예상치 못한 서버 오류 발생 시.
    """
    logger.info(f"사이트 수정 API 호출: admin_user={admin_user.username}, site_id={site_id}")
    updated_site = await service.update_site(db, site_id, site_data)
    logger.info(f"사이트 수정 API 완료: site_id={site_id}, name={updated_site.name}")
    return schemas.SiteResponse.model_validate(updated_site)

# 사이트 삭제
@router.delete("/site/{site_id}", status_code=status.HTTP_200_OK)
async def delete_site(
    site_id: int,
    db: AsyncSession = Depends(get_db),
    admin_user: User = Depends(get_admin_user)
):
    """
    **역할**: 특정 ID를 가진 크롤링 사이트를 삭제합니다.\n
    **사용처**: 관리자 페이지에서 더 이상 필요 없는 사이트 정보를 제거할 때 사용됩니다.\n
    **권한**: 관리자 전용\n

    **Args**:
    - `site_id` (int): 삭제할 사이트의 고유 ID (경로 파라미터).

    **Returns**:
    - `dict`: 삭제 성공 메시지와 삭제된 사이트의 ID를 포함하는 딕셔너리.
      - `message` (str): "사이트가 성공적으로 삭제되었습니다".
      - `id` (int): 삭제된 사이트의 ID.

    **Raises**:
    - `SiteNotFoundException`: 지정된 `site_id`에 해당하는 사이트를 찾을 수 없는 경우 (HTTP 404 Not Found).
    - `HTTPException` (403): 관리자 권한이 없는 경우.
    - `HTTPException` (500): 데이터베이스 오류 등 예상치 못한 서버 오류 발생 시.
    """
    logger.info(f"사이트 삭제 API 호출: admin_user={admin_user.username}, site_id={site_id}")
    await service.delete_site(db, site_id)
    logger.info(f"사이트 삭제 API 완료: site_id={site_id}")
    return {"message": "사이트가 성공적으로 삭제되었습니다", "id": site_id}


# 스케줄 조회
@router.get(
    "/crawling/schedules",
    response_model=schemas.CrawlingScheduleListResponse,
    status_code=status.HTTP_200_OK,
    summary="크롤링 스케줄 조회",
)
async def get_crawling_schedules(
    admin_user: User = Depends(get_admin_user),
):
    schedules = await service.get_crawling_schedules()
    return schemas.CrawlingScheduleListResponse(schedules=schedules)

# 스케줄 업데이트 (DB is_active + 파일 동기화)
@router.put(
    "/crawling/schedules",
    response_model=schemas.CrawlingScheduleListResponse,
    status_code=status.HTTP_200_OK,
    summary="크롤링 스케줄 업데이트",
)
async def update_crawling_schedules(
    payload: schemas.CrawlingScheduleUpdateRequest,
    admin_user: User = Depends(get_admin_user),
):
    updated = await service.update_crawling_schedules(payload)
    return schemas.CrawlingScheduleListResponse(schedules=updated)


@router.get(
    "/crawling/schedules",
    response_model=schemas.CrawlingScheduleListResponse,
    status_code=status.HTTP_200_OK,
    summary="크롤링 스케줄 조회",
)
async def get_crawling_schedules(
    admin_user: User = Depends(get_admin_user),
):
    """
    **역할**: 현재 설정된 크롤링 스케줄 목록을 반환합니다.\n
    **권한**: 관리자 전용
    """
    schedules = await service.get_crawling_schedules()
    return schemas.CrawlingScheduleListResponse(schedules=schedules)


@router.put(
    "/crawling/schedules",
    response_model=schemas.CrawlingScheduleListResponse,
    status_code=status.HTTP_200_OK,
    summary="크롤링 스케줄 업데이트",
)
async def update_crawling_schedules(
    payload: schemas.CrawlingScheduleUpdateRequest,
    admin_user: User = Depends(get_admin_user),
):
    """
    **역할**: 관리자 대시보드에서 편집한 크롤링 스케줄을 저장합니다.\n
    **주의**: 전체 스케줄 목록을 덮어쓰므로 저장 전 최신 상태를 확인해야 합니다.
    """
    updated = await service.update_crawling_schedules(payload)
    return schemas.CrawlingScheduleListResponse(schedules=updated)


@router.get(
    "/crawl-logs",
    response_model=schemas.CrawlLogListResponse,
    status_code=status.HTTP_200_OK,
    summary="크롤링 로그 조회",
)
async def get_crawl_logs(
    pagination: dict = Depends(get_pagination_params),
    filters: dict = Depends(get_crawl_log_filter_params),
    db: AsyncSession = Depends(get_db),
    admin_user: User = Depends(get_admin_user),
):
    """
    **역할**: 크롤링 작업 중 기록된 로그를 조회합니다.\n
    **사용처**: 관리자 대시보드에서 로그 모니터링 시 사용됩니다.\n
    **권한**: 관리자 전용\n

    **지원 파라미터**:
    - `page`, `page_size`: 페이지네이션
    - `level`: 로그 레벨 필터 (INFO/WARNING/ERROR 등)
    - `crawl_job_id`: 특정 크롤링 작업 ID로 필터링
    - `find`: 검색어 (메시지/사이트 이름)
    - `search_field`: 검색 대상 선택 (ALL, MESSAGE, SITE_NAME)
    - `start_at`, `end_at`: 생성 시각 범위 필터
    """
    page = pagination["page"]
    page_size = pagination["page_size"]

    logs, total, site_name_map = await service.get_crawl_logs(
        db,
        page=page,
        page_size=page_size,
        level=filters["level"],
        crawl_job_id=filters["crawl_job_id"],
        find=filters["find"],
        start_at=filters["start_at"],
        end_at=filters["end_at"],
        search_field=filters["search_field"],
    )

    items = [
        schemas.CrawlLogItem(
            id=log.id,
            crawl_job_id=log.crawl_job_id,
            level=log.level,
            message=log.message,
            created_at=log.created_at,
            crawl_job_status=log.crawl_job.status if log.crawl_job else None,
            crawling_site_id=log.crawl_job.crawling_site_id if log.crawl_job else None,
            crawling_site_name=site_name_map.get(log.crawl_job.crawling_site_id)
            if log.crawl_job
            else None,
        )
        for log in logs
    ]

    return schemas.CrawlLogListResponse(
        items=items,
        total=total,
        page=page,
        size=page_size,
    )


# 크롤링 룰 자동 생성
@router.post(
    "/crawl-rule/generate",
    response_model=schemas.GenerateCrawlRuleResponse,
    status_code=status.HTTP_200_OK,
    summary="크롤링 룰 자동 생성",
)
async def generate_crawl_rule(
    request: schemas.GenerateCrawlRuleRequest,
    db: AsyncSession = Depends(get_db),
    admin_user: User = Depends(get_admin_user)
):
    """
    **역할**: n8n 워크플로우를 트리거하여 크롤링 룰을 자동 생성합니다.\n
    **사용처**: 관리자 페이지에서 크롤링 룰을 자동으로 생성할 때 사용됩니다.\n
    **권한**: 관리자 전용\n

    **작동 방식**:
    1. n8n 워크플로우를 트리거하여 목록 페이지와 상세 페이지를 크롤링합니다.
    2. AI API를 통해 크롤링 룰을 자동 생성합니다.
    3. 생성된 룰을 콜백을 통해 DB에 저장합니다.

    **Args**:
    - `request` (GenerateCrawlRuleRequest): 크롤링 룰 생성 요청 데이터.
      - `crawling_site_id` (int): 크롤링 대상 사이트 ID.
      - `list_url` (str): 목록 페이지 URL.
      - `max_items` (Optional[int]): 크롤링할 최대 항목 수 (기본값: 5, 최대: 20).

    **Returns**:
    - `GenerateCrawlRuleResponse`: 워크플로우 트리거 결과.
      - `success` (bool): 성공 여부.
      - `message` (str): 응답 메시지.
      - `workflow_id` (Optional[str]): n8n 워크플로우 실행 ID.

    **Raises**:
    - `SiteNotFoundException`: 지정된 `crawling_site_id`에 해당하는 사이트를 찾을 수 없는 경우 (HTTP 404 Not Found).
    - `SiteValidationException`: n8n 워크플로우 호출 실패 시 (HTTP 422 Unprocessable Entity).
    - `HTTPException` (403): 관리자 권한이 없는 경우.
    - `HTTPException` (500): 서버 오류 발생 시.
    """
    logger.info(f"크롤링 룰 자동 생성 API 호출: admin_user={admin_user.username}, crawling_site_id={request.crawling_site_id}")
    try:
        result = await service.trigger_n8n_crawl_rule_generation(db, request)
        logger.info(f"크롤링 룰 자동 생성 API 완료: workflow_id={result.workflow_id}")
        return result
    except exceptions.SiteNotFoundException:
        raise
    except exceptions.SiteValidationException:
        raise
    except Exception as e:
        logger.exception(f"크롤링 룰 자동 생성 중 오류: {str(e)}")
        raise HTTPException(status_code=500, detail=f"서버 오류: {str(e)}")


# 크롤링 룰 업데이트 콜백 (n8n에서 호출)
@router.post(
    "/crawl-rule/callback",
    response_model=schemas.SiteResponse,
    status_code=status.HTTP_200_OK,
    summary="크롤링 룰 업데이트 콜백",
)
async def update_crawl_rule_callback(
    request: schemas.UpdateCrawlRuleRequest,
    db: AsyncSession = Depends(get_db)
):
    """
    **역할**: n8n에서 생성된 크롤링 룰을 DB에 업데이트합니다 (콜백용).\n
    **사용처**: n8n 워크플로우가 크롤링 룰 생성 완료 후 자동으로 호출합니다.\n
    **권한**: 인증 불필요 (내부 콜백용)\n

    **주의**: 이 엔드포인트는 n8n에서만 호출되므로 인증을 생략합니다.
    내부 네트워크에서만 접근 가능하도록 nginx 설정이 필요합니다.

    **Args**:
    - `request` (UpdateCrawlRuleRequest): 크롤링 룰 업데이트 요청 데이터.
      - `crawling_site_id` (int): 크롤링 대상 사이트 ID.
      - `crawl_rule_json` (Dict): 생성된 크롤링 룰 JSON.
      - `status` (str): 상태 (success/failed).
      - `error_message` (Optional[str]): 에러 메시지 (실패 시).

    **Returns**:
    - `SiteResponse`: 업데이트된 사이트 정보.

    **Raises**:
    - `SiteNotFoundException`: 지정된 `crawling_site_id`에 해당하는 사이트를 찾을 수 없는 경우 (HTTP 404 Not Found).
    - `HTTPException` (500): 서버 오류 발생 시.
    """
    logger.info(f"크롤링 룰 업데이트 콜백 호출: crawling_site_id={request.crawling_site_id}, status={request.status}")
    try:
        updated_site = await service.update_crawl_rule_from_n8n(db, request)
        logger.info(f"크롤링 룰 업데이트 콜백 완료: crawling_site_id={request.crawling_site_id}")
        return schemas.SiteResponse.model_validate(updated_site.site)
    except exceptions.SiteNotFoundException:
        raise
    except Exception as e:
        logger.exception(f"크롤링 룰 업데이트 콜백 중 오류: {str(e)}")
        raise HTTPException(status_code=500, detail=f"서버 오류: {str(e)}")
