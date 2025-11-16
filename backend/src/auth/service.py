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
from .constants import DEFAULT_RELIABILITY_SCORE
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
    - HTTPException(403): 이메일이 인증되지 않았을 때 발생합니다.
    """
    logger.info("사용자 생성 시작: username=%s, email=%s", user.username, user.email)

    # 0. 이메일 인증 여부 확인 (회원가입 전 필수)
    email_verified = await is_email_verified(user.email)
    if not email_verified:
        logger.warning("인증되지 않은 이메일로 회원가입 시도: %s", user.email)
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="이메일 인증이 필요합니다.")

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
    if not user.location or not user.location.strip():
        logger.warning("지역(location)이 입력되지 않음: username=%s", user.username)
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="지역을 선택해주세요.")

    region_result = await db.execute(
        select(RegionCode).where(RegionCode.region_name == user.location)
    )
    if not region_result.scalars().first():
        logger.warning("유효하지 않은 지역 이름으로 사용자 생성 시도: %s", user.location)
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=f"'{user.location}'은(는) 유효한 지역이 아닙니다.")

    # 2.6. 신뢰도 기본값 지정
    reliability_score = DEFAULT_RELIABILITY_SCORE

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
        is_email_verified=True,  # 이미 인증된 이메일이므로 True로 설정
        role='user',
        reliability_score=reliability_score
    )
    # 5. 데이터베이스에 저장
    db.add(db_user)
    await db.commit()
    await db.refresh(db_user)

    # 5.5 회원가입 완료 후 인증된 이메일 키 삭제
    await mark_email_verification_used(user.email)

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
            # 프로필 이미지 업로드는 선택사항이므로 계속 진행
            # 하지만 로그에 기록하여 모니터링 가능하게 함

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


def _generate_verification_token() -> str:
    """인증용 UUID 토큰을 생성합니다."""
    return str(uuid4())


async def send_email_verification_code(db: AsyncSession, email: str, base_url: str) -> None:
    """
    인증 토큰을 생성하여 Redis에 저장하고 인증 링크를 이메일로 전송합니다.

    사용자는 이메일 내 버튼을 클릭하여 인증을 완료합니다.

    이메일 전송에 실패하면 HTTPException(500)을 발생시킵니다.

    :param db: 데이터베이스 세션
    :param email: 수신 이메일 주소
    :param base_url: 인증 링크 기본 URL (요청 헤더로부터 자동 추출)
    """
    token = _generate_verification_token()

    # 인증 토큰을 Redis에 저장 (확인 안 됨 상태)
    # 형식: email_verif_token:{token} -> {email}
    if not redis_client:
        logger.error("REDIS_URL이 설정되어 있지 않아 인증 토큰을 저장할 수 없습니다.")
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="인증 서비스 준비가 되어있지 않습니다.")

    # 이전 인증 상태 제거 (새로운 인증 세션 시작)
    verified_email_key = f"verified_email:{email}"
    try:
        await redis_client.delete(verified_email_key)
        logger.info("이전 인증 상태 제거: %s", email)
    except Exception as e:
        logger.exception("이전 인증 상태 제거 실패: %s", str(e))

    redis_token_key = f"email_verif_token:{token}"
    try:
        await redis_client.set(redis_token_key, email, ex=VERIFICATION_CODE_EXPIRE_MINUTES * 60)
    except Exception as e:
        logger.exception("Redis에 인증 토큰 저장 실패: %s", str(e))
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="인증 서비스 오류")

    # 이메일 내용 구성 (인증 링크 포함)
    confirmation_url = f"{base_url}/api/auth/email/confirm/{token}"
    subject = "[서비스] 이메일 인증 완료하기"

    # HTML 형식의 이메일 본문 (주황색 버튼 포함)
    html_body = f"""
    <html>
        <body style="font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; line-height: 1.6; color: #333;">
            <div style="max-width: 600px; margin: 0 auto; padding: 20px;">
                <!-- Header -->
                <div style="text-align: center; padding-bottom: 30px; border-bottom: 2px solid #f0f0f0;">
                    <h1 style="color: #333; margin: 0; font-size: 28px;">이메일 인증</h1>
                </div>

                <!-- Main Content -->
                <div style="padding: 30px 0;">
                    <p style="font-size: 16px; margin-bottom: 10px;">안녕하세요!</p>
                    <p style="font-size: 16px; margin-bottom: 30px;">
                        회원가입을 완료하기 위해 아래 버튼을 클릭해주세요.
                    </p>

                    <!-- Button -->
                    <div style="text-align: center; margin: 40px 0;">
                        <a href="{confirmation_url}" style="
                            display: inline-block;
                            background-color: #FF8C00;
                            color: white;
                            padding: 16px 40px;
                            text-decoration: none;
                            border-radius: 8px;
                            font-size: 18px;
                            font-weight: bold;
                            transition: background-color 0.3s ease;
                            box-shadow: 0 4px 6px rgba(255, 140, 0, 0.3);
                        " onmouseover="this.style.backgroundColor='#E67E00'" onmouseout="this.style.backgroundColor='#FF8C00'">
                            인증 완료하기
                        </a>
                    </div>

                    <!-- Link -->
                    <p style="font-size: 14px; color: #666; margin: 30px 0;">
                        버튼이 작동하지 않으면 아래 링크를 복사하여 주소창에 붙여넣으세요:
                    </p>
                    <p style="font-size: 12px; color: #0066cc; word-break: break-all; background-color: #f5f5f5; padding: 15px; border-radius: 5px; margin-bottom: 30px;">
                        {confirmation_url}
                    </p>

                    <!-- Info -->
                    <div style="background-color: #fff3e0; border-left: 4px solid #FF8C00; padding: 15px; margin: 30px 0; border-radius: 4px;">
                        <p style="font-size: 14px; margin: 0; color: #333;">
                            <strong>⏰ 유효 기간:</strong> 이 링크는 <strong>{VERIFICATION_CODE_EXPIRE_MINUTES}분</strong>간 유효합니다.
                        </p>
                        <p style="font-size: 14px; margin: 10px 0 0 0; color: #333;">
                            <strong>🔒 보안:</strong> 이 링크를 다른 사람과 공유하지 마세요.
                        </p>
                    </div>
                </div>

                <!-- Footer -->
                <div style="padding-top: 30px; border-top: 2px solid #f0f0f0; text-align: center; color: #999; font-size: 12px;">
                    <p style="margin: 10px 0;">이 메일은 자동 발송되었습니다. 회신하지 않으셔도 됩니다.</p>
                    <p style="margin: 5px 0;">© 2025 서비스. 모든 권리 보유.</p>
                </div>
            </div>
        </body>
    </html>
    """

    if not SMTP_HOST or not SMTP_USER or not SMTP_PASSWORD:
        logger.warning("SMTP 설정이 되어있지 않습니다. 이메일 전송을 스킵합니다. email=%s token=%s", email, token)
        return

    msg = EmailMessage()
    msg.set_content("이메일 클라이언트가 HTML을 지원하지 않습니다. 위 링크를 방문해주세요.")
    msg.add_alternative(html_body, subtype='html')
    msg["Subject"] = subject
    msg["From"] = FROM_EMAIL or SMTP_USER
    msg["To"] = email

    try:
        context = ssl.create_default_context()
        with smtplib.SMTP(SMTP_HOST, SMTP_PORT, timeout=10) as server:
            server.starttls(context=context)
            server.login(SMTP_USER, SMTP_PASSWORD)
            server.send_message(msg)
        logger.info("인증 이메일 전송 완료: %s (token: %s)", email, token)
    except Exception as e:
        logger.exception("이메일 전송 실패: %s", str(e))
        # 토큰은 Redis에 저장되었으므로, 전송 실패 시에는 호출자가 재시도 가능
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="이메일 전송에 실패했습니다.")


async def confirm_email_token(token: str) -> str:
    """
    이메일 인증 토큰을 확인하고 인증을 완료합니다.

    토큰이 유효하면 Redis에 인증 완료 표시를 합니다.
    그 후 SSE를 통해 프론트엔드에 알림이 갑니다.

    :param token: 인증 토큰 (UUID)
    :return: 인증된 이메일 주소
    :raises HTTPException(400): 토큰이 없거나 만료된 경우
    :raises HTTPException(500): Redis 오류
    """
    if not redis_client:
        logger.error("REDIS_URL이 설정되어 있지 않아 토큰을 검증할 수 없습니다.")
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="인증 서비스 준비가 되어있습니다.")

    redis_token_key = f"email_verif_token:{token}"
    try:
        email = await redis_client.get(redis_token_key)
    except Exception as e:
        logger.exception("Redis에서 인증 토큰 조회 실패: %s", str(e))
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="인증 서비스 오류")

    if not email:
        # 토큰 없음 또는 만료된 경우
        logger.warning("유효하지 않거나 만료된 토큰: %s", token)
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="유효하지 않거나 만료된 인증 링크입니다.")

    # 인증 토큰 삭제
    try:
        await redis_client.delete(redis_token_key)
    except Exception:
        logger.exception("Redis에서 인증 토큰 삭제 중 오류 발생: token=%s", token)

    # 인증된 이메일을 별도 Redis 키에 저장 (회원가입 시 검증용)
    verified_email_key = f"verified_email:{email}"
    try:
        await redis_client.set(verified_email_key, "1", ex=VERIFICATION_CODE_EXPIRE_MINUTES * 60)
    except Exception as e:
        logger.exception("인증된 이메일 저장 실패: %s", str(e))
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="인증 서비스 오류")

    logger.info("이메일 인증 완료: %s", email)
    return email


async def verify_email_code(db: AsyncSession, email: str, code: str) -> bool:
    """
    [deprecated] 이전 코드 기반 인증 방식. 이제 사용되지 않음.
    버튼 클릭 기반 인증으로 변경됨 (confirm_email_token 사용).
    """
    raise HTTPException(status_code=status.HTTP_410_GONE, detail="이 엔드포인트는 더 이상 사용되지 않습니다. 이메일의 인증 링크를 클릭해주세요.")


async def is_email_verified(email: str) -> bool:
    """
    이메일이 인증되었는지 확인합니다. (Redis에서 인증된 이메일 키 존재 여부 확인)

    :param email: 확인할 이메일
    :return: 인증되었으면 True, 아니면 False
    """
    if not redis_client:
        logger.error("REDIS_URL이 설정되어 있지 않습니다.")
        return False

    verified_email_key = f"verified_email:{email}"
    try:
        exists = await redis_client.exists(verified_email_key)
        return bool(exists)
    except Exception as e:
        logger.exception("Redis 인증 확인 실패: %s", str(e))
        return False


async def mark_email_verification_used(email: str) -> None:
    """
    회원가입 완료 후 인증된 이메일 키를 삭제합니다.
    (다시 같은 이메일로 가입하려면 다시 인증해야 함)

    :param email: 삭제할 이메일
    """
    if not redis_client:
        return

    verified_email_key = f"verified_email:{email}"
    try:
        await redis_client.delete(verified_email_key)
    except Exception as e:
        logger.exception("인증 이메일 삭제 실패: %s", str(e))


async def email_verification_sse_stream(email: str):
    """
    이메일 인증 완료를 감시하고 SSE 이벤트를 생성합니다.
    (라우터에서 StreamingResponse에 사용)

    :param email: 모니터링할 이메일 주소
    :yields: SSE 형식의 이벤트 데이터
    """
    import asyncio
    import json

    max_wait_time = 300  # 최대 5분 대기
    elapsed = 0
    check_interval = 1  # 1초마다 확인

    try:
        while elapsed < max_wait_time:
            # 이메일이 인증되었는지 확인
            verified = await is_email_verified(email)
            if verified:
                logger.info("SSE: 이메일 인증 완료 감지: %s", email)
                event_data = {
                    "type": "email_verified",
                    "email": email,
                    "message": "이메일 인증이 완료되었습니다."
                }
                # SSE 표준 형식: data: {json}\n\n
                yield f"data: {json.dumps(event_data)}\n\n"
                break

            # 30초마다 하트비트 (연결 유지)
            if elapsed % 30 == 0 and elapsed > 0:
                yield f": heartbeat\n\n"

            await asyncio.sleep(check_interval)
            elapsed += check_interval
        else:
            # 타임아웃
            logger.warning("SSE: 이메일 인증 타임아웃: %s", email)
            timeout_data = {
                "type": "timeout",
                "email": email,
                "message": "인증 대기 시간이 초과되었습니다. 다시 시도해주세요."
            }
            yield f"data: {json.dumps(timeout_data)}\n\n"
    except Exception as e:
        logger.exception("SSE 스트림 오류: %s", str(e))
        error_data = {
            "type": "error",
            "email": email,
            "message": "서버 오류가 발생했습니다."
        }
        yield f"data: {json.dumps(error_data)}\n\n"
    except Exception as e:
        logger.exception("SSE 이벤트 생성 중 오류: %s", str(e))
        error_data = {
            "type": "error",
            "email": email,
            "message": "인증 상태 확인 중 오류가 발생했습니다."
        }
        yield f"data: {json.dumps(error_data)}\n\n"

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


async def send_password_reset_email(db: AsyncSession, email: str, base_url: str) -> None:
    """
    비밀번호 재설정 링크를 이메일로 전송합니다.
    """
    result = await db.execute(select(DBUser).where(DBUser.email == email))
    db_user = result.scalars().first()
    if not db_user:
        logger.warning("비밀번호 재설정 요청 - 사용자 없음: %s", email)
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="사용자를 찾을 수 없습니다.")

    token = _generate_verification_token()

    if not redis_client:
        logger.error("REDIS_URL이 설정되어 있지 않아 재설정 토큰을 저장할 수 없습니다.")
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="서비스 준비가 되어있지 않습니다.")

    redis_token_key = f"password_reset_token:{token}"
    try:
        await redis_client.set(redis_token_key, email, ex=VERIFICATION_CODE_EXPIRE_MINUTES * 60)
    except Exception as e:
        logger.exception("Redis에 재설정 토큰 저장 실패: %s", str(e))
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="서비스 오류")

    reset_url = f"{base_url}/api/auth/password/reset/{token}"
    subject = "[서비스] 비밀번호 재설정 안내"

    html_body = f"""
    <html>
        <body style="font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; line-height: 1.6; color: #333;">
            <div style="max-width: 600px; margin: 0 auto; padding: 20px;">
                <div style="text-align: center; padding-bottom: 30px; border-bottom: 2px solid #f0f0f0;">
                    <h1 style="color: #333; margin: 0; font-size: 28px;">비밀번호 재설정</h1>
                </div>

                <div style="padding: 30px 0;">
                    <p style="font-size: 16px; margin-bottom: 10px;">안녕하세요!</p>
                    <p style="font-size: 16px; margin-bottom: 30px;">
                        비밀번호를 재설정하기 위해 아래 버튼을 클릭해주세요.
                    </p>

                    <div style="text-align: center; margin: 40px 0;">
                        <a href="{reset_url}" style="
                            display: inline-block;
                            background-color: #FF8C00;
                            color: white;
                            padding: 16px 40px;
                            text-decoration: none;
                            border-radius: 8px;
                            font-size: 18px;
                            font-weight: bold;
                            transition: background-color 0.3s ease;
                            box-shadow: 0 4px 6px rgba(255, 140, 0, 0.3);
                        " onmouseover="this.style.backgroundColor='#E67E00'" onmouseout="this.style.backgroundColor='#FF8C00'">
                            비밀번호 재설정하기
                        </a>
                    </div>

                    <p style="font-size: 14px; color: #666; margin: 30px 0;">
                        버튼이 작동하지 않으면 아래 링크를 복사하여 주소창에 붙여넣으세요:
                    </p>
                    <p style="font-size: 12px; color: #0066cc; word-break: break-all; background-color: #f5f5f5; padding: 15px; border-radius: 5px; margin-bottom: 30px;">
                        {reset_url}
                    </p>

                    <div style="background-color: #fff3e0; border-left: 4px solid #FF8C00; padding: 15px; margin: 30px 0; border-radius: 4px;">
                        <p style="font-size: 14px; margin: 0; color: #333;">
                            <strong>⏰ 유효 기간:</strong> 이 링크는 <strong>{VERIFICATION_CODE_EXPIRE_MINUTES}분</strong>간 유효합니다.
                        </p>
                        <p style="font-size: 14px; margin: 10px 0 0 0; color: #333;">
                            <strong>🔒 보안:</strong> 이 링크를 다른 사람과 공유하지 마세요.
                        </p>
                        <p style="font-size: 14px; margin: 10px 0 0 0; color: #333;">
                            <strong>❓ 요청하지 않으셨나요?</strong> 이 메일을 무시하세요.
                        </p>
                    </div>
                </div>

                <div style="padding-top: 30px; border-top: 2px solid #f0f0f0; text-align: center; color: #999; font-size: 12px;">
                    <p style="margin: 10px 0;">이 메일은 자동 발송되었습니다. 회신하지 않으셔도 됩니다.</p>
                    <p style="margin: 5px 0;">© 2025 서비스. 모든 권리 보유.</p>
                </div>
            </div>
        </body>
    </html>
    """

    if not SMTP_HOST or not SMTP_USER or not SMTP_PASSWORD:
        logger.warning("SMTP 설정이 되어있지 않습니다. 이메일 전송을 스킵합니다. email=%s token=%s", email, token)
        return

    msg = EmailMessage()
    msg.set_content("이메일 클라이언트가 HTML을 지원하지 않습니다. 위 링크를 방문해주세요.")
    msg.add_alternative(html_body, subtype='html')
    msg["Subject"] = subject
    msg["From"] = FROM_EMAIL or SMTP_USER
    msg["To"] = email

    try:
        context = ssl.create_default_context()
        with smtplib.SMTP(SMTP_HOST, SMTP_PORT, timeout=10) as server:
            server.starttls(context=context)
            server.login(SMTP_USER, SMTP_PASSWORD)
            server.send_message(msg)
        logger.info("비밀번호 재설정 이메일 전송 완료: %s (token: %s)", email, token)
    except Exception as e:
        logger.exception("이메일 전송 실패: %s", str(e))
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="이메일 전송에 실패했습니다.")


async def verify_password_reset_token(token: str) -> str:
    """
    비밀번호 재설정 토큰을 검증합니다.
    """
    if not redis_client:
        logger.error("REDIS_URL이 설정되어 있지 않아 토큰을 검증할 수 없습니다.")
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="서비스 준비가 되어있지 않습니다.")

    redis_token_key = f"password_reset_token:{token}"
    try:
        email = await redis_client.get(redis_token_key)
    except Exception as e:
        logger.exception("Redis에서 재설정 토큰 조회 실패: %s", str(e))
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="서비스 오류")

    if not email:
        logger.warning("유효하지 않거나 만료된 토큰: %s", token)
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="유효하지 않거나 만료된 비밀번호 재설정 링크입니다.")

    reset_ready_key = f"password_reset_ready:{email}"
    try:
        await redis_client.set(reset_ready_key, "1", ex=VERIFICATION_CODE_EXPIRE_MINUTES * 60)
        await redis_client.delete(redis_token_key)
    except Exception as e:
        logger.exception("Redis 작업 실패: %s", str(e))
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="서비스 오류")

    logger.info("비밀번호 재설정 토큰 검증 완료: %s", email)
    return email


async def is_password_reset_ready(email: str) -> bool:
    """
    비밀번호 재설정 준비 상태를 확인합니다.
    """
    if not redis_client:
        logger.error("REDIS_URL이 설정되어 있지 않습니다.")
        return False

    reset_ready_key = f"password_reset_ready:{email}"
    try:
        exists = await redis_client.exists(reset_ready_key)
        return bool(exists)
    except Exception as e:
        logger.exception("Redis 확인 실패: %s", str(e))
        return False


async def reset_user_password(db: AsyncSession, email: str, new_password: str, confirm_password: str) -> None:
    """
    사용자 비밀번호를 재설정합니다.
    """
    if new_password != confirm_password:
        logger.warning("비밀번호 불일치: email=%s", email)
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="비밀번호가 일치하지 않습니다.")

    if not redis_client:
        logger.error("REDIS_URL이 설정되어 있지 않습니다.")
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="서비스 오류")

    ready = await is_password_reset_ready(email)
    if not ready:
        logger.warning("비밀번호 재설정 준비 상태 없음: email=%s", email)
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="비밀번호 재설정이 준비되지 않았습니다.")

    try:
        result = await db.execute(select(DBUser).where(DBUser.email == email))
        db_user = result.scalars().first()
        if not db_user:
            logger.warning("비밀번호 재설정 - 사용자 없음: %s", email)
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="사용자를 찾을 수 없습니다.")

        if verify_password(new_password, db_user.password_hash):
            logger.warning("새 비밀번호가 이전 비밀번호와 동일: email=%s", email)
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="새 비밀번호가 이전 비밀번호와 동일합니다.")

        db_user.password_hash = get_password_hash(new_password)
        await revoke_refresh_token(db, db_user.id)
        await db.commit()

        reset_ready_key = f"password_reset_ready:{email}"
        await redis_client.delete(reset_ready_key)

        logger.info("비밀번호 재설정 완료: %s", email)
    except HTTPException:
        raise
    except Exception as e:
        logger.exception("비밀번호 재설정 중 오류: %s", str(e))
        await db.rollback()
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="비밀번호 재설정에 실패했습니다.")


async def password_reset_sse_stream(email: str):
    """
    비밀번호 재설정 완료를 감시하고 SSE 이벤트를 생성합니다.
    """
    import asyncio
    import json

    max_wait_time = 300
    elapsed = 0
    check_interval = 1

    try:
        while elapsed < max_wait_time:
            ready = await is_password_reset_ready(email)
            if ready:
                logger.info("SSE: 비밀번호 재설정 준비 완료: %s", email)
                event_data = {
                    "type": "password_reset_ready",
                    "email": email,
                    "message": "비밀번호 재설정이 준비되었습니다."
                }
                yield f"data: {json.dumps(event_data)}\n\n"
                break

            if elapsed % 30 == 0:
                heartbeat_data = {
                    "type": "heartbeat",
                    "timestamp": now_utc().isoformat()
                }
                yield f"data: {json.dumps(heartbeat_data)}\n\n"

            await asyncio.sleep(check_interval)
            elapsed += check_interval

        if elapsed >= max_wait_time:
            logger.warning("비밀번호 재설정 SSE 타임아웃: %s", email)
            timeout_data = {
                "type": "timeout",
                "message": "비밀번호 재설정 대기 시간 초과"
            }
            yield f"data: {json.dumps(timeout_data)}\n\n"

    except Exception as e:
        logger.exception("SSE 스트림 오류: %s", str(e))
        error_data = {
            "type": "error",
            "message": "오류 발생"
        }
        yield f"data: {json.dumps(error_data)}\n\n"

