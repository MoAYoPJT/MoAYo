#!/usr/bin/env python3
"""
크롤링을 직접 실행하는 스크립트
API 서버 없이 크롤링을 실행할 수 있습니다.

사용법:
    python -m src.crawling.run_crawling_script
    python -m src.crawling.run_crawling_script --max-items 10
    python -m src.crawling.run_crawling_script --offices "성동구청" "강남구청"
"""

import asyncio
import sys
import logging
import argparse
from pathlib import Path

# 프로젝트 루트를 sys.path에 추가
script_dir = Path(__file__).parent.resolve()
backend_src_root = script_dir.parent.resolve()
backend_root = backend_src_root.parent.resolve()
project_root = backend_root.parent.resolve()

sys.path.insert(0, str(backend_src_root))
sys.path.insert(0, str(backend_root))

# 로깅 설정
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


async def main():
    """메인 실행 함수"""
    parser = argparse.ArgumentParser(description='크롤링 실행 스크립트')
    parser.add_argument(
        '--max-items',
        type=int,
        default=5,
        help='각 사이트당 최대 크롤링 개수 (기본값: 5)'
    )
    parser.add_argument(
        '--offices',
        nargs='+',
        default=None,
        help='크롤링할 사이트 이름 리스트 (예: --offices "성동구청" "강남구청")'
    )
    parser.add_argument(
        '--no-save',
        action='store_true',
        help='DB에 저장하지 않음 (크롤링만 실행)'
    )

    args = parser.parse_args()

    try:
        # DB 연결 및 크롤링 실행
        from src.database import async_session
        from src.crawling.service import run_crawling_test

        logger.info("="*60)
        logger.info("크롤링 스크립트 시작")
        logger.info(f"최대 항목 수: {args.max_items}개/사이트")
        if args.offices:
            logger.info(f"대상 사이트: {', '.join(args.offices)}")
        logger.info("="*60)

        async with async_session() as db:
            result = await run_crawling_test(
                db=db,
                max_items_per_office=args.max_items,
                office_names=args.offices,
                auto_save_to_db=not args.no_save
            )

            # 결과 출력
            print("\n" + "="*60)
            print("크롤링 결과")
            print("="*60)
            print(f"성공: {result.get('success')}")
            print(f"메시지: {result.get('message')}")
            if result.get('list_items'):
                print(f"목록 항목 수: {result.get('list_items')}")
            if result.get('detail_items'):
                print(f"상세 항목 수: {result.get('detail_items')}")
            if result.get('sites'):
                print(f"크롤링한 사이트: {', '.join(result.get('sites', []))}")
            if result.get('db_save'):
                db_save = result.get('db_save', {})
                print(f"\nDB 저장 결과:")
                print(f"  저장: {db_save.get('saved_count', 0)}개")
                print(f"  건너뛰기: {db_save.get('skipped_count', 0)}개")
                print(f"  오류: {db_save.get('error_count', 0)}개")
            if result.get('error'):
                print(f"오류: {result.get('error')}")
            print("="*60)

            # 성공 여부에 따라 exit code 설정
            sys.exit(0 if result.get('success') else 1)

    except Exception as e:
        logger.error(f"크롤링 실행 중 오류 발생: {e}", exc_info=True)
        print(f"\n오류 발생: {e}")
        sys.exit(1)


if __name__ == "__main__":
    asyncio.run(main())

