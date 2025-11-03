"""
S3 클라이언트 모듈
동기 및 비동기 S3 클라이언트를 제공합니다.
"""
import boto3
from botocore.config import Config
from typing import Optional
from .config import config


def get_s3_client():
    """
    동기 S3 클라이언트를 생성합니다.
    일반적인 파일 업로드/다운로드에 사용됩니다.
    
    Returns:
        boto3.client: S3 클라이언트 인스턴스
    """
    if not config.validate():
        missing = config.get_missing_fields()
        raise ValueError(
            f"AWS 설정이 완료되지 않았습니다. 다음 환경 변수를 설정해주세요: {', '.join(missing)}"
        )
    
    return boto3.client(
        's3',
        aws_access_key_id=config.ACCESS_KEY_ID,
        aws_secret_access_key=config.SECRET_ACCESS_KEY,
        region_name=config.REGION,
        config=Config(
            signature_version='s3v4',
            retries={'max_attempts': 3, 'mode': 'standard'}
        )
    )


def get_s3_client_async():
    """
    비동기 S3 클라이언트를 생성합니다.
    FastAPI 비동기 엔드포인트에서 사용됩니다.
    
    Returns:
        aioboto3.Session.client: 비동기 S3 클라이언트 컨텍스트 매니저
        (이미 비동기 컨텍스트 매니저이므로 async with로 직접 사용 가능)
    """
    try:
        import aioboto3
    except ImportError:
        raise ImportError(
            "aioboto3가 설치되지 않았습니다. 'pip install aioboto3'를 실행해주세요."
        )
    
    if not config.validate():
        missing = config.get_missing_fields()
        raise ValueError(
            f"AWS 설정이 완료되지 않았습니다. 다음 환경 변수를 설정해주세요: {', '.join(missing)}"
        )
    
    session = aioboto3.Session()
    # session.client()는 이미 비동기 컨텍스트 매니저를 반환하므로 async def 불필요
    return session.client(
        's3',
        aws_access_key_id=config.ACCESS_KEY_ID,
        aws_secret_access_key=config.SECRET_ACCESS_KEY,
        region_name=config.REGION,
        config=Config(
            signature_version='s3v4',
            retries={'max_attempts': 3, 'mode': 'standard'}
        )
    )


# 전역 클라이언트 캐시 (선택사항)
_s3_client: Optional[boto3.client] = None


def get_cached_s3_client():
    """
    캐시된 S3 클라이언트를 반환합니다.
    성능 최적화를 위해 사용합니다.
    
    Returns:
        boto3.client: S3 클라이언트 인스턴스
    """
    global _s3_client
    if _s3_client is None:
        _s3_client = get_s3_client()
    return _s3_client

