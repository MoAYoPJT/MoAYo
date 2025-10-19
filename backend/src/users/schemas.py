"""
사용자 관련 스키마
"""
from pydantic import BaseModel


class LoginResponse(BaseModel):
    """
    로그인 응답 스키마
    """
    access_token: str
    refresh_token: str
    username: str
    region: str

class RefreshTokenRequest(BaseModel):
    """
    리프레시 토큰 요청 스키마
    """
    refresh_token: str
