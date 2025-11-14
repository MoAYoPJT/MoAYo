"""
크롤링 스케줄러 서비스
지역별 크롤링을 스케줄링하고 관리합니다.
"""

import logging
from typing import Dict, List, Optional
from datetime import datetime
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, and_, or_
from sqlalchemy.orm import selectinload

from ..admin.models import CrawlingSite, SourceSite
from .service import run_crawling_test

logger = logging.getLogger(__name__)


async def get_sites_by_region_pattern(
    db: AsyncSession,
    region_pattern: str
) -> List[CrawlingSite]:
    """
    지역 패턴으로 크롤링 사이트 조회
    
    Args:
        db: 데이터베이스 세션
        region_pattern: 지역 이름 패턴 (예: "서울", "경기도", "대구")
                       "서울"이면 "서울특별시", "서울시청" 등이 매칭됨
    
    Returns:
        해당 지역의 활성화된 크롤링 사이트 리스트
    """
    try:
        # source_sites에서 region_name이 패턴과 일치하는 사이트 찾기
        stmt = select(CrawlingSite).options(
            selectinload(CrawlingSite.source_site)
        ).join(SourceSite).where(
            and_(
                CrawlingSite.is_active == True,
                CrawlingSite.crawl_rule_json.isnot(None),
                or_(
                    SourceSite.region_name.like(f'%{region_pattern}%'),
                    SourceSite.name.like(f'%{region_pattern}%')
                )
            )
        )
        
        result = await db.execute(stmt)
        sites = result.scalars().all()
        
        logger.info(f"지역 패턴 '{region_pattern}'에 해당하는 크롤링 사이트 {len(sites)}개 조회")
        return list(sites)
        
    except Exception as e:
        logger.error(f"지역별 사이트 조회 중 오류: {e}", exc_info=True)
        return []


async def crawl_by_region(
    db: AsyncSession,
    region_pattern: str,
    max_items_per_office: Optional[int] = None
) -> Dict:
    """
    특정 지역의 크롤링 사이트들을 크롤링합니다.
    
    Args:
        db: 데이터베이스 세션
        region_pattern: 지역 이름 패턴 (예: "서울", "경기도", "대구")
        max_items_per_office: 각 사이트당 최대 크롤링 개수 (None이면 config 값 사용)
    
    Returns:
        크롤링 결과 딕셔너리
    """
    try:
        logger.info(f"[스케줄러] 지역별 크롤링 시작: {region_pattern}")
        
        # 해당 지역의 사이트 이름 목록 가져오기
        sites = await get_sites_by_region_pattern(db, region_pattern)
        
        if not sites:
            logger.warning(f"[스케줄러] '{region_pattern}' 지역에 해당하는 크롤링 사이트가 없습니다.")
            return {
                "success": False,
                "message": f"'{region_pattern}' 지역에 해당하는 크롤링 사이트가 없습니다.",
                "region_pattern": region_pattern,
                "sites_count": 0
            }
        
        # 사이트 이름 리스트 추출
        office_names = [site.source_site.name for site in sites]
        unique_office_names = list(set(office_names))
        
        logger.info(f"[스케줄러] 크롤링 대상 사이트: {', '.join(unique_office_names)}")
        
        # 크롤링 실행
        result = await run_crawling_test(
            db=db,
            max_items_per_office=max_items_per_office,
            office_names=unique_office_names,
            auto_save_to_db=True
        )
        
        # 지역 정보 추가
        result["region_pattern"] = region_pattern
        result["sites_count"] = len(sites)
        
        logger.info(f"[스케줄러] 지역별 크롤링 완료: {region_pattern} - {result.get('message', '')}")
        
        return result
        
    except Exception as e:
        logger.error(f"[스케줄러] 지역별 크롤링 중 오류 발생: {e}", exc_info=True)
        return {
            "success": False,
            "error": str(e),
            "message": f"지역별 크롤링 중 오류가 발생했습니다: {str(e)}",
            "region_pattern": region_pattern
        }



