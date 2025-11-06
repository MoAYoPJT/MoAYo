#!/usr/bin/env python3
"""
특정 S3 키에 대한 Presigned URL 생성 스크립트
"""

from check_s3_files import generate_presigned_url

def main():
    s3_key = "images/profiles/6/ChatGPT Image 2025년 11월 5일 오후 02_52_53.png"
    
    print(f"S3 Key: {s3_key}")
    print("-" * 60)
    
    # 이미지 파일이므로 24시간 유효
    presigned_url = generate_presigned_url(s3_key, expiration=86400)
    
    if presigned_url:
        print(f"\n✅ Presigned URL 생성 성공!")
        print(f"   유효기간: 24시간")
        print(f"\n📋 URL:")
        print(f"   {presigned_url}")
        print(f"\n💡 이 URL을 브라우저 주소창에 붙여넣거나 HTML에서 <img src='{presigned_url}'> 태그로 사용하세요.")
    else:
        print("\n❌ Presigned URL 생성 실패")
        print("   S3 설정을 확인하거나 파일이 존재하는지 확인해주세요.")

if __name__ == "__main__":
    main()

