#!/usr/bin/env python3
"""
S3 파일 확인 스크립트
S3 버킷에 업로드된 크롤링 파일을 확인하고, 파일 목록을 보거나 특정 파일을 다운로드할 수 있습니다.
"""

import json
import os
import boto3
from pathlib import Path
from dotenv import load_dotenv
from urllib.parse import quote
from datetime import datetime

# .env 파일 로드
load_dotenv()

# S3 설정
S3_BUCKET_NAME = os.getenv("S3_BUCKET_NAME", "")
S3_REGION = os.getenv("AWS_REGION", "ap-northeast-2")
AWS_ACCESS_KEY_ID = os.getenv("AWS_ACCESS_KEY_ID", "")
AWS_SECRET_ACCESS_KEY = os.getenv("AWS_SECRET_ACCESS_KEY", "")

def get_s3_client():
    """S3 클라이언트를 초기화하고 반환합니다."""
    if not S3_BUCKET_NAME or not AWS_ACCESS_KEY_ID or not AWS_SECRET_ACCESS_KEY:
        print("⚠️  S3 설정이 완료되지 않았습니다.")
        print("   .env 파일에 다음 환경변수를 설정해주세요:")
        print("   - S3_BUCKET_NAME")
        print("   - AWS_ACCESS_KEY_ID")
        print("   - AWS_SECRET_ACCESS_KEY")
        print("   - AWS_REGION (선택사항, 기본값: ap-northeast-2)")
        return None
    
    try:
        client = boto3.client(
            's3',
            region_name=S3_REGION,
            aws_access_key_id=AWS_ACCESS_KEY_ID,
            aws_secret_access_key=AWS_SECRET_ACCESS_KEY
        )
        # 연결 테스트
        client.head_bucket(Bucket=S3_BUCKET_NAME)
        print(f"✅ S3 연결 성공: {S3_BUCKET_NAME} (리전: {S3_REGION})")
        return client
    except Exception as e:
        print(f"❌ S3 연결 실패: {e}")
        return None

def list_s3_files(prefixes=None, max_items=100):
    """
    S3 버킷의 파일 목록을 조회합니다.
    
    Args:
        prefixes: 검색할 접두사 리스트 (예: ["images/crawling/", "attachments/crawling/"])
                  None이면 기본값 ["images/crawling/", "attachments/crawling/"] 사용
        max_items: 최대 아이템 수
    """
    client = get_s3_client()
    if not client:
        return []
    
    if prefixes is None:
        prefixes = ["images/crawling/", "attachments/crawling/"]
    
    try:
        files = []
        paginator = client.get_paginator('list_objects_v2')
        
        for prefix in prefixes:
            for page in paginator.paginate(Bucket=S3_BUCKET_NAME, Prefix=prefix, MaxKeys=max_items):
                if 'Contents' in page:
                    files.extend(page['Contents'])
        
        return files
    except Exception as e:
        print(f"❌ 파일 목록 조회 실패: {e}")
        return []

def print_file_list(files, group_by_office=True):
    """파일 목록을 출력합니다."""
    if not files:
        print("📂 S3에 파일이 없습니다.")
        return
    
    print(f"\n📁 총 {len(files)}개 파일이 S3에 있습니다.\n")
    
    if group_by_office:
        # 지자체별로 그룹화
        by_office = {}
        for file_info in files:
            key = file_info['Key']
            # images/crawling/강남구청/filename.jpg 또는 attachments/crawling/강남구청/filename.pdf 형식
            parts = key.split('/')
            if len(parts) >= 3:
                office = parts[2]
                if office not in by_office:
                    by_office[office] = []
                by_office[office].append((key, file_info['Size'], file_info['LastModified']))
        
        for office, file_list in sorted(by_office.items()):
            print(f"🏛️  {office} ({len(file_list)}개 파일)")
            for key, size, modified in file_list[:5]:  # 최대 5개만 표시
                filename = key.split('/')[-1]
                print(f"   - {filename} ({size:,} bytes)")
                print(f"     Key: {key}")
                print(f"     업로드: {modified.strftime('%Y-%m-%d %H:%M:%S')}")
            if len(file_list) > 5:
                print(f"   ... 외 {len(file_list) - 5}개 파일")
            print()
    else:
        # 전체 목록
        for file_info in files:
            key = file_info['Key']
            size = file_info['Size']
            modified = file_info['LastModified']
            print(f"📄 {key}")
            print(f"   크기: {size:,} bytes")
            print(f"   업로드: {modified.strftime('%Y-%m-%d %H:%M:%S')}")
            print()

def generate_s3_url(s3_key):
    """
    S3 파일의 Public URL을 생성합니다.
    버킷이 공개되어 있고 객체도 공개일 때만 접근 가능합니다.
    """
    # URL 인코딩된 키
    encoded_key = quote(s3_key, safe='/')
    return f"https://{S3_BUCKET_NAME}.s3.{S3_REGION}.amazonaws.com/{encoded_key}"

def generate_presigned_url(s3_key, expiration=3600):
    """
    S3 파일의 Presigned URL을 생성합니다.
    비공개 버킷에서도 임시 접근이 가능합니다 (기본 1시간 유효).
    
    Args:
        s3_key: S3 객체 키
        expiration: URL 만료 시간 (초, 기본값: 3600 = 1시간)
    
    Returns:
        Presigned URL 또는 None (실패 시)
    """
    client = get_s3_client()
    if not client:
        return None
    
    try:
        url = client.generate_presigned_url(
            'get_object',
            Params={
                'Bucket': S3_BUCKET_NAME,
                'Key': s3_key,
            },
            ExpiresIn=expiration,
        )
        return url
    except Exception as e:
        print(f"❌ Presigned URL 생성 실패: {e}")
        return None

def is_image_file(filename):
    """파일명이 이미지 파일인지 확인합니다."""
    image_extensions = {'.jpg', '.jpeg', '.png', '.gif', '.webp', '.svg', '.bmp', '.ico', '.JPG', '.JPEG', '.PNG', '.GIF'}
    ext = os.path.splitext(filename)[1]
    return ext in image_extensions

def generate_html_preview(s3_keys, output_file="s3_images_preview.html"):
    """
    이미지 파일들을 HTML 페이지로 미리보기를 생성합니다.
    
    Args:
        s3_keys: (office, filename, s3_key) 튜플 리스트
        output_file: 출력할 HTML 파일 경로
    """
    image_items = [(office, filename, s3_key) for office, filename, s3_key in s3_keys if is_image_file(filename)]
    
    if not image_items:
        print("📄 이미지 파일이 없습니다.")
        return
    
    html_content = f"""<!DOCTYPE html>
<html lang="ko">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>S3 이미지 미리보기</title>
    <style>
        body {{
            font-family: Arial, sans-serif;
            margin: 20px;
            background-color: #f5f5f5;
        }}
        h1 {{
            color: #333;
        }}
        .office-section {{
            margin-bottom: 40px;
            background: white;
            padding: 20px;
            border-radius: 8px;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        }}
        .office-title {{
            font-size: 24px;
            font-weight: bold;
            margin-bottom: 20px;
            color: #2c3e50;
            border-bottom: 2px solid #3498db;
            padding-bottom: 10px;
        }}
        .image-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
            gap: 20px;
        }}
        .image-item {{
            border: 1px solid #ddd;
            border-radius: 8px;
            padding: 15px;
            background: #fff;
            transition: transform 0.2s;
        }}
        .image-item:hover {{
            transform: translateY(-5px);
            box-shadow: 0 4px 8px rgba(0,0,0,0.15);
        }}
        .image-item img {{
            width: 100%;
            height: auto;
            border-radius: 4px;
            margin-bottom: 10px;
            cursor: pointer;
        }}
        .image-item img:hover {{
            opacity: 0.9;
        }}
        .image-filename {{
            font-size: 12px;
            color: #666;
            word-break: break-all;
            margin-bottom: 5px;
        }}
        .image-url {{
            font-size: 10px;
            color: #999;
            word-break: break-all;
        }}
        .stats {{
            background: #3498db;
            color: white;
            padding: 15px;
            border-radius: 8px;
            margin-bottom: 20px;
        }}
    </style>
</head>
<body>
    <h1>🖼️ S3 이미지 미리보기</h1>
    <div class="stats">
        <strong>총 {len(image_items)}개 이미지</strong> | 생성 시간: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
    </div>
"""
    
    # 지자체별로 그룹화
    by_office = {}
    for office, filename, s3_key in image_items:
        if office not in by_office:
            by_office[office] = []
        by_office[office].append((filename, s3_key))
    
    # HTML 생성
    for office in sorted(by_office.keys()):
        html_content += f"""
    <div class="office-section">
        <div class="office-title">🏛️ {office} ({len(by_office[office])}개 이미지)</div>
        <div class="image-grid">
"""
        for filename, s3_key in by_office[office]:
            presigned_url = generate_presigned_url(s3_key, expiration=86400)  # 24시간 유효
            public_url = generate_s3_url(s3_key)
            image_url = presigned_url or public_url
            
            html_content += f"""
            <div class="image-item">
                <img src="{image_url}" alt="{filename}" onclick="window.open('{image_url}', '_blank')">
                <div class="image-filename">{filename}</div>
                <div class="image-url">{image_url[:80]}...</div>
            </div>
"""
        html_content += """
        </div>
    </div>
"""
    
    html_content += """
</body>
</html>
"""
    
    # HTML 파일 저장
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(html_content)
    
    print(f"✅ HTML 미리보기 파일이 생성되었습니다: {output_file}")
    print(f"   브라우저에서 열어서 이미지를 확인하세요!")

def download_file_from_s3(s3_key, local_path=None):
    """S3에서 파일을 다운로드합니다."""
    client = get_s3_client()
    if not client:
        return False
    
    if not local_path:
        # 기본 다운로드 디렉토리
        local_path = f"data/downloads/s3_{s3_key.replace('/', '_')}"
    
    try:
        # 디렉토리 생성
        os.makedirs(os.path.dirname(local_path), exist_ok=True)
        
        # 파일 다운로드
        client.download_file(S3_BUCKET_NAME, s3_key, local_path)
        print(f"✅ 다운로드 완료: {local_path}")
        return True
    except Exception as e:
        print(f"❌ 다운로드 실패: {e}")
        return False

def check_file_in_json():
    """JSON 파일에 기록된 S3 키를 확인합니다."""
    json_path = Path("data/extracted_contents_with_content.json")
    if not json_path.exists():
        print(f"❌ JSON 파일을 찾을 수 없습니다: {json_path}")
        return
    
    with open(json_path, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    print("\n📋 JSON 파일에서 S3 키 확인\n")
    
    s3_keys = []
    for item in data:
        office = item.get('office', '알 수 없')
        attachments = item.get('attachments', [])
        
        for attachment in attachments:
            filename = attachment.get('filename', '알 수 없')
            s3_key = attachment.get('s3_key')
            
            if s3_key:
                s3_keys.append((office, filename, s3_key))
                print(f"✅ [{office}] {filename}")
                print(f"   S3 Key: {s3_key}")
                
                # 이미지 파일인지 확인
                is_image = is_image_file(filename)
                
                if is_image:
                    # 이미지는 더 긴 시간 유효 (24시간)
                    presigned_url = generate_presigned_url(s3_key, expiration=86400)
                    public_url = generate_s3_url(s3_key)
                    print(f"   🖼️  이미지 URL (브라우저에서 바로 볼 수 있습니다):")
                    if presigned_url:
                        print(f"      ✅ Presigned URL (비공개 버킷에서도 작동):")
                        print(f"         {presigned_url}")
                        print(f"         ⏰ 유효기간: 24시간 (만료 후 접근 불가)")
                    print(f"   ⚠️  Public URL (버킷이 공개일 때만 작동, 현재는 비공개로 보임):")
                    print(f"      {public_url}")
                    print(f"   💡 위 Presigned URL을 브라우저 주소창에 붙여넣거나 HTML에서 <img src='{presigned_url or public_url}'> 태그로 사용하세요.")
                else:
                    presigned_url = generate_presigned_url(s3_key)
                    public_url = generate_s3_url(s3_key)
                    if presigned_url:
                        print(f"   ✅ Presigned URL (비공개 버킷에서도 작동, 1시간 유효):")
                        print(f"      {presigned_url}")
                    print(f"   ⚠️  Public URL (버킷이 공개일 때만 작동): {public_url}")
                print()
    
    print(f"\n📊 총 {len(s3_keys)}개 파일의 S3 키가 JSON에 기록되어 있습니다.")
    return s3_keys

def main():
    """메인 함수"""
    print("=" * 60)
    print("S3 파일 확인 도구")
    print("=" * 60)
    
    # 1. JSON 파일에서 S3 키 확인
    print("\n[1] JSON 파일에서 S3 키 확인")
    print("-" * 60)
    s3_keys = check_file_in_json()
    
    # 2. S3 버킷에서 파일 목록 확인
    print("\n[2] S3 버킷에서 파일 목록 확인")
    print("-" * 60)
    files = list_s3_files(prefixes=["images/crawling/", "attachments/crawling/"], max_items=100)
    print_file_list(files, group_by_office=True)
    
    # 3. AWS Console 접근 방법 안내
    print("\n[3] AWS Console에서 확인하는 방법")
    print("-" * 60)
    print(f"1. AWS Console에 로그인: https://console.aws.amazon.com/")
    print(f"2. S3 서비스로 이동")
    print(f"3. 버킷 이름: {S3_BUCKET_NAME}")
    print(f"4. 폴더 경로: images/crawling/ (이미지 파일)")
    print(f"   폴더 경로: attachments/crawling/ (문서 파일)")
    print(f"5. 리전: {S3_REGION}")
    print()
    
    # 4. 특정 파일 URL 생성 예시
    if s3_keys:
        print("\n[4] 파일 URL 생성 예시")
        print("-" * 60)
        office, filename, s3_key = s3_keys[0]
        public_url = generate_s3_url(s3_key)
        # 이미지 파일이면 24시간, 아니면 1시간
        expiration = 86400 if is_image_file(filename) else 3600
        presigned_url = generate_presigned_url(s3_key, expiration=expiration)
        
        print(f"파일: {filename}")
        print(f"S3 Key: {s3_key}")
        
        if presigned_url:
            expiration_text = "24시간" if is_image_file(filename) else "1시간"
            print(f"\n✅ Presigned URL (비공개 버킷에서도 작동, {expiration_text} 유효):")
            print(f"  {presigned_url}")
            print(f"\n💡 위 Presigned URL을 브라우저 주소창에 붙여넣으면 파일을 다운로드하거나 볼 수 있습니다.")
        
        print(f"\n⚠️  Public URL (버킷이 공개일 때만 작동, 현재는 비공개로 보임):")
        print(f"  {public_url}")
        print(f"  ⚠️  이 URL로 접근하면 'AccessDenied' 에러가 발생합니다.")
        
        print("\n📌 URL 종류 안내:")
        print("   ✅ Presigned URL (권장):")
        print("      - 비공개 버킷에서도 접근 가능")
        print("      - 이미지 파일: 24시간 유효")
        print("      - 기타 파일: 1시간 유효")
        print("      - ⚠️ 만료 시간이 지나면 'AccessDenied' 에러 발생 (파일은 S3에 그대로 존재)")
        print("      - 만료된 URL은 새로 생성해야 합니다 (스크립트 재실행)")
        print("   ⚠️  Public URL:")
        print("      - 버킷이 공개되어 있고 객체도 공개일 때만 접근 가능 (만료 없음)")
        print("      - 현재 버킷은 비공개 상태로 보임 (AccessDenied 에러 발생)")
        print("      - 버킷을 공개하려면 AWS Console에서 버킷 정책 설정 필요")
        print("\n💡 사용 권장:")
        print("   - 비공개 버킷에서는 Presigned URL 사용")
        print("   - 이미지 파일은 브라우저에서 URL을 직접 열어서 볼 수 있습니다")
        print("   - AWS Console에서 직접 확인하거나, 다운로드 스크립트를 사용할 수도 있습니다")
    
    # 5. 이미지 파일 HTML 미리보기 생성
    if s3_keys:
        image_count = sum(1 for _, filename, _ in s3_keys if is_image_file(filename))
        if image_count > 0:
            print("\n[5] 이미지 미리보기 HTML 생성")
            print("-" * 60)
            generate_html_preview(s3_keys)

if __name__ == "__main__":
    main()

