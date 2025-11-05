#!/usr/bin/env python3
"""
S3 업로드 테스트 스크립트
extracted_contents_with_content.json 파일을 읽어서 첨부파일의 S3 업로드 상태를 확인합니다.
"""

import json
import os
import boto3
from pathlib import Path
from dotenv import load_dotenv

# .env 파일 로드
load_dotenv()

# S3 설정 (main_content_extractor_revised.py와 동일하게 환경변수에서 읽거나 직접 설정)
S3_ENABLED = True  # main_content_extractor_revised.py와 동일하게 설정
S3_BUCKET_NAME = os.getenv("S3_BUCKET_NAME", "")
S3_REGION = os.getenv("AWS_REGION", "ap-northeast-2")
AWS_ACCESS_KEY_ID = os.getenv("AWS_ACCESS_KEY_ID", "")
AWS_SECRET_ACCESS_KEY = os.getenv("AWS_SECRET_ACCESS_KEY", "")

# S3 클라이언트는 필요할 때만 초기화
_s3_client = None

def get_s3_client():
    """S3 클라이언트를 초기화하고 반환합니다."""
    global _s3_client
    if _s3_client is None:
        if not S3_ENABLED:
            return None
        if not S3_BUCKET_NAME or not AWS_ACCESS_KEY_ID or not AWS_SECRET_ACCESS_KEY:
            print("⚠️  S3 설정이 완료되지 않았습니다.")
            return None
        _s3_client = boto3.client(
            's3',
            region_name=S3_REGION,
            aws_access_key_id=AWS_ACCESS_KEY_ID,
            aws_secret_access_key=AWS_SECRET_ACCESS_KEY
        )
    return _s3_client

def check_s3_connection():
    """S3 연결을 확인합니다."""
    try:
        client = get_s3_client()
        if client is None:
            return False
        client.head_bucket(Bucket=S3_BUCKET_NAME)
        print(f"✅ S3 연결 성공: {S3_BUCKET_NAME}")
        return True
    except Exception as e:
        print(f"❌ S3 연결 실패: {e}")
        return False

def file_exists_in_s3(s3_key: str) -> bool:
    """S3에 파일이 존재하는지 확인합니다."""
    try:
        client = get_s3_client()
        if client is None:
            return False
        client.head_object(Bucket=S3_BUCKET_NAME, Key=s3_key)
        return True
    except Exception as e:
        return False

def main():
    """메인 함수"""
    # S3 연결 확인
    if not check_s3_connection():
        return
    
    # JSON 파일 읽기
    json_path = Path("data/extracted_contents_with_content.json")
    if not json_path.exists():
        print(f"❌ JSON 파일을 찾을 수 없습니다: {json_path}")
        return
    
    with open(json_path, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    print("=" * 60)
    print("S3 업로드 테스트 결과")
    print("=" * 60)
    
    # 통계
    total_attachments = 0
    successful_uploads = 0
    failed_uploads = 0
    url_only = 0
    s3_key_but_no_file = 0
    
    # 각 항목 순회
    for item in data:
        office = item.get('office', '알 수 없')
        attachments = item.get('attachments', [])
        
        for attachment in attachments:
            total_attachments += 1
            filename = attachment.get('filename', '알 수 없')
            original_url = attachment.get('original_url', '')
            local_path = attachment.get('local_path')
            s3_key = attachment.get('s3_key')
            
            if s3_key:
                # S3 키가 있는 경우 파일 존재 여부 확인
                if file_exists_in_s3(s3_key):
                    successful_uploads += 1
                    print(f"✅ [{office}] {filename}")
                    print(f"   S3 Key: {s3_key}")
                else:
                    s3_key_but_no_file += 1
                    print(f"⚠️  [{office}] {filename}")
                    print(f"   S3 Key: {s3_key} (파일 없음)")
            elif local_path:
                # 로컬 파일은 있지만 S3 업로드 실패
                failed_uploads += 1
                print(f"❌ [{office}] {filename}")
                print(f"   로컬 파일: {local_path} (S3 업로드 실패)")
            else:
                # URL만 저장된 경우
                url_only += 1
                print(f"ℹ️  [{office}] {filename} (URL만 저장됨)")
    
    # 요약
    print("=" * 60)
    print("요약")
    print("=" * 60)
    print(f"전체 첨부파일: {total_attachments}")
    print(f"✅ S3 업로드 성공: {successful_uploads}")
    print(f"⚠️  S3 키는 있지만 파일 없음: {s3_key_but_no_file}")
    print(f"❌ S3 업로드 실패: {failed_uploads}")
    print("=" * 60)
    
    # S3 버킷의 크롤링 파일 목록 확인
    try:
        client = get_s3_client()
        if client:
            prefix = "images/crawling/"
            response = client.list_objects_v2(Bucket=S3_BUCKET_NAME, Prefix=prefix)
            
            if 'Contents' in response:
                files = response['Contents']
                print(f"\n📁 S3 버킷의 크롤링 파일 확인:")
                print(f"   총 {len(files)}개 파일이 S3에 있습니다.")
                for file_info in files[:10]:  # 최대 10개만 표시
                    key = file_info['Key']
                    size = file_info['Size']
                    print(f"   - {key} ({size:,} bytes)")
                if len(files) > 10:
                    print(f"   ... 외 {len(files) - 10}개 파일")
    except Exception as e:
        print(f"⚠️  S3 파일 목록 조회 실패: {e}")

if __name__ == "__main__":
    main()

