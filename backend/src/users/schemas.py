"""
사용자 관련 스키마
"""
from pydantic import BaseModel
from pydantic import ConfigDict
from typing import Optional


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


class UserProfileResponse(BaseModel):
    """
    현재 로그인된 사용자의 프로필 응답 스키마
    """
    email: str
    username: str
    profile_url: Optional[str] = None
    bio: Optional[str] = None
    email_opt_in: bool
    location: Optional[str] = None
    role: str

    model_config = ConfigDict(from_attributes=True)


class UserUpdateRequest(BaseModel):
    """
    사용자 정보 수정 요청 스키마
    모든 필드는 선택적이며, 제공된 필드만 업데이트됩니다.
    """
    username: Optional[str] = None
    profile_url: Optional[str] = None
    bio: Optional[str] = None
    email_opt_in: Optional[bool] = None
    location: Optional[str] = None
