"""
사용자 관련 라우터
"""
import logging
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from ..database import get_db
from ..auth.schemas import User, UserLogin, Token
from ..auth.dependencies import get_current_user, oauth2_scheme
from ..auth.service import revoke_refresh_token, add_token_to_blacklist
from .service import authenticate_user, get_current_user_info, refresh_access_token, logout_user
from .schemas import LoginResponse, RefreshTokenRequest

# 로거 설정
logger = logging.getLogger(__name__)

router = APIRouter()

@router.post("/login", response_model=LoginResponse)
async def login(user: UserLogin, db: AsyncSession = Depends(get_db)):
    """
    사용자 로그인을 처리하고 액세스 토큰을 반환합니다.
    """
    try:
        return await authenticate_user(user, db)
    except Exception as e:
        logger.exception("Unexpected error during login for user %s: %s", user.username, str(e))
        raise

@router.post("/refresh", response_model=Token)
async def refresh_token(request: RefreshTokenRequest, db: AsyncSession = Depends(get_db)):
    """
    리프레시 토큰을 사용하여 새로운 액세스 토큰을 발급합니다.
    """
    try:
        return await refresh_access_token(request.refresh_token, db)
    except Exception as e:
        logger.exception("Unexpected error during token refresh: %s", str(e))
        raise

@router.get("/me", response_model=User)
async def read_users_me(current_user: User = Depends(get_current_user)):
    """
    현재 로그인된 사용자의 정보를 반환합니다.
    """
    try:
        return get_current_user_info(current_user)
    except Exception as e:
        logger.exception("Unexpected error during user info retrieval for user %s: %s", current_user.username, str(e))
        raise

@router.get("/logout")
async def logout(
    current_user: User = Depends(get_current_user), # User 스키마 사용
    token: str = Depends(oauth2_scheme),
    db: AsyncSession = Depends(get_db)
):
    """
    사용자 로그아웃을 처리하고 토큰을 무효화합니다.
    """
    await logout_user(db, current_user.id, token)
    return {"message": "로그아웃 되었습니다."}
