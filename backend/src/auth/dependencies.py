"""
인증 관련 의존성
"""
from datetime import datetime, timedelta, timezone
from typing import Optional
import jwt
from jwt.exceptions import InvalidTokenError
from fastapi import HTTPException, Depends
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from ..database import get_db
from .models import User as DBUser
from .service import is_token_blacklisted
from .config import SECRET_KEY, ALGORITHM

# OAuth2 비밀번호 베어러 스키마
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="auth/login")

async def get_current_user(token: str = Depends(oauth2_scheme), db: AsyncSession = Depends(get_db)):
    """
    현재 로그인된 사용자를 반환합니다.

    :param token: 액세스 토큰
    :param db: 데이터베이스 세션
    :return: 현재 로그인된 사용자
    """
    credentials_exception = HTTPException(
        status_code=401,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        identity: str = payload.get("sub")
        jti: str = payload.get("jti")
        if identity is None or jti is None:
            raise credentials_exception

        if await is_token_blacklisted(db, jti):
            raise credentials_exception
    except InvalidTokenError:
        raise credentials_exception
    # 'sub' now contains user's email (not username) — match by email
    result = await db.execute(select(DBUser).where(DBUser.email == identity))
    user = result.scalars().first()
    if user is None:
        raise credentials_exception
    return user

async def get_current_active_user(current_user: DBUser = Depends(get_current_user)):
    """
    현재 활성화된 사용자를 반환합니다.

    :param current_user: 현재 로그인된 사용자
    :return: 현재 활성화된 사용자
    """
    if not current_user.is_email_verified:
        raise HTTPException(status_code=400, detail="Inactive user")
    return current_user
