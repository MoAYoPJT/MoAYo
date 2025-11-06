#!/usr/bin/env python3
"""
통합 크롤링 실행 스크립트
단계 1-5까지 자동 실행 (DB 저장 제외)
"""

import sys
import os
import logging
import subprocess
from pathlib import Path

# 프로젝트 루트 경로
project_root = Path(__file__).parent.resolve()

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

def check_file_exists(filepath: str, description: str) -> bool:
    """파일 존재 여부 확인"""
    if os.path.exists(filepath):
        logger.info(f"✓ {description}: {filepath}")
        return True
    else:
        logger.warning(f"✗ {description} 파일이 없습니다: {filepath}")
        return False

def run_step(step_num: int, step_name: str, script_path: str):
    """각 단계 실행"""
    logger.info(f"\n{'='*60}")
    logger.info(f"단계 {step_num}: {step_name}")
    logger.info(f"{'='*60}")
    
    try:
        # Python 스크립트 실행 (실시간 출력을 위해 capture_output=False)
        # Windows 인코딩 문제 해결: errors='replace' 또는 'ignore' 사용
        process = subprocess.Popen(
            [sys.executable, script_path],
            cwd=project_root,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            encoding='utf-8',
            errors='replace',  # 인코딩 오류 시 대체 문자로 처리
            bufsize=1  # 줄 단위 버퍼링
        )
        
        # 실시간 출력 및 중단 처리
        try:
            for line in process.stdout:
                print(line, end='', flush=True)
            
            process.wait()
            return_code = process.returncode
            
        except KeyboardInterrupt:
            logger.warning(f"\n단계 {step_num} 중단 요청됨. 프로세스 종료 중...")
            process.terminate()
            try:
                process.wait(timeout=5)
            except subprocess.TimeoutExpired:
                process.kill()
            raise  # KeyboardInterrupt를 다시 발생시켜 메인에서 처리
        
        if return_code == 0:
            logger.info(f"✓ 단계 {step_num} 완료: {step_name}")
            return True
        else:
            logger.error(f"✗ 단계 {step_num} 실패: 종료 코드 {return_code}")
            return False
        
    except KeyboardInterrupt:
        raise  # 상위로 전달
    except FileNotFoundError as e:
        logger.error(f"✗ 단계 {step_num} 실패: 파일을 찾을 수 없습니다 - {e}")
        return False
    except Exception as e:
        logger.error(f"✗ 단계 {step_num} 실패: {e}", exc_info=True)
        return False

def main():
    """메인 실행 함수"""
    logger.info("="*60)
    logger.info("크롤링 프로세스 시작")
    logger.info("="*60)
    
    # 환경변수로 개수 제한 설정 (기본값: 10개)
    max_items = os.environ.get('MAX_ITEMS_PER_OFFICE', '10')
    os.environ['MAX_ITEMS_PER_OFFICE'] = str(max_items)
    logger.info(f"각 지자체당 최대 추출 개수: {max_items}개")
    logger.info("(환경변수 MAX_ITEMS_PER_OFFICE로 변경 가능)")
    logger.info("S3 업로드: 비활성화 (main_content_extractor_revised.py에서 하드코딩됨)")
    
    # 필수 파일 확인
    required_files = [
        ('data/local_sites.csv', '지자체 정보 CSV'),
    ]
    
    missing_files = []
    for filepath, desc in required_files:
        if not check_file_exists(filepath, desc):
            missing_files.append(filepath)
    
    if missing_files:
        logger.error(f"필수 파일이 없습니다: {', '.join(missing_files)}")
        logger.error("프로그램을 종료합니다.")
        return False
    
    # 단계별 실행
    steps = [
        (1, "테이블 분석 (Table Analysis)", 
         "src/table_analyzer_selenium.py"),
        (2, "콘텐츠 목록 추출 (Content List Extraction)", 
         "src/content_extractor.py"),
        (3, "상세 콘텐츠 추출 (Content Detail Extraction)", 
         "src/main_content_extractor_revised.py"),
    ]
    
    results = []
    try:
        for step_num, step_name, script_path in steps:
            success = run_step(step_num, step_name, script_path)
            results.append((step_num, step_name, success))
            
            # 실패 시 다음 단계로 진행할지 확인
            if not success:
                logger.warning(f"단계 {step_num} 실패. 계속 진행하시겠습니까? (y/n)")
                # 자동으로 계속 진행 (실제로는 사용자 입력을 받을 수 있음)
                # response = input().strip().lower()
                # if response != 'y':
                #     break
    except KeyboardInterrupt:
        logger.warning("\n\n⚠ 크롤링 프로세스가 사용자에 의해 중단되었습니다.")
        logger.info("이미 완료된 단계의 결과는 저장되어 있습니다.")
        return False
    
    # 최종 결과 요약
    logger.info("\n" + "="*60)
    logger.info("크롤링 프로세스 완료")
    logger.info("="*60)
    
    for step_num, step_name, success in results:
        status = "✓ 성공" if success else "✗ 실패"
        logger.info(f"단계 {step_num}: {step_name} - {status}")
    
    # 생성된 파일 확인
    logger.info("\n생성된 파일:")
    output_files = [
        ('data/table_analysis_results.json', '테이블 분석 결과'),
        ('data/extracted_contents.json', '추출된 콘텐츠 목록'),
        ('data/extracted_contents_with_content.json', '상세 콘텐츠 포함 결과'),
    ]
    
    for filepath, desc in output_files:
        if os.path.exists(filepath):
            size = os.path.getsize(filepath)
            logger.info(f"  ✓ {desc}: {filepath} ({size:,} bytes)")
        else:
            logger.warning(f"  ✗ {desc}: {filepath} (생성되지 않음)")
    
    # 성공 여부 확인
    all_success = all(success for _, _, success in results)
    
    if all_success:
        logger.info("\n✓ 모든 단계가 성공적으로 완료되었습니다!")
        return True
    else:
        logger.warning("\n⚠ 일부 단계가 실패했습니다. 위의 로그를 확인하세요.")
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

