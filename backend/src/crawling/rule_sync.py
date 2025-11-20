"""
크롤링 규칙 동기화 모듈
JSON 파일의 규칙과 DB의 crawl_rule_json을 비교하여 업데이트합니다.
"""

import json
import logging
from pathlib import Path
from typing import Dict, Optional, List

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from ..admin.models import CrawlingSite, SourceSite

logger = logging.getLogger(__name__)


def load_rule_from_json(site_name: str, rules_dir: Path) -> Optional[Dict]:
    """
    JSON 파일에서 크롤링 규칙을 로드합니다.

    Args:
        site_name: 사이트 이름
        rules_dir: 규칙 파일이 있는 디렉토리

    Returns:
        크롤링 규칙 딕셔너리 또는 None
    """
    # 사이트 이름에 따라 JSON 파일 매핑
    site_to_file = {
        '성동구청': 'crawl_rule_seongdong_example.json',
        '서울시청': 'crawl_rule_seoul_example.json',
        '서울특별시청': 'crawl_rule_seoul_example.json',
        '강남구청': 'crawl_rule_gangnam_example.json',
    }

    # 부분 매칭도 시도
    json_file = None
    for key in site_to_file.keys():
        if key in site_name or site_name in key:
            json_file = site_to_file[key]
            break

    if not json_file:
        logger.warning(f"JSON 규칙 파일을 찾을 수 없습니다: {site_name}")
        return None

    json_path = rules_dir / json_file
    if not json_path.exists():
        logger.warning(f"JSON 파일이 존재하지 않습니다: {json_path}")
        return None

    try:
        with open(json_path, 'r', encoding='utf-8') as f:
            rule = json.load(f)
        return rule
    except Exception as e:
        logger.error(f"JSON 파일 읽기 실패 ({json_path}): {e}")
        return None


def compare_rules(rule1: Dict, rule2: Dict) -> bool:
    """
    두 규칙이 동일한지 비교합니다.

    Args:
        rule1: 첫 번째 규칙
        rule2: 두 번째 규칙

    Returns:
        동일하면 True, 다르면 False
    """
    # JSON을 문자열로 변환하여 비교 (순서 무시)
    try:
        rule1_str = json.dumps(rule1, sort_keys=True, ensure_ascii=False)
        rule2_str = json.dumps(rule2, sort_keys=True, ensure_ascii=False)
        return rule1_str == rule2_str
    except Exception as e:
        logger.warning(f"규칙 비교 중 오류: {e}")
        return False


async def sync_rules_from_json_to_db(
    db: AsyncSession,
    rules_dir: Optional[Path] = None
) -> Dict:
    """
    JSON 파일의 규칙과 DB의 crawl_rule_json을 비교하여 업데이트합니다.

    Args:
        db: 데이터베이스 세션
        rules_dir: 규칙 파일이 있는 디렉토리 (None이면 기본 경로 사용)

    Returns:
        동기화 결과 딕셔너리
    """
    if rules_dir is None:
        script_dir = Path(__file__).parent.resolve()
        rules_dir = script_dir / 'rules'

    if not rules_dir.exists():
        logger.warning(f"규칙 디렉토리가 존재하지 않습니다: {rules_dir}")
        return {
            "success": False,
            "error": f"규칙 디렉토리가 존재하지 않습니다: {rules_dir}",
            "updated_count": 0,
            "skipped_count": 0
        }

    # DB에서 모든 활성화된 crawling_sites 조회
    from sqlalchemy.orm import selectinload

    stmt = select(CrawlingSite).options(
        selectinload(CrawlingSite.source_site)
    ).where(
        CrawlingSite.is_active == True
    ).join(SourceSite)

    result = await db.execute(stmt)
    crawling_sites = result.scalars().all()

    if not crawling_sites:
        logger.info("동기화할 크롤링 사이트가 없습니다.")
        return {
            "success": True,
            "message": "동기화할 크롤링 사이트가 없습니다.",
            "updated_count": 0,
            "skipped_count": 0
        }

    updated_count = 0
    skipped_count = 0
    errors = []

    logger.info(f"📋 크롤링 규칙 동기화 시작: {len(crawling_sites)}개 사이트")

    for cs in crawling_sites:
        try:
            source_site = cs.source_site
            site_name = source_site.name

            # JSON 파일에서 규칙 로드
            json_rule = load_rule_from_json(site_name, rules_dir)

            if not json_rule:
                skipped_count += 1
                logger.debug(f"[{site_name}] JSON 규칙 파일을 찾을 수 없어 건너뜀")
                continue

            # DB의 규칙과 비교
            db_rule = cs.crawl_rule_json

            if db_rule is None:
                # DB에 규칙이 없으면 추가
                cs.crawl_rule_json = json_rule
                updated_count += 1
                logger.info(f"[{site_name}] ✅ 규칙 추가 (DB에 규칙 없음)")
            elif not compare_rules(json_rule, db_rule):
                # 규칙이 다르면 업데이트
                cs.crawl_rule_json = json_rule
                updated_count += 1
                logger.info(f"[{site_name}] ✅ 규칙 업데이트 (JSON과 DB 규칙이 다름)")
            else:
                skipped_count += 1
                logger.debug(f"[{site_name}] 규칙 동일 (업데이트 불필요)")

        except Exception as e:
            error_msg = f"[{site_name}] 규칙 동기화 중 오류: {e}"
            errors.append(error_msg)
            logger.error(error_msg, exc_info=True)
            skipped_count += 1

    # 변경사항 커밋
    try:
        await db.commit()
        logger.info(f"✅ 규칙 동기화 완료: 업데이트={updated_count}, 건너뛰기={skipped_count}, 오류={len(errors)}")
    except Exception as e:
        await db.rollback()
        logger.error(f"규칙 동기화 커밋 실패: {e}")
        return {
            "success": False,
            "error": f"커밋 실패: {e}",
            "updated_count": 0,
            "skipped_count": skipped_count,
            "errors": errors
        }

    return {
        "success": True,
        "message": f"규칙 동기화 완료: {updated_count}개 업데이트, {skipped_count}개 건너뛰기",
        "updated_count": updated_count,
        "skipped_count": skipped_count,
        "errors": errors[:10] if errors else []  # 최대 10개만
    }

