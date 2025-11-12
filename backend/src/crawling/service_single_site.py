"""
단일 사이트 크롤링 함수
"""

import json
import os
import logging
from pathlib import Path
from typing import Dict

from .content_extractor_with_rules import extract_from_page_with_rule
from .crawl_rule_parser import CrawlRuleParser
from .main_content_extractor_with_rules import main as extract_detail_main

logger = logging.getLogger(__name__)

# 스크립트 디렉토리 경로
script_dir = Path(__file__).parent.resolve()


def _run_single_site_crawling(
    max_items_per_office: int = 5,
    site_info: Dict = None
) -> Dict:
    """
    단일 사이트 크롤링 실행 (동기 함수)
    
    Args:
        max_items_per_office: 최대 크롤링 개수
        site_info: 사이트 정보 딕셔너리
    
    Returns:
        크롤링 결과 딕셔너리
    """
    try:
        office = site_info['name']
        base_url = site_info['base_url']
        crawl_rule_json = site_info['crawl_rule_json']
        
        logger.info(f"="*60)
        logger.info(f"크롤링 시작: {office} - {base_url}")
        logger.info(f"="*60)
        
        # 단계 1: 목록 페이지 크롤링
        logger.info(f"\n[{office}] [단계 1] 목록 페이지 크롤링 시작")
        
        rule_parser = CrawlRuleParser(crawl_rule_json)
        extracted = extract_from_page_with_rule(
            office, base_url, rule_parser, max_items=max_items_per_office
        )
        
        logger.info(f"[{office}] 목록 페이지 크롤링 완료: {len(extracted)}개 항목 추출")
        
        if not extracted:
            return {
                "success": True,
                "message": f"{office} 크롤링 완료 (추출된 항목 없음)",
                "list_items": 0,
                "detail_items": 0,
                "json_file_path": None
            }
        
        # 결과 저장 (단일 사이트용 임시 파일)
        data_dir = script_dir / 'data'
        data_dir.mkdir(parents=True, exist_ok=True)
        
        # 사이트별 고유 파일명 생성
        site_safe_name = office.replace(" ", "_").replace("/", "_")
        temp_output_file = str(data_dir / f'extracted_contents_{site_safe_name}.json')
        
        with open(temp_output_file, 'w', encoding='utf-8') as f:
            json.dump(extracted, f, ensure_ascii=False, indent=2)
        
        logger.info(f"[{office}] 목록 페이지 결과 저장: {temp_output_file}")
        
        # 단계 2: 상세 페이지 크롤링
        logger.info(f"\n[{office}] [단계 2] 상세 페이지 크롤링 시작")
        
        # 상세 페이지 크롤링을 위해 임시로 입력 파일 설정
        # main_content_extractor_with_rules는 extracted_contents.json을 읽으므로
        # 임시 파일을 extracted_contents.json으로 복사
        main_input_file = str(data_dir / 'extracted_contents.json')
        with open(temp_output_file, 'r', encoding='utf-8') as src:
            with open(main_input_file, 'w', encoding='utf-8') as dst:
                dst.write(src.read())
        
        # 상세 페이지 크롤링 실행
        extract_detail_main()
        
        # 상세 페이지 결과 파일 확인
        detail_output_file = str(data_dir / 'extracted_contents_with_content.json')
        detail_count = 0
        if os.path.exists(detail_output_file):
            with open(detail_output_file, 'r', encoding='utf-8') as f:
                detail_data = json.load(f)
                detail_count = len(detail_data)
            
            # 사이트별 상세 결과 파일로 복사
            site_detail_output = str(data_dir / f'extracted_contents_with_content_{site_safe_name}.json')
            with open(detail_output_file, 'r', encoding='utf-8') as src:
                with open(site_detail_output, 'w', encoding='utf-8') as dst:
                    dst.write(src.read())
            
            logger.info(f"[{office}] 상세 페이지 크롤링 완료: {detail_count}개 항목")
            logger.info(f"[{office}] 상세 페이지 결과 저장: {site_detail_output}")
            
            return {
                "success": True,
                "message": f"{office} 크롤링 완료",
                "list_items": len(extracted),
                "detail_items": detail_count,
                "json_file_path": site_detail_output
            }
        else:
            logger.warning(f"[{office}] 상세 페이지 결과 파일을 찾을 수 없습니다: {detail_output_file}")
            return {
                "success": True,
                "message": f"{office} 크롤링 완료 (상세 페이지 결과 없음)",
                "list_items": len(extracted),
                "detail_items": 0,
                "json_file_path": None
            }
    
    except Exception as e:
        logger.error(f"[{site_info.get('name', 'Unknown')}] 크롤링 실행 중 오류: {e}", exc_info=True)
        return {
            "success": False,
            "error": str(e),
            "message": f"크롤링 실행 중 오류가 발생했습니다: {str(e)}"
        }

