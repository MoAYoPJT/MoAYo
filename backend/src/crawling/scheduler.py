"""
크롤링 스케줄러
APScheduler를 사용하여 지역별 크롤링을 스케줄링합니다.
"""

import logging
import json
import asyncio
from pathlib import Path
from typing import Dict, Optional, Callable, List
from datetime import datetime
from apscheduler.schedulers.asyncio import AsyncIOScheduler
from apscheduler.triggers.cron import CronTrigger
from apscheduler.jobstores.memory import MemoryJobStore
from apscheduler.executors.asyncio import AsyncIOExecutor
from pytz import timezone

from .scheduler_service import crawl_by_region
from ..database import async_session

logger = logging.getLogger(__name__)

# 전역 스케줄러 인스턴스
scheduler: Optional[AsyncIOScheduler] = None


def init_scheduler():
    """
    스케줄러 초기화
    """
    global scheduler

    if scheduler is not None:
        logger.warning("스케줄러가 이미 초기화되어 있습니다.")
        return

    # 스케줄러 설정 (한국 시간대 사용)
    jobstores = {
        'default': MemoryJobStore()
    }
    executors = {
        'default': AsyncIOExecutor()
    }
    job_defaults = {
        'coalesce': True,  # 여러 개의 실행이 누적되면 하나로 합침
        'max_instances': 1,  # 동시에 실행되는 인스턴스는 최대 1개
        'misfire_grace_time': 3600  # 실행을 놓친 경우 1시간 내에는 실행
    }

    scheduler = AsyncIOScheduler(
        jobstores=jobstores,
        executors=executors,
        job_defaults=job_defaults,
        timezone=timezone('Asia/Seoul')
    )

    logger.info("크롤링 스케줄러 초기화 완료")


def start_scheduler():
    """스케줄러 시작"""
    global scheduler

    if scheduler is None:
        raise RuntimeError("스케줄러가 초기화되지 않았습니다. init_scheduler()를 먼저 호출하세요.")

    if scheduler.running:
        logger.warning("스케줄러가 이미 실행 중입니다.")
        return

    scheduler.start()
    logger.info("크롤링 스케줄러 시작됨")


def stop_scheduler():
    """스케줄러 중지"""
    global scheduler

    if scheduler is None:
        return

    if scheduler.running:
        scheduler.shutdown()
        logger.info("크롤링 스케줄러 중지됨")
    else:
        logger.warning("스케줄러가 실행 중이 아닙니다.")


async def _crawl_region_job(region_pattern: str, max_items_per_office: Optional[int] = None):
    """
    지역별 크롤링 Job 실행 함수

    Args:
        region_pattern: 지역 이름 패턴
        max_items_per_office: 각 사이트당 최대 크롤링 개수
    """
    try:
        # DB 세션 직접 생성
        async with async_session() as db:
            try:
                # 크롤링 실행
                result = await crawl_by_region(
                    db=db,
                    region_pattern=region_pattern,
                    max_items_per_office=max_items_per_office
                )

                if result.get("success"):
                    logger.info(f"[스케줄러] {region_pattern} 지역 크롤링 성공: {result.get('message', '')}")
                else:
                    logger.error(f"[스케줄러] {region_pattern} 지역 크롤링 실패: {result.get('error', '')}")

            except Exception as e:
                logger.error(f"[스케줄러] {region_pattern} 지역 크롤링 실행 중 오류: {e}", exc_info=True)
                await db.rollback()

    except Exception as e:
        logger.error(f"[스케줄러] {region_pattern} 지역 크롤링 Job 실행 중 오류: {e}", exc_info=True)


def add_region_schedule(
    region_pattern: str,
    hour: int,
    minute: int = 0,
    max_items_per_office: Optional[int] = None,
    enabled: bool = True
) -> Optional[str]:
    """
    지역별 크롤링 스케줄 추가

    Args:
        region_pattern: 지역 이름 패턴 (예: "서울", "경기도")
        hour: 실행 시간 (시, 0-23)
        minute: 실행 시간 (분, 0-59, 기본값: 0)
        max_items_per_office: 각 사이트당 최대 크롤링 개수 (None이면 config 값 사용)
        enabled: 스케줄 활성화 여부 (기본값: True)

    Returns:
        Job ID 또는 None (실패 시)
    """
    global scheduler

    if scheduler is None:
        logger.error("스케줄러가 초기화되지 않았습니다.")
        return None

    try:
        # Job ID 생성 (지역 패턴 기반)
        job_id = f"crawl_region_{region_pattern}"

        # 기존 Job이 있으면 제거
        if scheduler.get_job(job_id):
            scheduler.remove_job(job_id)
            logger.info(f"기존 스케줄 제거: {job_id}")

        if not enabled:
            logger.info(f"스케줄 비활성화: {region_pattern} (시간: {hour:02d}:{minute:02d})")
            return None

        # Cron 트리거 생성 (매일 지정된 시간에 실행)
        trigger = CronTrigger(
            hour=hour,
            minute=minute,
            timezone=timezone('Asia/Seoul')
        )

        # Job 추가
        scheduler.add_job(
            func=_crawl_region_job,
            trigger=trigger,
            args=[region_pattern, max_items_per_office],
            id=job_id,
            name=f"{region_pattern} 지역 크롤링",
            replace_existing=True
        )

        # Job을 다시 조회하여 next_run_time 가져오기
        job = scheduler.get_job(job_id)
        next_run = getattr(job, 'next_run_time', None) if job else None
        next_run_str = next_run.isoformat() if next_run else "알 수 없음"
        logger.info(f"스케줄 추가: {region_pattern} - 매일 {hour:02d}:{minute:02d} (다음 실행: {next_run_str})")

        return job_id

    except Exception as e:
        logger.error(f"스케줄 추가 중 오류: {e}", exc_info=True)
        return None


def remove_region_schedule(region_pattern: str) -> bool:
    """
    지역별 크롤링 스케줄 제거

    Args:
        region_pattern: 지역 이름 패턴

    Returns:
        성공 여부
    """
    global scheduler

    if scheduler is None:
        logger.error("스케줄러가 초기화되지 않았습니다.")
        return False

    try:
        job_id = f"crawl_region_{region_pattern}"

        if scheduler.get_job(job_id):
            scheduler.remove_job(job_id)
            logger.info(f"스케줄 제거: {job_id}")
            return True
        else:
            logger.warning(f"스케줄을 찾을 수 없습니다: {job_id}")
            return False

    except Exception as e:
        logger.error(f"스케줄 제거 중 오류: {e}", exc_info=True)
        return False


def update_region_schedule(
    region_pattern: str,
    hour: Optional[int] = None,
    minute: Optional[int] = None,
    max_items_per_office: Optional[int] = None,
    enabled: Optional[bool] = None
) -> Optional[str]:
    """
    지역별 크롤링 스케줄 수정

    Args:
        region_pattern: 지역 이름 패턴
        hour: 실행 시간 (시, None이면 변경 안 함)
        minute: 실행 시간 (분, None이면 변경 안 함)
        max_items_per_office: 각 사이트당 최대 크롤링 개수 (None이면 변경 안 함)
        enabled: 스케줄 활성화 여부 (None이면 변경 안 함)

    Returns:
        Job ID 또는 None (실패 시)
    """
    global scheduler

    if scheduler is None:
        logger.error("스케줄러가 초기화되지 않았습니다.")
        return None

    try:
        job_id = f"crawl_region_{region_pattern}"
        job = scheduler.get_job(job_id)

        if not job:
            logger.warning(f"스케줄을 찾을 수 없습니다: {job_id}")
            return None

        # 현재 설정 가져오기
        current_hour = None
        current_minute = None
        try:
            if hasattr(job.trigger, 'fields') and len(job.trigger.fields) > 5:
                hour_field = job.trigger.fields[4]
                minute_field = job.trigger.fields[5]
                if hasattr(hour_field, 'expressions') and hour_field.expressions:
                    current_hour = list(hour_field.expressions[0].values)[0] if hasattr(hour_field.expressions[0], 'values') else None
                if hasattr(minute_field, 'expressions') and minute_field.expressions:
                    current_minute = list(minute_field.expressions[0].values)[0] if hasattr(minute_field.expressions[0], 'values') else None
        except Exception as e:
            logger.warning(f"현재 설정 가져오기 실패: {e}")
        current_args = job.args if job.args else []
        current_max_items = current_args[1] if len(current_args) > 1 else None

        # 새로운 값 설정 (None이면 기존 값 유지)
        new_hour = hour if hour is not None else (current_hour if current_hour is not None else 0)
        new_minute = minute if minute is not None else (current_minute if current_minute is not None else 0)
        new_max_items = max_items_per_office if max_items_per_office is not None else current_max_items
        new_enabled = enabled if enabled is not None else True

        # 스케줄 제거 후 재추가
        scheduler.remove_job(job_id)

        if new_enabled:
            return add_region_schedule(
                region_pattern=region_pattern,
                hour=new_hour,
                minute=new_minute,
                max_items_per_office=new_max_items,
                enabled=True
            )
        else:
            logger.info(f"스케줄 비활성화: {region_pattern}")
            return None

    except Exception as e:
        logger.error(f"스케줄 수정 중 오류: {e}", exc_info=True)
        return None


def get_all_schedules() -> Dict[str, Dict]:
    """
    모든 스케줄 조회

    Returns:
        스케줄 딕셔너리 {region_pattern: {job_id, hour, minute, next_run_time, ...}}
    """
    global scheduler

    if scheduler is None:
        return {}

    schedules = {}

    try:
        for job in scheduler.get_jobs():
            if job.id.startswith("crawl_region_"):
                region_pattern = job.id.replace("crawl_region_", "")

                # 트리거에서 시간 정보 추출
                hour = None
                minute = None
                if hasattr(job.trigger, 'fields') and len(job.trigger.fields) > 5:
                    hour = job.trigger.fields[4].expressions[0].values[0] if job.trigger.fields[4].expressions else None
                    minute = job.trigger.fields[5].expressions[0].values[0] if job.trigger.fields[5].expressions else None

                # Job args에서 max_items_per_office 추출
                max_items = None
                if job.args and len(job.args) > 1:
                    max_items = job.args[1]

                next_run = getattr(job, 'next_run_time', None)
                schedules[region_pattern] = {
                    "job_id": job.id,
                    "hour": hour,
                    "minute": minute,
                    "max_items_per_office": max_items,
                    "enabled": True,
                    "next_run_time": next_run.isoformat() if next_run else None
                }
    except Exception as e:
        logger.error(f"스케줄 조회 중 오류: {e}", exc_info=True)

    return schedules


def load_schedules_from_json(json_file_path: Optional[str] = None) -> int:
    """
    JSON 파일에서 스케줄 설정 로드

    Args:
        json_file_path: JSON 파일 경로 (None이면 기본 경로 사용)

    Returns:
        로드된 스케줄 개수
    """
    if json_file_path is None:
        # 기본 경로: backend/src/crawling/schedules.json
        script_dir = Path(__file__).parent.resolve()
        json_file_path = str(script_dir / 'schedules.json')

    json_path = Path(json_file_path)

    if not json_path.exists():
        logger.warning(f"스케줄 JSON 파일을 찾을 수 없습니다: {json_file_path}")
        return 0

    try:
        with open(json_path, 'r', encoding='utf-8') as f:
            data = json.load(f)

        schedules = data.get('schedules', [])

        if not isinstance(schedules, list):
            logger.error("JSON 파일의 'schedules' 필드가 리스트가 아닙니다.")
            return 0

        loaded_count = 0
        for schedule_config in schedules:
            region_pattern = schedule_config.get('region_pattern')
            hour = schedule_config.get('hour')
            minute = schedule_config.get('minute', 0)
            enabled = schedule_config.get('enabled', True)

            if not region_pattern or hour is None:
                logger.warning(f"스케줄 설정이 올바르지 않습니다: {schedule_config}")
                continue

            if enabled:
                # max_items_per_office는 config의 기본값 사용 (None 전달)
                job_id = add_region_schedule(
                    region_pattern=region_pattern,
                    hour=hour,
                    minute=minute,
                    max_items_per_office=None,  # config 값 사용
                    enabled=True
                )
                if job_id:
                    loaded_count += 1

        logger.info(f"JSON 파일에서 스케줄 {loaded_count}개 로드 완료: {json_file_path}")
        return loaded_count

    except json.JSONDecodeError as e:
        logger.error(f"JSON 파일 파싱 오류: {e}")
        return 0
    except Exception as e:
        logger.error(f"스케줄 JSON 파일 로드 중 오류: {e}", exc_info=True)
        return 0

