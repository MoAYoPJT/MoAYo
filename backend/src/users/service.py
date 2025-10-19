"""
사용자 관련 서비스 로직
"""
import logging
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, or_
from ..auth.schemas import User, UserLogin, Token
from ..auth.models import User as DBUser
from ..auth.service import create_access_token, create_refresh_token, save_refresh_token, validate_refresh_token, revoke_refresh_token
from ..auth.utils import verify_password
from .exceptions import InvalidCredentialsException, EmailNotVerifiedException
from .schemas import LoginResponse, RefreshTokenRequest

# 로거 설정
logger = logging.getLogger(__name__)

async def authenticate_user(user: UserLogin, db: AsyncSession) -> LoginResponse:
    """
    사용자 인증을 처리하고 액세스 토큰을 반환합니다.
    """
    logger.info("로그인 요청: %s", user.username)

    try:
        # 사용자 이름 또는 이메일로 사용자 찾기
        result = await db.execute(
            select(DBUser).where(
                or_(
                    DBUser.username == user.username,
                    DBUser.email == user.username
                )
            )
        )
        db_user = result.scalars().first()

        # 사용자가 없거나 비밀번호가 틀린 경우
        if not db_user or not verify_password(user.password, db_user.password_hash):
            logger.warning("로그인 실패: %s", user.username)
            raise InvalidCredentialsException()

        # 이메일 인증이 필요한 경우
        # if not db_user.is_email_verified:
        #     logger.warning("이메일 인증되지 않은 사용자 로그인 시도: %s", user.username)
        #     raise EmailNotVerifiedException()

        # 액세스 토큰 및 리프레시 토큰 생성
        access_token = create_access_token(data={"sub": db_user.username})
        refresh_token = create_refresh_token()

        # 리프레시 토큰을 데이터베이스에 저장
        await save_refresh_token(db=db, user_id=db_user.id, refresh_token=refresh_token)

        logger.info("로그인 성공: %s", db_user.username)

        return LoginResponse(access_token=access_token, refresh_token=refresh_token, username=db_user.username, region=db_user.location)
    except Exception as e:
        logger.exception("Unexpected error during authentication for user %s: %s", user.username, str(e))
        raise

def get_current_user_info(current_user: User) -> User:
    """
    현재 로그인된 사용자의 정보를 반환합니다.
    """
    try:
        return current_user
    except Exception as e:
        logger.exception("Unexpected error retrieving user info for user %s: %s", current_user.username, str(e))
        raise

async def refresh_access_token(refresh_token_str: str, db: AsyncSession) -> Token:
    """
    리프레시 토큰을 사용하여 새로운 액세스 토큰을 발급합니다.
    """
    logger.info("토큰 리프레시 요청")

    try:
        # 리프레시 토큰 유효성 검사
        user = await validate_refresh_token(db=db, refresh_token=refresh_token_str)
        if not user:
            logger.warning("유효하지 않은 리프레시 토큰")
            raise InvalidCredentialsException()

        # 새로운 액세스 토큰 및 리프레시 토큰 생성
        new_access_token = create_access_token(data={"sub": user.username})
        new_refresh_token = create_refresh_token()

        # 새로운 리프레시 토큰을 데이터베이스에 저장
        await save_refresh_token(db=db, user_id=user.id, refresh_token=new_refresh_token)

        logger.info("토큰 리프레시 성공: %s", user.username)

        return Token(access_token=new_access_token, refresh_token=new_refresh_token)
    except Exception as e:
        logger.exception("Unexpected error during token refresh: %s", str(e))
        raise
