"""
인증 관련 서비스
"""
import logging
from datetime import datetime, timedelta, timezone
from uuid import uuid4

import jwt
from sqlalchemy import select
from sqlalchemy import select, or_, update, delete
import random
import smtplib
import ssl
from email.message import EmailMessage

from sqlalchemy.engine import CursorResult
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload
from typing import Optional
from fastapi import HTTPException, status

from .config import (
    SECRET_KEY,
    ALGORITHM,
    ACCESS_TOKEN_EXPIRE_MINUTES,
    REFRESH_TOKEN_EXPIRE_DAYS,
    VERIFICATION_CODE_EXPIRE_MINUTES,
    SMTP_HOST,
    SMTP_PORT,
    SMTP_USER,
    SMTP_PASSWORD,
    FROM_EMAIL,
    REDIS_URL,
)
from .models import TokenBlacklist
from .models import User as DBUser, RefreshToken
import redis.asyncio as aioredis
from .schemas import UserCreate
from .utils import get_password_hash, verify_password, now_utc, token_fingerprint
from .exceptions import DuplicateUsernameException, DuplicateEmailException, PasswordNotMatchException
from ..aws.s3_service import upload_profile_image, extract_s3_key_from_url
from ..announcements.models import RegionCode
from ..users.models import Image
from .utils import verify_password, get_password_hash

# 로거 설정
logger = logging.getLogger(__name__)

# Redis: 인증 코드 저장용 클라이언트 (지연 초기화)
redis_client = None
if REDIS_URL:
    try:
        redis_client = aioredis.from_url(REDIS_URL, encoding="utf-8", decode_responses=True)
    except Exception:
        logger.exception("Redis 초기화 실패: %s", REDIS_URL)

def create_access_token(data: dict, expires_delta: Optional[timedelta] = None):
    """
    액세스 토큰을 생성합니다.

    :param data: 토큰에 담을 데이터
    :param expires_delta: 토큰 만료 시간
    :return: 생성된 액세스 토큰
    """
    to_encode = data.copy()
    expire = now_utc() + (expires_delta or timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES))
    to_encode.update({"exp": expire, "jti": str(uuid4())})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt

def create_refresh_token():
    """
    리프레시 토큰을 생성합니다.

    :return: 생성된 리프레시 토큰
    """
    return str(uuid4())

async def save_refresh_token(db: AsyncSession, user_id: int, refresh_token: str) -> None:
    """
    리프레시 토큰 저장 (전체 무효화 후 회전 발급).
    - token_hash: Argon2/bcrypt 해시 (원문 저장 X)
    - fingerprint: 조회용 결정적 식별자(HMAC-SHA256)
    """
    expires_at = now_utc() + timedelta(days=REFRESH_TOKEN_EXPIRE_DAYS)
    token_hash = get_password_hash(refresh_token)
    fingerprint = token_fingerprint(refresh_token)

    # 동일 사용자의 기존 토큰들을 무효화

    await db.execute(
        RefreshToken.__table__.update()
        .where(RefreshToken.user_id == user_id)
        .values(is_revoked=True)
    )

    # 새 토큰 저장
    db_token = RefreshToken(
        user_id=user_id,
        token_hash=token_hash,
        fingerprint=fingerprint,
        is_revoked=False,
        expires_at=expires_at,
    )
    db.add(db_token)
    await db.commit()
    await db.refresh(db_token)

async def validate_refresh_token(db: AsyncSession, refresh_token: str) -> Optional[DBUser]:
    """
    리프레시 토큰의 유효성을 검사합니다.

    :param db: 데이터베이스 세션
    :param refresh_token: 리프레시 토큰
    :return: 유효하면 사용자 객체, 그렇지 않으면 None
    """
    # 1) fingerprint로 후보 1건 조회
    # 2) 만료/폐기 확인
    # 3) verify_password로 최종 일치 확인
    now = now_utc()
    fingerprint = token_fingerprint(refresh_token)

    result = await db.execute(
        select(RefreshToken).where(
            RefreshToken.fingerprint == fingerprint,
            RefreshToken.is_revoked == False,
            RefreshToken.expires_at > now
        )
        .options(selectinload(RefreshToken.user))  # MissingGreenlet 오류 해결용
    )
    db_token = result.scalars().first()
    if not db_token:
        return None

    # 다시 해시하지 말고 반드시 verify 사용
    if not verify_password(refresh_token, db_token.token_hash):
        return None

    return db_token.user


async def refresh_access_token(db: AsyncSession, refresh_token_str: str) -> Optional[dict]:
    """
    리프레시 토큰을 사용하여 새로운 액세스 토큰을 발급합니다.

    반환: dict with access_token and refresh_token
    """
    from ..users.exceptions import InvalidCredentialsException
    logger.info("토큰 리프레시 요청")
    try:
        user = await validate_refresh_token(db=db, refresh_token=refresh_token_str)
        if not user:
            logger.warning("유효하지 않은 리프레시 토큰")
            raise InvalidCredentialsException()

        new_access_token = create_access_token(data={"sub": user.email})
        new_refresh_token = create_refresh_token()

        # DB에 새 리프레시 토큰 저장(이전 토큰은 invalidate 됨 inside save_refresh_token)
        await save_refresh_token(db=db, user_id=user.id, refresh_token=new_refresh_token)

        logger.info("토큰 리프레시 성공: %s", user.email)
        return {"access_token": new_access_token, "refresh_token": new_refresh_token}
    except Exception as e:
        logger.exception("토큰 리프레시 중 예상치 못한 오류 발생: %s", str(e))
        raise

async def revoke_refresh_token(db: AsyncSession, user_id: int) -> None:
    """
    사용자의 모든 리프레시 토큰을 무효화합니다.

    :param db: 데이터베이스 세션
    :param user_id: 사용자 ID
    """
    await db.execute(
        RefreshToken.__table__.update()
        .where(RefreshToken.user_id == user_id)
        .values(is_revoked=True)
    )
    await db.commit()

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

    # 2.5. 지역(location) 유효성 검사
    if user.region:
        region_result = await db.execute(
            select(RegionCode).where(RegionCode.region_name == user.region)
        )
        if not region_result.scalars().first():
            logger.warning("유효하지 않은 지역 이름으로 사용자 생성 시도: %s", user.region)
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=f"'{user.region}'은(는) 유효한 지역이 아닙니다.")


    # 3. 비밀번호 해싱
    hashed_password = get_password_hash(user.password)

    # 4. 데이터베이스 모델 객체 생성
    db_user = DBUser(
        username=user.username,
        email=user.email,
        password_hash=hashed_password,
        email_opt_in=user.email_opt_in,
        bio=user.bio,
        location=user.location,
        role='user'
    )
    # 5. 데이터베이스에 저장
    db.add(db_user)
    await db.commit()
    await db.refresh(db_user)

    # 6. 프로필 이미지 업로드
    if user.profile_image and user.profile_image.filename:
        try:
            uploaded_url = await upload_profile_image(
                file_obj=user.profile_image.file,
                user_id=db_user.id,
                filename=user.profile_image.filename
            )
            s3_key = extract_s3_key_from_url(uploaded_url)

            # Image 테이블에 S3 키 저장
            new_image = Image(
                user_id=db_user.id,
                image_path=None,  # 경로 정보는 저장하지 않음
                image_url=s3_key,  # S3 키를 image_url에 저장 (백엔드가 프록시할 링크)
            )
            db.add(new_image)

            # User.profile_image_id에 새 이미지 ID 저장
            await db.flush()  # image_id를 얻기 위해 flush
            db_user.profile_image_id = new_image.id
            await db.commit()
            await db.refresh(db_user)

        except Exception as e:
            logger.error("프로필 이미지 업로드 실패: user_id=%d, error=%s", db_user.id, str(e))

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

async def is_email_taken(db: AsyncSession, email: str) -> bool:
    """
    주어진 이메일이 이미 데이터베이스에 존재하는지 확인합니다.

    :param db: 데이터베이스 세션
    :param email: 확인할 이메일 주소
    :return: 이메일이 존재하면 True, 그렇지 않으면 False
    """
    result = await db.execute(select(DBUser).where(DBUser.email == email))
    user = result.scalars().first()
    if user:
        return True
    return False


def _generate_verification_code(length: int = 6) -> str:
    """주어진 자리수 길이의 숫자형 인증 코드를 생성합니다."""
    range_start = 10 ** (length - 1)
    range_end = (10 ** length) - 1
    return str(random.randint(range_start, range_end))


async def send_email_verification_code(db: AsyncSession, email: str) -> None:
    """
    인증 코드를 생성하여 Redis에 저장하고 이메일로 전송합니다.

    이메일 전송에 실패하면 HTTPException(500)을 발생시킵니다.
    """
    code = _generate_verification_code(6)

    # 인증 코드를 Redis에 만료 시간과 함께 저장
    if not redis_client:
        logger.error("REDIS_URL이 설정되어 있지 않아 인증 코드를 저장할 수 없습니다.")
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="인증 서비스 준비가 되어있지 않습니다.")

    redis_key = f"email_verif:{email}"
    try:
        await redis_client.set(redis_key, code, ex=VERIFICATION_CODE_EXPIRE_MINUTES * 60)
    except Exception as e:
        logger.exception("Redis에 인증 코드 저장 실패: %s", str(e))
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="인증 서비스 오류")

    # 이메일 내용 구성
    subject = "[서비스] 이메일 인증 코드"
    body = (
        f"안녕하세요. 회원가입을 위한 인증 코드입니다.\n\n"
        f"인증 코드: {code}\n"
        f"해당 코드는 {VERIFICATION_CODE_EXPIRE_MINUTES}분간 유효합니다. 다른 사람과 공유하지 마세요.\n"
    )

    if not SMTP_HOST or not SMTP_USER or not SMTP_PASSWORD:
        logger.warning("SMTP 설정이 되어있지 않습니다. 이메일 전송을 스킵합니다. email=%s code=%s", email, code)
        return

    msg = EmailMessage()
    msg.set_content(body)
    msg["Subject"] = subject
    msg["From"] = FROM_EMAIL or SMTP_USER
    msg["To"] = email

    try:
        context = ssl.create_default_context()
        with smtplib.SMTP(SMTP_HOST, SMTP_PORT, timeout=10) as server:
            server.starttls(context=context)
            server.login(SMTP_USER, SMTP_PASSWORD)
            server.send_message(msg)
        logger.info("인증 이메일 전송 완료: %s", email)
    except Exception as e:
        logger.exception("이메일 전송 실패: %s", str(e))
        # 전송 실패 시 오류를 호출자에게 전달합니다.
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="이메일 전송에 실패했습니다.")


async def verify_email_code(db: AsyncSession, email: str, code: str) -> bool:
    """
    이메일에 대한 인증 코드를 검증합니다. 검증 성공 시 Redis의 코드를 삭제하고,
    해당 이메일로 등록된 사용자가 있으면 `is_email_verified`를 True로 설정합니다.

    유효하지 않거나 만료된 코드인 경우 HTTPException(400)을 발생시킵니다.
    검증 성공 시 True를 반환합니다.
    """
    if not redis_client:
        logger.error("REDIS_URL이 설정되어 있지 않아 인증을 검증할 수 없습니다.")
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="인증 서비스 준비가 되어있습니다.")

    redis_key = f"email_verif:{email}"
    try:
        stored = await redis_client.get(redis_key)
    except Exception as e:
        logger.exception("Redis에서 인증 코드 조회 실패: %s", str(e))
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="인증 서비스 오류")

    if not stored:
        # 없음 또는 만료된 경우
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="유효하지 않거나 만료된 인증 코드입니다.")

    if stored != code:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="유효하지 않은 인증 코드입니다.")

    # delete key to mark used
    try:
        await redis_client.delete(redis_key)
    except Exception:
        logger.exception("Redis에서 인증 코드 삭제 중 오류 발생: %s", email)

    # If a user exists with that email, mark is_email_verified
    user_result = await db.execute(select(DBUser).where(DBUser.email == email))
    db_user = user_result.scalars().first()
    if db_user:
        db_user.is_email_verified = True
        await db.commit()

    logger.info("이메일 인증 성공: %s", email)
    return True

async def add_token_to_blacklist(db: AsyncSession, token: str) -> None:
    """
    액세스 토큰을 블랙리스트에 추가합니다.

    :param db: 데이터베이스 세션
    :param token: 블랙리스트에 추가할 액세스 토큰
    """
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM], options={"verify_exp": False})
        jti = payload.get("jti")
        exp = payload.get("exp")
        if jti and exp:
            expires_at = datetime.fromtimestamp(exp, tz=timezone.utc)
            db_token = TokenBlacklist(jti=jti, expires_at=expires_at)
            db.add(db_token)
            await db.commit()
            logger.info("토큰이 블랙리스트에 추가되었습니다: jti=%s", jti)
    except jwt.InvalidTokenError as e:
        logger.warning("블랙리스트 추가 실패 (유효하지 않은 토큰): %s", e)

async def is_token_blacklisted(db: AsyncSession, jti: str) -> bool:
    """토큰이 블랙리스트에 있는지 확인합니다."""
    result = await db.execute(select(TokenBlacklist).where(TokenBlacklist.jti == jti))
    return result.scalars().first() is not None

async def cleanup_expired_blacklist_tokens(db: AsyncSession) -> int:
    """
    만료된 블랙리스트 토큰을 데이터베이스에서 삭제합니다.

    :param db: 데이터베이스 세션
    :return: 삭제된 토큰의 수
    """
    from sqlalchemy import delete

    now = datetime.now(timezone.utc)
    stmt = delete(TokenBlacklist).where(TokenBlacklist.expires_at < now)
    result = await db.execute(stmt)
    await db.commit()
    deleted_count = result.rowcount # type: ignore
    if deleted_count > 0:
        logger.info("%d개의 만료된 블랙리스트 토큰이 삭제되었습니다.", deleted_count)
    return deleted_count


async def change_user_password(db: AsyncSession, user_id: int, old_password: str, new_password: str, confirm_password: str) -> bool:
    """
    사용자 비밀번호 변경 처리

    동작:
    - 기존 비밀번호 검증
    - 새 비밀번호와 확인 비밀번호 일치 여부 확인
    - 새 비밀번호로 해시 후 저장
    - 모든 리프레시 토큰 무효화(보안상 권장)

    :raises PasswordNotMatchException: 기존 비밀번호가 틀렸거나, 새 비밀번호와 확인 비밀번호가 불일치할 때
    :raises ValueError: 해당 사용자를 찾을 수 없을 때
    """

    # 새 비밀번호와 확인 비밀번호가 일치하는지 확인
    if new_password != confirm_password:
        logger.warning("새 비밀번호 불일치: user_id=%d", user_id)
        raise PasswordNotMatchException()
    try:
        result = await db.execute(select(DBUser).where(DBUser.id == user_id))
        db_user = result.scalars().first()
        if not db_user:
            logger.warning("비밀번호 변경 대상 사용자 없음: user_id=%d", user_id)
            raise ValueError("user not found")

        # 기존 비밀번호 확인
        if not verify_password(old_password, db_user.password_hash):
            logger.warning("비밀번호 불일치: user_id=%d", user_id)

            from .exceptions import PasswordNotMatchException
            raise PasswordNotMatchException()

        # 새 비밀번호 저장
        db_user.password_hash = get_password_hash(new_password)

        # 보안: 기존 리프레시 토큰 무효화
        await revoke_refresh_token(db, user_id)

        await db.commit()
        logger.info("비밀번호 변경 성공: user_id=%d", user_id)
        return True
    except Exception:
        try:
            await db.rollback()
        except Exception:
            logger.exception("비밀번호 변경 중 롤백 실패: user_id=%d", user_id)
        logger.exception("비밀번호 변경 중 오류 발생: user_id=%d", user_id)
        raise
