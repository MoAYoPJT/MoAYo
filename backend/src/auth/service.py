"""
인증 관련 서비스
"""
import logging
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

# 로거 설정
logger = logging.getLogger(__name__)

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
    역할: 사용자 생성 요청을 처리하고 데이터베이스에 저장합니다.
    사용처: '/register' 엔드포인트에서 호출되어 실제 사용자 생성 로직을 수행합니다.
    입력:
        - db (AsyncSession): 데이터베이스 세션.
        - user (UserCreate): 생성할 사용자의 정보.
    출력:
        - DBUser: 데이터베이스에 저장된 새로운 사용자 객체.
    예외:
        - PasswordNotMatchException: 비밀번호와 확인용 비밀번호가 일치하지 않을 때 발생합니다.
        - DuplicateUsernameException: 사용자 이름이 이미 존재할 때 발생합니다.
        - DuplicateEmailException: 이메일이 이미 존재할 때 발생합니다.
    """
    logger.info("사용자 생성 시작: username=%s, email=%s", user.username, user.email)
    # 1. 비밀번호 일치 여부 확인
    if user.password != user.confirmPassword:
        logger.warning("비밀번호 불일치: username=%s", user.username)
        raise PasswordNotMatchException()

    # 2. 사용자 이름 또는 이메일 중복 확인 (단일 쿼리)
    logger.debug("기존 사용자 확인 중: username=%s, email=%s", user.username, user.email)
    # 사용자 이름 또는 이메일이 이미 존재하는지 한 번의 쿼리로 확인합니다.
    existing_user_result = await db.execute(
        select(DBUser).where(or_(DBUser.username == user.username, DBUser.email == user.email))
    )
    existing_user = existing_user_result.scalars().first()
    if existing_user:
        if existing_user.username == user.username:
            logger.warning("사용자 이름 중복: %s", user.username)
            raise DuplicateUsernameException()
        if existing_user.email == user.email:
            logger.warning("이메일 중복: %s", user.email)
            raise DuplicateEmailException()

    # 3. 비밀번호 해싱
    hashed_password = get_password_hash(user.password)

    # 4. 데이터베이스 모델 객체 생성
    db_user = DBUser(
        username=user.username,
        email=user.email,
        password_hash=hashed_password,
        email_opt_in=user.emailAlarm,
        bio=user.bio,
        location=user.region,
        role='user'
    )
    # 5. 데이터베이스에 저장
    db.add(db_user)
    await db.commit()
    await db.refresh(db_user)
    logger.info("사용자 생성 완료: user_id=%d, username=%s", db_user.id, db_user.username)
    return db_user

async def is_username_taken(db: AsyncSession, username: str) -> bool:
    """
    주어진 사용자 이름이 이미 데이터베이스에 존재하는지 확인합니다.

    :param db: 데이터베이스 세션
    :param username: 확인할 사용자 이름
    :return: 사용자 이름이 존재하면 True, 그렇지 않으면 False
    """
    result = await db.execute(select(DBUser).where(DBUser.username == username))
    user = result.scalars().first()
    if user:
        return True
    return False
