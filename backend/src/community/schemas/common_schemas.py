"""
커뮤니티 스키마 - 공통
"""
from pydantic import BaseModel, Field

__all__ = ["SimpleMessage"]


class SimpleMessage(BaseModel):
    """간단한 메시지 응답 스키마"""
    message: str = Field(..., description="응답 메시지")