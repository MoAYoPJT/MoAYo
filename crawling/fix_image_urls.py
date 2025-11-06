#!/usr/bin/env python3
"""
이미지 URL 수정 스크립트
다운로드 전용 URL을 이미지로 표시할 수 있는 URL로 변환
"""

import json
from pathlib import Path
from url_converter import (
    download_and_convert_to_data_url,
    convert_download_to_preview_url,
    get_image_display_url,
    create_html_with_converted_images
)
from check_s3_files import generate_presigned_url, generate_s3_url, is_image_file


def fix_image_urls_in_json(json_path: str = "data/extracted_contents_with_content.json"):
    """
    JSON 파일의 이미지 URL을 수정합니다.
    
    우선순위:
    1. S3 Presigned URL 사용 (있는 경우)
    2. 다운로드 URL을 미리보기 URL로 변환
    3. Data URL로 변환 (마지막 수단)
    """
    json_file = Path(json_path)
    if not json_file.exists():
        print(f"❌ JSON 파일을 찾을 수 없습니다: {json_path}")
        return
    
    with open(json_file, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    print("=" * 60)
    print("이미지 URL 수정 중...")
    print("=" * 60)
    
    fixed_count = 0
    image_items = []
    
    for item in data:
        office = item.get('office', '')
        attachments = item.get('attachments', [])
        
        for attachment in attachments:
            filename = attachment.get('filename', '')
            original_url = attachment.get('original_url', '')
            s3_key = attachment.get('s3_key')
            
            # 이미지 파일이고 다운로드 URL인 경우만 처리
            if is_image_file(filename) and original_url and '/download.do' in original_url:
                print(f"\n📷 [{office}] {filename}")
                print(f"   원본 URL: {original_url}")
                
                # 1. S3 Presigned URL 생성 시도
                if s3_key:
                    presigned_url = generate_presigned_url(s3_key, expiration=86400)
                    if presigned_url:
                        attachment['display_url'] = presigned_url
                        attachment['url_type'] = 's3_presigned'
                        print(f"   ✅ S3 Presigned URL 사용")
                        print(f"      {presigned_url[:80]}...")
                        fixed_count += 1
                        image_items.append((filename, original_url, s3_key, presigned_url))
                        continue
                
                # 2. 미리보기 URL로 변환 시도
                preview_url = convert_download_to_preview_url(original_url)
                if preview_url:
                    attachment['display_url'] = preview_url
                    attachment['url_type'] = 'preview_converted'
                    print(f"   ✅ 미리보기 URL로 변환")
                    print(f"      {preview_url}")
                    fixed_count += 1
                    image_items.append((filename, original_url, s3_key, None))
                    continue
                
                # 3. Data URL로 변환 시도 (느릴 수 있음)
                print(f"   ⏳ Data URL로 변환 중...")
                data_url = download_and_convert_to_data_url(original_url)
                if data_url:
                    attachment['display_url'] = data_url
                    attachment['url_type'] = 'data_url'
                    print(f"   ✅ Data URL로 변환 완료 (길이: {len(data_url)} 문자)")
                    fixed_count += 1
                    image_items.append((filename, original_url, s3_key, None))
                else:
                    print(f"   ⚠️  변환 실패, 원본 URL 유지")
                    attachment['display_url'] = original_url
                    attachment['url_type'] = 'original'
    
    # 수정된 데이터 저장
    output_file = json_path.replace('.json', '_fixed.json')
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    
    print("\n" + "=" * 60)
    print(f"✅ 완료: {fixed_count}개 이미지 URL 수정됨")
    print(f"   수정된 파일: {output_file}")
    
    # HTML 미리보기 생성
    if image_items:
        print("\n📄 HTML 미리보기 생성 중...")
        create_html_with_converted_images(image_items, "images_fixed_preview.html")
    
    return data


def create_simple_html_example():
    """간단한 HTML 예제 생성"""
    html = """<!DOCTYPE html>
<html lang="ko">
<head>
    <meta charset="UTF-8">
    <title>이미지 표시 예제</title>
    <style>
        body { font-family: Arial; margin: 20px; }
        .example { margin: 20px 0; padding: 15px; border: 1px solid #ddd; }
        img { max-width: 300px; margin: 10px 0; }
    </style>
</head>
<body>
    <h1>이미지 표시 방법 예제</h1>
    
    <div class="example">
        <h2>❌ 다운로드 URL (작동 안 함)</h2>
        <p>이 방법은 작동하지 않습니다:</p>
        <code>&lt;img src="http://www.gangnam.go.kr/file/2/get/.../download.do"&gt;</code>
        <br>
        <img src="http://www.gangnam.go.kr/file/2/get/7f5c3d3d-2e40-4d61-bac8-7e62c5fab3cc/download.do" 
             alt="다운로드 URL" 
             onerror="this.style.display='none'; this.nextElementSibling.style.display='block';">
        <p style="display:none; color:red;">⚠️ 이 이미지는 표시되지 않습니다 (AccessDenied 또는 다운로드만 가능)</p>
    </div>
    
    <div class="example">
        <h2>✅ 해결 방법 1: S3 Presigned URL 사용 (권장)</h2>
        <p>이미지를 S3에 업로드하고 Presigned URL 사용:</p>
        <code>&lt;img src="https://bucket.s3.amazonaws.com/images/...?X-Amz-Expires=86400&amp;..."&gt;</code>
        <p>💡 check_s3_files.py를 실행하여 Presigned URL을 얻으세요.</p>
    </div>
    
    <div class="example">
        <h2>✅ 해결 방법 2: 미리보기 URL로 변환</h2>
        <p>download.do를 view.do 또는 preview.do로 변경:</p>
        <code>&lt;img src="http://www.gangnam.go.kr/file/2/get/.../view.do"&gt;</code>
        <p>💡 일부 서버에서만 작동할 수 있습니다.</p>
    </div>
    
    <div class="example">
        <h2>✅ 해결 방법 3: Data URL 사용</h2>
        <p>이미지를 다운로드하여 Base64로 변환:</p>
        <code>&lt;img src="data:image/jpeg;base64,/9j/4AAQSkZJRg..."&gt;</code>
        <p>💡 Python 스크립트로 변환: url_converter.py</p>
    </div>
    
</body>
</html>
"""
    
    with open("image_display_example.html", 'w', encoding='utf-8') as f:
        f.write(html)
    
    print("✅ 예제 HTML 파일 생성: image_display_example.html")


if __name__ == "__main__":
    import sys
    
    if len(sys.argv) > 1 and sys.argv[1] == "example":
        create_simple_html_example()
    else:
        fix_image_urls_in_json()

