import logging
import os

from fastapi import Depends, HTTPException
from fastapi.security import APIKeyHeader
from .config import API_KEY

# 로거 설정
logger = logging.getLogger(__name__)


# API Key 설정
api_key_header = APIKeyHeader(name="X-API-Key", auto_error=True)

async def verify_api_key(api_key: str = Depends(api_key_header)):
    """
    API Key를 검증합니다.
    GPU Server만 접근할 수 있도록 합니다.
    GPU Server는 'x-api-key' 헤더에 사전에 공유된 API Key를 포함해야 합니다.

    Args:
        api_key: 요청 헤더의 API Key

    Returns:
        str: 검증된 API Key

    Raises:
        HTTPException: API Key가 유효하지 않을 때 401 에러
    """
    if api_key != API_KEY:
        logger.warning(f"잘못된 API Key 시도: {api_key[:8]}...")
        raise HTTPException(
            status_code=401,
            detail="Invalid API Key",
            headers={"WWW-Authenticate": "ApiKey"},
        )
    logger.info("API Key 검증 성공")
    return api_key
