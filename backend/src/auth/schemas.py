"""
Pydantic 스키마
"""
from datetime import datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict, EmailStr, Field
from fastapi import UploadFile

class UserBase(BaseModel):
    """
    사용자 기본 스키마
    """
    username: str
    email: EmailStr

class UserCreate(UserBase):
    """
    사용자 생성 스키마
    """
    password: str
    confirmPassword: str
    email_opt_in: bool # 모델 필드와 일치하도록 email_opt_in 사용
    bio: Optional[str] = None
    location: str
    profile_image: Optional[UploadFile] = None

class User(UserBase):
    """
    사용자 정보 스키마
    """
    id: int
    is_email_verified: bool
    profile_image_id: Optional[int] = None
    email_opt_in: bool
    role: str
    created_at: datetime
    updated_at: datetime | None = None
    bio: Optional[str] = None
    location: Optional[str] = None
    reliability_score: int = Field(..., ge=0, le=100, description="Reliability score must be between 0 and 100")

    model_config = ConfigDict(from_attributes=True)

class Token(BaseModel):
    """
    토큰 스키마
    """
    access_token: str
    refresh_token: str
    token_type: str = "bearer"

class RefreshTokenRequest(BaseModel):
    """
    리프레시 토큰 요청 스키마
    """
    refresh_token: str


class SendEmailCodeRequest(BaseModel):
    """이메일로 인증 링크를 전송할 때 사용할 요청 스키마"""
    email: EmailStr


class SendEmailCodeResponse(BaseModel):
    """인증 링크 전송 성공 응답"""
    message: str


class ConfirmEmailTokenResponse(BaseModel):
    """이메일 인증 링크 확인 결과"""
    confirmed: bool
    email: str
    message: str


class EmailVerificationStatusResponse(BaseModel):
    """이메일 인증 상태 응답"""
    email: EmailStr
    verified: bool
    message: str

class TokenData(BaseModel):
    """
    토큰 데이터 스키마
    """
    username: Optional[str] = None

class UserLogin(BaseModel):
    """
    사용자 로그인 스키마 (이메일 기반 로그인)
    """
    email: EmailStr
    password: str

class PasswordChangeRequest(BaseModel):
    """
    비밀번호 변경 요청 스키마
    """
    old_password: str
    new_password: str
    confirm_password: str

class SimpleMessage(BaseModel):
    message: str


class PasswordResetRequest(BaseModel):
    """
    비밀번호 재설정 요청 스키마
    """
    email: EmailStr


class PasswordResetResponse(BaseModel):
    """
    비밀번호 재설정 응답
    """
    message: str


class PasswordResetConfirmRequest(BaseModel):
    """
    비밀번호 재설정 확인 요청
    """
    new_password: str
    confirm_password: str


class PasswordResetStatusResponse(BaseModel):
    """
    비밀번호 재설정 상태 응답
    """
    email: EmailStr
    ready: bool
    message: str
