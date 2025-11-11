#!/usr/bin/env python3
"""
JSON 크롤링 규칙을 사용하는 통합 크롤링 실행 스크립트
DB에서 crawl_rule_json을 가져와서 크롤링 수행
"""

import sys
import os
import logging
import json
from pathlib import Path

# 프로젝트 루트 경로
project_root = Path(__file__).parent.resolve()
sys.path.insert(0, str(project_root / 'src'))
sys.path.insert(0, str(project_root))

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

def main():
    """메인 실행 함수"""
    logger.info("="*60)
    logger.info("JSON 규칙 기반 크롤링 프로세스 시작")
    logger.info("="*60)
    
    try:
        # 단계 1: 목록 페이지에서 제목, 날짜, URL 추출
        logger.info("\n" + "="*60)
        logger.info("단계 1: 목록 페이지 크롤링 (제목, 날짜, URL 추출)")
        logger.info("="*60)
        
        from crawl_rule.content_extractor_with_rules import main as extract_list_main
        extract_list_main()
        
        # 단계 2: 상세 페이지에서 본문, 첨부파일, 이미지 추출
        logger.info("\n" + "="*60)
        logger.info("단계 2: 상세 페이지 크롤링 (본문, 첨부파일, 이미지 추출)")
        logger.info("="*60)
        
        # extracted_contents.json 파일 확인
        extracted_file = project_root / 'data' / 'extracted_contents.json'
        if not extracted_file.exists():
            logger.error(f"목록 추출 결과 파일이 없습니다: {extracted_file}")
            logger.error("단계 1을 먼저 실행해주세요.")
            return False
        
        from crawl_rule.main_content_extractor_with_rules import main as extract_detail_main
        extract_detail_main()
        
        logger.info("\n" + "="*60)
        logger.info("크롤링 프로세스 완료")
        logger.info("="*60)
        return True
        
    except KeyboardInterrupt:
        logger.info("\n\n사용자에 의해 중단되었습니다.")
        return False
    except Exception as e:
        logger.error(f"\n치명적 오류 발생: {e}", exc_info=True)
        return False


if __name__ == "__main__":
    try:
        success = main()
        sys.exit(0 if success else 1)
    except KeyboardInterrupt:
        logger.info("\n\n사용자에 의해 중단되었습니다.")
        sys.exit(130)
    except Exception as e:
        logger.error(f"\n치명적 오류 발생: {e}", exc_info=True)
        sys.exit(1)

