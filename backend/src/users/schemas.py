"""
사용자 관련 스키마
"""
from typing import Optional

from pydantic import BaseModel
from pydantic import ConfigDict


class LoginResponse(BaseModel):
    """
    로그인 응답 스키마
    """
    access_token: str
    refresh_token: str
    id: int
    username: str
    region: Optional[str] = None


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
    experience_level: int
    reliability_score: int

    model_config = ConfigDict(from_attributes=True)


class UserUpdateRequest(BaseModel):
    """
    사용자 정보 수정 요청 스키마
    모든 필드는 선택적이며, 제공된 필드만 업데이트됩니다.
    """
    username: Optional[str] = None
    bio: Optional[str] = None
    email_opt_in: Optional[bool] = None
    location: Optional[str] = None
    # 멀티파트 패턴에서 이미지 파일이 없을 때, 삭제 의사를 표현
    delete_profile_image: Optional[bool] = None


class ProfileImageUploadResponse(BaseModel):
    """
    프로필 사진 업로드 응답 스키마
    """
    message: str
    image_url: str  # presigned URL 반환
    s3_key: str  # S3 키 (디버깅/로깅용, 선택사항)
