#!/usr/bin/env python3
"""
URL 변환 유틸리티
다운로드 전용 URL을 이미지로 표시할 수 있는 URL로 변환하는 도구
"""

import requests
import base64
from typing import Optional
from urllib.parse import urlparse, urlunparse


def convert_download_to_preview_url(download_url: str) -> Optional[str]:
    """
    다운로드 URL을 미리보기 URL로 변환 시도
    강남구청의 경우 /download.do를 /view.do 또는 /preview.do로 변환
    """
    if '/download.do' in download_url:
        # download.do를 view.do로 변환
        view_url = download_url.replace('/download.do', '/view.do')
        return view_url
    
    if '/download.do' in download_url:
        # 또는 preview.do로 변환
        preview_url = download_url.replace('/download.do', '/preview.do')
        return preview_url
    
    return None


def download_and_convert_to_data_url(url: str, timeout: int = 10) -> Optional[str]:
    """
    이미지를 다운로드하여 Base64 Data URL로 변환
    이렇게 하면 <img> 태그에서 직접 사용 가능
    
    Args:
        url: 이미지 URL
        timeout: 요청 타임아웃 (초)
    
    Returns:
        Data URL (예: data:image/jpeg;base64,/9j/4AAQSkZJRg...) 또는 None
    """
    try:
        response = requests.get(url, timeout=timeout, stream=True)
        response.raise_for_status()
        
        # Content-Type 확인
        content_type = response.headers.get('Content-Type', 'image/jpeg')
        
        # 이미지가 아닌 경우 None 반환
        if not content_type.startswith('image/'):
            return None
        
        # 이미지 데이터를 Base64로 인코딩
        image_data = response.content
        base64_data = base64.b64encode(image_data).decode('utf-8')
        
        # Data URL 생성
        data_url = f"data:{content_type};base64,{base64_data}"
        
        return data_url
    
    except Exception as e:
        print(f"❌ 이미지 다운로드 및 변환 실패: {e}")
        return None


def get_image_display_url(original_url: str, s3_key: Optional[str] = None, 
                         s3_presigned_url: Optional[str] = None) -> str:
    """
    이미지를 표시할 수 있는 최적의 URL 반환
    
    우선순위:
    1. S3 Presigned URL (있는 경우)
    2. S3 Public URL (있는 경우)
    3. 원본 URL을 미리보기 URL로 변환 시도
    4. 원본 URL (그대로 사용)
    
    Args:
        original_url: 원본 다운로드 URL
        s3_key: S3 키 (있는 경우)
        s3_presigned_url: S3 Presigned URL (있는 경우)
    
    Returns:
        이미지 표시용 URL
    """
    # 1. S3 Presigned URL이 있으면 우선 사용
    if s3_presigned_url:
        return s3_presigned_url
    
    # 2. S3 키가 있으면 Public URL 생성 (비공개 버킷이면 작동 안 함)
    if s3_key:
        from check_s3_files import generate_s3_url
        s3_public_url = generate_s3_url(s3_key)
        return s3_public_url
    
    # 3. 다운로드 URL을 미리보기 URL로 변환 시도
    preview_url = convert_download_to_preview_url(original_url)
    if preview_url:
        return preview_url
    
    # 4. 원본 URL 반환 (작동 안 할 수도 있음)
    return original_url


def create_html_with_converted_images(images: list, output_file: str = "images_display.html"):
    """
    다운로드 URL을 Data URL로 변환하여 HTML 생성
    
    Args:
        images: [(title, download_url, s3_key, s3_presigned_url), ...] 형식의 리스트
        output_file: 출력 파일명
    """
    html_content = """<!DOCTYPE html>
<html lang="ko">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>이미지 미리보기</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            margin: 20px;
            background-color: #f5f5f5;
        }
        .image-container {
            display: grid;
            grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
            gap: 20px;
            margin-top: 20px;
        }
        .image-item {
            background: white;
            padding: 15px;
            border-radius: 8px;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        }
        .image-item img {
            width: 100%;
            height: auto;
            border-radius: 4px;
        }
        .image-title {
            margin-top: 10px;
            font-weight: bold;
            color: #333;
        }
        .image-url {
            margin-top: 5px;
            font-size: 12px;
            color: #666;
            word-break: break-all;
        }
    </style>
</head>
<body>
    <h1>🖼️ 이미지 미리보기</h1>
    <div class="image-container">
"""
    
    for title, download_url, s3_key, s3_presigned_url in images:
        # 최적의 URL 선택
        display_url = get_image_display_url(download_url, s3_key, s3_presigned_url)
        
        # 다운로드 URL이고 S3 URL이 없으면 Data URL로 변환 시도
        if '/download.do' in download_url and not s3_presigned_url:
            print(f"다운로드 URL을 Data URL로 변환 중: {title}")
            data_url = download_and_convert_to_data_url(download_url)
            if data_url:
                display_url = data_url
                print(f"  ✅ 변환 성공: {title}")
            else:
                print(f"  ⚠️  변환 실패, 원본 URL 사용: {title}")
        
        html_content += f"""
        <div class="image-item">
            <img src="{display_url}" alt="{title}" onerror="this.onerror=null; this.src='data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iMjAwIiBoZWlnaHQ9IjIwMCIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIj48cmVjdCB3aWR0aD0iMjAwIiBoZWlnaHQ9IjIwMCIgZmlsbD0iI2VlZSIvPjx0ZXh0IHg9IjUwJSIgeT0iNTAlIiBmb250LWZhbWlseT0iQXJpYWwiIGZvbnQtc2l6ZT0iMTQiIGZpbGw9IiM5OTkiIHRleHQtYW5jaG9yPSJtaWRkbGUiIGR5PSIuM2VtIj7qsoLsnYQg7JesIOyVleuLtOydmCDsi5w8L3RleHQ+PC9zdmc+';">
            <div class="image-title">{title}</div>
            <div class="image-url">원본: {download_url[:80]}...</div>
        </div>
"""
    
    html_content += """
    </div>
</body>
</html>
"""
    
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(html_content)
    
    print(f"✅ HTML 파일이 생성되었습니다: {output_file}")


if __name__ == "__main__":
    # 테스트
    test_url = "http://www.gangnam.go.kr/file/2/get/7f5c3d3d-2e40-4d61-bac8-7e62c5fab3cc/download.do"
    
    print("다운로드 URL을 미리보기 URL로 변환 시도:")
    preview_url = convert_download_to_preview_url(test_url)
    print(f"  변환된 URL: {preview_url}")
    
    print("\n다운로드 URL을 Data URL로 변환 시도:")
    data_url = download_and_convert_to_data_url(test_url)
    if data_url:
        print(f"  ✅ 변환 성공! (길이: {len(data_url)} 문자)")
        print(f"  Data URL 시작: {data_url[:50]}...")
    else:
        print("  ⚠️  변환 실패")

