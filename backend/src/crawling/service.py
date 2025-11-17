"""
크롤링 서비스
로컬 도커 DB를 사용하여 크롤링을 실행합니다.
"""

import sys
import os
import logging
import json
import asyncio
import time
from pathlib import Path
from typing import Dict, List, Optional
from sqlalchemy.ext.asyncio import AsyncSession

# 백엔드 내부 경로 설정
script_dir = Path(__file__).parent.resolve()  # backend/src/crawling
backend_root = script_dir.parent.parent.resolve()  # backend
project_root = backend_root.parent.resolve()  # 프로젝트 루트 (백엔드 외부)

# config 모듈 import
from .config import MAX_ITEMS_PER_OFFICE

logger = logging.getLogger(__name__)


def format_elapsed_time(seconds: float) -> str:
    """
    경과 시간을 읽기 쉬운 형식으로 포맷팅

    Args:
        seconds: 경과 시간 (초)

    Returns:
        포맷팅된 시간 문자열 (예: "1분 23초", "45초")
    """
    if seconds < 60:
        return f"{int(seconds)}초"
    elif seconds < 3600:
        minutes = int(seconds // 60)
        secs = int(seconds % 60)
        return f"{minutes}분 {secs}초"
    else:
        hours = int(seconds // 3600)
        minutes = int((seconds % 3600) // 60)
        secs = int(seconds % 60)
        return f"{hours}시간 {minutes}분 {secs}초"


async def run_crawling_test(
    db: AsyncSession,
    max_items_per_office: int = None,
    office_names: Optional[List[str]] = None,
    auto_save_to_db: bool = True
) -> Dict:
    """
    크롤링 테스트 실행 및 자동 DB 저장

    Args:
        db: 데이터베이스 세션
        max_items_per_office: 각 사이트당 최대 크롤링 개수 (None이면 config의 MAX_ITEMS_PER_OFFICE 사용, 기본값: 20)
        office_names: 크롤링할 사이트 이름 리스트 (None이면 전체, source_site.name 기준)
        auto_save_to_db: 크롤링 완료 후 자동으로 DB에 저장할지 여부 (기본값: True)

    Returns:
        크롤링 및 DB 저장 결과 딕셔너리
    """
    # max_items_per_office가 지정되지 않으면 config 값 사용
    if max_items_per_office is None:
        max_items_per_office = MAX_ITEMS_PER_OFFICE
    start_time = time.time()  # 크롤링 시작 시간 기록

    try:
        # 규칙 동기화 (JSON 파일 → DB)
        logger.info("="*60)
        logger.info("📋 크롤링 규칙 동기화 시작 (JSON → DB)")
        logger.info("="*60)
        try:
            from .rule_sync import sync_rules_from_json_to_db
            script_dir = Path(__file__).parent.resolve()
            rules_dir = script_dir / 'rules'
            sync_result = await sync_rules_from_json_to_db(db, rules_dir)
            if sync_result.get('success'):
                logger.info(f"✅ 규칙 동기화 완료: {sync_result.get('updated_count', 0)}개 업데이트")
            else:
                logger.warning(f"⚠️ 규칙 동기화 실패: {sync_result.get('error', '알 수 없는 오류')}")
        except Exception as e:
            logger.warning(f"⚠️ 규칙 동기화 중 오류 발생 (계속 진행): {e}", exc_info=True)
        logger.info("="*60)

        # DB에서 crawling_sites 조회
        from sqlalchemy import select, and_
        from sqlalchemy.orm import selectinload
        from ..admin.models import CrawlingSite, SourceSite

        logger.info("DB에서 크롤링 대상 사이트 조회 중...")

        # crawling_sites 조회 (is_active=True이고 category='NOTICE'인 사이트만)
        stmt = select(CrawlingSite).options(
            selectinload(CrawlingSite.source_site)
        ).where(
            and_(
                CrawlingSite.is_active == True,
                CrawlingSite.category == 'NOTICE'  # FESTIVAL 제외
            )
        )

        # office_names 필터링 (source_site.name 기준)
        if office_names:
            stmt = stmt.join(SourceSite).where(
                SourceSite.name.in_(office_names)
            )
        else:
            stmt = stmt.join(SourceSite)

        result = await db.execute(stmt)
        all_crawling_sites = result.scalars().all()

        if not all_crawling_sites:
            return {
                "success": False,
                "error": "크롤링할 사이트가 없습니다.",
                "message": "DB에서 활성화된 크롤링 사이트를 찾을 수 없습니다.",
                "warnings": []
            }

        # 규칙이 있는 사이트와 없는 사이트 구분
        crawling_sites = []
        sites_without_rules = []
        warnings = []

        for cs in all_crawling_sites:
            if cs.crawl_rule_json is None:
                source_site = cs.source_site
                sites_without_rules.append(f"{source_site.name} ({cs.crawlsite_name})")
            else:
                crawling_sites.append(cs)

        # 규칙이 없는 사이트가 있으면 경고 추가
        if sites_without_rules:
            warning_msg = f"크롤링 규칙이 없어서 제외된 사이트: {', '.join(sites_without_rules)}"
            warnings.append(warning_msg)
            logger.warning(warning_msg)

        if not crawling_sites:
            return {
                "success": False,
                "error": "크롤링할 사이트가 없습니다.",
                "message": "크롤링 규칙이 있는 활성화된 사이트를 찾을 수 없습니다.",
                "warnings": warnings
            }

        logger.info(f"DB에서 {len(crawling_sites)}개 크롤링 사이트 조회 완료 (규칙 없음: {len(sites_without_rules)}개)")

        # 크롤링에 사용할 사이트 정보 구성
        sites_data = []
        for cs in crawling_sites:
            source_site = cs.source_site
            sites_data.append({
                'name': source_site.name,  # office 이름 (source_site.name 사용)
                'base_url': cs.crawlsite_url,  # 크롤링 대상 URL
                'source_base_url': source_site.base_url,  # source_sites 테이블의 base_url (상대경로 변환용)
                'crawl_rule_json': cs.crawl_rule_json,  # 크롤링 규칙 JSON
                'crawling_site_id': cs.id,  # 나중에 사용할 수 있도록 ID도 저장
                'crawling_site_name': cs.crawlsite_name  # 크롤링 사이트 이름
            })
            logger.debug(f"크롤링 대상: {source_site.name} - {cs.crawlsite_url} (source_base_url: {source_site.base_url})")

        # 각 사이트별로 순차적으로 크롤링 (개별 작업 생성)
        from .job_logger import CrawlJobLogger

        all_results = []
        total_saved = 0
        total_skipped = 0

        for site_info in sites_data:
            crawling_site_id = site_info['crawling_site_id']
            site_job_logger = CrawlJobLogger(db, crawling_site_id)

            try:
                # 사이트별 작업 시작
                await site_job_logger.start_job()
                await site_job_logger.log("INFO", f"크롤링 시작: {site_info['name']} - {site_info['base_url']}")

                # 단일 사이트 크롤링 실행
                from .service_single_site import _run_single_site_crawling
                loop = asyncio.get_event_loop()
                site_result = await loop.run_in_executor(
                    None,
                    _run_single_site_crawling,
                    max_items_per_office,
                    site_info
                )

                # 크롤링 성공 시 DB 저장
                if site_result.get("success") and auto_save_to_db:
                    await site_job_logger.log("INFO", "[단계 3] DB 저장 시작")
                    try:
                        from .db_service import save_crawling_results_to_db

                        json_file_path = site_result.get("json_file_path")
                        if json_file_path:
                            db_result = await save_crawling_results_to_db(db, json_file_path)

                            saved_count = db_result.get("saved_count", 0)
                            skipped_count = db_result.get("skipped_count", 0)
                            total_saved += saved_count
                            total_skipped += skipped_count

                            await site_job_logger.update_stats(
                                announcements_added=saved_count,
                                announcements_updated=0
                            )
                            await site_job_logger.log("INFO", f"DB 저장 완료: {saved_count}개 저장, {skipped_count}개 건너뛰기")

                            site_result["db_save"] = db_result
                        else:
                            await site_job_logger.log("WARNING", "저장할 JSON 파일이 없습니다")
                    except Exception as e:
                        await site_job_logger.log("ERROR", f"DB 저장 중 오류 발생: {str(e)}")
                        logger.error(f"[{site_info['name']}] DB 저장 중 오류: {e}", exc_info=True)

                # 사이트별 작업 종료
                saved_count = site_result.get("db_save", {}).get("saved_count", 0) if site_result.get("success") else 0
                await site_job_logger.finish_job(
                    status="success" if site_result.get("success") else "failed",
                    error_message=site_result.get("error"),
                    announcements_added=saved_count
                )
                await db.commit()

                all_results.append({
                    'site': site_info['name'],
                    'result': site_result
                })

            except Exception as e:
                error_msg = str(e)
                await site_job_logger.fail_job(error_msg)
                await db.commit()
                logger.error(f"[{site_info['name']}] 크롤링 중 오류: {e}", exc_info=True)
                all_results.append({
                    'site': site_info['name'],
                    'result': {
                        "success": False,
                        "error": error_msg
                    }
                })

        # 전체 결과 집계
        success_count = sum(1 for r in all_results if r['result'].get("success"))
        failed_count = len(all_results) - success_count

        result = {
            "success": success_count > 0,
            "message": f"총 {len(all_results)}개 사이트 중 {success_count}개 성공, {failed_count}개 실패",
            "total_sites": len(all_results),
            "success_sites": success_count,
            "failed_sites": failed_count,
            "total_saved": total_saved,
            "total_skipped": total_skipped,
            "sites": all_results
        }

        # 경고 메시지 추가 (규칙이 없는 사이트 등)
        if warnings:
            if "warnings" not in result:
                result["warnings"] = []
            result["warnings"].extend(warnings)
            if result.get("message"):
                result["message"] += f" | 경고: {len(warnings)}개"

        # 총 소요 시간 계산
        elapsed_time = time.time() - start_time
        result["elapsed_time_seconds"] = round(elapsed_time, 2)
        result["elapsed_time_formatted"] = format_elapsed_time(elapsed_time)

        logger.info(f"크롤링 완료: 총 소요 시간 {result['elapsed_time_formatted']}")

        return result
    except Exception as e:
        elapsed_time = time.time() - start_time
        error_msg = str(e)

        logger.error(f"크롤링 테스트 실행 중 오류 발생: {e}", exc_info=True)
        return {
            "success": False,
            "error": error_msg,
            "message": "크롤링 실행 중 오류가 발생했습니다.",
            "warnings": [],
            "elapsed_time_seconds": round(elapsed_time, 2),
            "elapsed_time_formatted": format_elapsed_time(elapsed_time)
        }


def _run_crawling_sync(
    max_items_per_office: int = 5,
    sites_data: List[Dict] = None
) -> Dict:
    """
    크롤링 실행 (동기 함수)

    Args:
        max_items_per_office: 각 사이트당 최대 크롤링 개수
        sites_data: DB에서 조회한 크롤링 사이트 정보 리스트
    """
    try:
        logger.info("="*60)
        logger.info("크롤링 테스트 시작")
        logger.info(f"최대 항목 수: {max_items_per_office}개/사이트")
        if sites_data:
            site_names = [s['name'] for s in sites_data]
            logger.info(f"대상 사이트: {', '.join(site_names)}")
        logger.info("="*60)

        if not sites_data:
            return {
                "success": False,
                "error": "크롤링할 사이트가 없습니다.",
                "message": "사이트 데이터가 제공되지 않았습니다."
            }

        # 단계 1: 목록 페이지 크롤링
        logger.info("\n[단계 1] 목록 페이지 크롤링 시작")

        # 크롤링 모듈 import (같은 폴더에서)
        try:
            from .content_extractor_with_rules import extract_from_page_with_rule
            from .crawl_rule_parser import CrawlRuleParser
        except ImportError as e:
            logger.error(f"크롤링 모듈 import 실패: {e}")
            raise

        try:
            all_extracted = []
            site_summaries = []  # 사이트별 요약 정보

            # DB에서 받은 사이트 정보로 크롤링 실행
            for site in sites_data:
                office = site['name']
                base_url = site['base_url']
                crawl_rule_json = site['crawl_rule_json']

                logger.info(f"="*60)
                logger.info(f"크롤링 시작: {office} - {base_url}")
                logger.info(f"="*60)

                rule_parser = CrawlRuleParser(crawl_rule_json)
                extracted = extract_from_page_with_rule(
                    office, base_url, rule_parser, max_items=max_items_per_office
                )

                # 사이트별 요약 정보 저장
                site_summaries.append({
                    'office': office,
                    'extracted_count': len(extracted),
                    'urls': [item.get('url') for item in extracted if item.get('url')]
                })

                all_extracted.extend(extracted)
                logger.info(f"[{office}] 크롤링 완료: {len(extracted)}개 항목 추출\n")

            # 결과 저장
            data_dir = script_dir / 'data'
            data_dir.mkdir(parents=True, exist_ok=True)  # 디렉토리가 없으면 생성
            output_file = str(data_dir / 'extracted_contents.json')
            with open(output_file, 'w', encoding='utf-8') as f:
                json.dump(all_extracted, f, ensure_ascii=False, indent=2)

            # 사이트별 요약 출력
            logger.info(f"\n[단계 1 완료] 총 {len(all_extracted)}개 항목 추출")
            logger.info(f"\n{'='*60}")
            logger.info("사이트별 크롤링 요약:")
            for summary in site_summaries:
                unique_urls = len(set(summary['urls']))
                duplicates = summary['extracted_count'] - unique_urls
                status = "⚠️ 중복 있음" if duplicates > 0 else "✅ 정상"
                logger.info(f"  - {summary['office']}: {summary['extracted_count']}개 추출 (고유: {unique_urls}개, 중복: {duplicates}개) {status}")
            logger.info(f"{'='*60}\n")

            # 단계 2: 상세 페이지 크롤링
            logger.info("\n[단계 2] 상세 페이지 크롤링 시작")
            from .main_content_extractor_with_rules import main as extract_detail_main

            # 상세 페이지 크롤링 실행
            extract_detail_main()

            logger.info("\n[단계 2 완료] 상세 페이지 크롤링 완료")

            # 결과 파일 확인
            detail_output_file = str(data_dir / 'extracted_contents_with_content.json')
            detail_count = 0
            if os.path.exists(detail_output_file):
                with open(detail_output_file, 'r', encoding='utf-8') as f:
                    detail_data = json.load(f)
                    detail_count = len(detail_data)

            return {
                "success": True,
                "message": "크롤링 테스트가 성공적으로 완료되었습니다.",
                "list_items": len(all_extracted),
                "detail_items": detail_count,
                "sites": [s['name'] for s in sites_data],
                "json_file_path": detail_output_file if os.path.exists(detail_output_file) else None
            }

        finally:
            # 원래 값으로 복원 (필요시)
            pass

    except Exception as e:
        logger.error(f"크롤링 실행 중 오류: {e}", exc_info=True)
        return {
            "success": False,
            "error": str(e),
            "message": f"크롤링 실행 중 오류가 발생했습니다: {str(e)}"
        }

