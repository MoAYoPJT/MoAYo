"""
인증 관련 서비스
"""
from datetime import datetime, timedelta, timezone
import jwt
from sqlalchemy import select, or_
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Optional

from .config import SECRET_KEY, ALGORITHM, ACCESS_TOKEN_EXPIRE_MINUTES
from .models import User as DBUser
from .schemas import UserCreate
from .utils import get_password_hash
from .exceptions import DuplicateUsernameException, DuplicateEmailException, PasswordNotMatchException


def create_access_token(data: dict, expires_delta: Optional[timedelta] = None):
    """
    액세스 토큰을 생성합니다.

    :param data: 토큰에 담을 데이터
    :param expires_delta: 토큰 만료 시간
    :return: 생성된 액세스 토큰
    """
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.now(timezone.utc) + expires_delta
    else:
        expire = datetime.now(timezone.utc) + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt

async def create_user(db: AsyncSession, user: UserCreate) -> DBUser:
    """
    새로운 사용자를 생성하고 데이터베이스에 저장합니다.

    :param db: 데이터베이스 세션
    :param user: 생성할 사용자 정보
    :return: 생성된 사용자 객체
    """
    # 사용자 이름 또는 이메일이 이미 존재하는지 한 번의 쿼리로 확인합니다.
    existing_user_result = await db.execute(
        select(DBUser).where(or_(DBUser.username == user.username, DBUser.email == user.email))
    )

    existing_user = existing_user_result.scalars().first()
    if existing_user:
        if existing_user.username == user.username:
            raise DuplicateUsernameException()
        if existing_user.email == user.email:
            raise DuplicateEmailException()

    if user.password != user.confirmPassword:
        raise PasswordNotMatchException()

    hashed_password = get_password_hash(user.password)

    db_user = DBUser(
        username=user.username,
        email=user.email,
        password_hash=hashed_password,
        email_opt_in=user.emailAlarm,
        location=user.region,
        role='user'
    )
    db.add(db_user)
    await db.commit()
    await db.refresh(db_user)
    return db_user
