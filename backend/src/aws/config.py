"""
AWS 설정 모듈
환경 변수에서 AWS 및 S3 설정을 로드합니다.
"""
import os
from typing import Optional
from dotenv import load_dotenv

# .env 파일 로드
load_dotenv()


class AWSConfig:
    """AWS 및 S3 설정 클래스"""
    
    # AWS 자격 증명
    ACCESS_KEY_ID: str = os.getenv("AWS_ACCESS_KEY_ID", "")
    SECRET_ACCESS_KEY: str = os.getenv("AWS_SECRET_ACCESS_KEY", "")
    REGION: str = os.getenv("AWS_REGION", "ap-northeast-2")  # 기본값: 서울 리전
    
    # S3 버킷 설정
    BUCKET_NAME: str = os.getenv("S3_BUCKET_NAME", "")
    BASE_URL: Optional[str] = os.getenv("S3_BASE_URL")  # 선택사항
    
    @classmethod
    def get_s3_base_url(cls) -> str:
        """
        S3 BASE_URL이 설정되어 있으면 사용하고, 없으면 버킷 이름과 리전으로 구성합니다.
        """
        if cls.BASE_URL:
            return cls.BASE_URL.rstrip('/')
        
        if cls.BUCKET_NAME and cls.REGION:
            return f"https://{cls.BUCKET_NAME}.s3.{cls.REGION}.amazonaws.com"
        
        raise ValueError("S3_BUCKET_NAME과 AWS_REGION이 설정되지 않았습니다.")
    
    @classmethod
    def validate(cls) -> bool:
        """
        필수 설정값이 모두 있는지 검증합니다.
        """
        required_fields = [
            cls.ACCESS_KEY_ID,
            cls.SECRET_ACCESS_KEY,
            cls.REGION,
            cls.BUCKET_NAME,
        ]
        return all(field for field in required_fields)
    
    @classmethod
    def get_missing_fields(cls) -> list[str]:
        """
        누락된 필수 설정값 목록을 반환합니다.
        """
        missing = []
        if not cls.ACCESS_KEY_ID:
            missing.append("AWS_ACCESS_KEY_ID")
        if not cls.SECRET_ACCESS_KEY:
            missing.append("AWS_SECRET_ACCESS_KEY")
        if not cls.REGION:
            missing.append("AWS_REGION")
        if not cls.BUCKET_NAME:
            missing.append("S3_BUCKET_NAME")
        return missing


# 전역 설정 인스턴스
config = AWSConfig()

