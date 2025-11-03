"""
사용자 관련 서비스 로직
"""
import logging
from typing import Optional
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, or_
from ..auth.schemas import User, UserLogin, Token
from ..auth.models import User as DBUser
from ..auth.service import create_access_token, create_refresh_token, save_refresh_token, validate_refresh_token, revoke_refresh_token, add_token_to_blacklist
from ..auth.utils import verify_password
from .exceptions import InvalidCredentialsException, EmailNotVerifiedException
from .schemas import LoginResponse, RefreshTokenRequest, UserProfileResponse
from .schemas import UserUpdateRequest, ProfileImageUploadResponse
from .models import Image
from ..aws import upload_profile_image, delete_file, generate_presigned_url, extract_s3_key_from_url

# 로거 설정
logger = logging.getLogger(__name__)

async def authenticate_user(user: UserLogin, db: AsyncSession) -> LoginResponse:
    """
    이메일 기반 사용자 인증을 처리하고 액세스 토큰을 반환합니다.
    """
    logger.info("로그인 요청: %s", user.email)

    try:
        # 이메일로 사용자 찾기
        result = await db.execute(
            select(DBUser).where(DBUser.email == user.email)
        )
        db_user = result.scalars().first()

        # 사용자가 없거나 비밀번호가 틀린 경우
        if not db_user or not verify_password(user.password, db_user.password_hash):
            logger.warning("로그인 실패: %s", user.email)
            raise InvalidCredentialsException()

        # 이메일 인증이 필요한 경우
        # if not db_user.is_email_verified:
        #     logger.warning("이메일 인증되지 않은 사용자 로그인 시도: %s", user.email)
        #     raise EmailNotVerifiedException()

        # 액세스 토큰 및 리프레시 토큰 생성
        access_token = create_access_token(data={"sub": db_user.email})
        refresh_token = create_refresh_token()

        # 리프레시 토큰을 데이터베이스에 저장
        await save_refresh_token(db=db, user_id=db_user.id, refresh_token=refresh_token)

        logger.info("로그인 성공: %s", db_user.username)

        return LoginResponse(access_token=access_token, refresh_token=refresh_token, username=db_user.username, region=db_user.location)
    except Exception as e:
        logger.exception("사용자 %s 인증 중 예상치 못한 오류 발생: %s", user.email, str(e))
        raise

async def get_current_user_info(current_user: User, db: AsyncSession) -> UserProfileResponse:
    """
    현재 로그인된 사용자의 정보를 반환합니다.
    profile_url에 저장된 S3 키를 Presigned URL로 변환하여 반환합니다.

    Returns:
        UserProfileResponse: 사용자 정보
        - email: 이메일 주소
        - username: 사용자 이름
        - profile_url: 프로필 이미지 Presigned URL (없으면 None)
        - bio: 상태 메시지 (없으면 None)
        - email_opt_in: 이메일 수신 동의 여부
        - location: 지역 정보 (없으면 None)
    """
    try:
        # S3 키를 Presigned URL로 변환
        s3_key = getattr(current_user, "profile_url", None)
        profile_url = await get_profile_image_url_with_presigned_async(s3_key)
        
        return UserProfileResponse(
            email=current_user.email,
            username=current_user.username,
            profile_url=profile_url,  # Presigned URL 반환
            bio=current_user.bio,
            email_opt_in=current_user.email_opt_in,
            location=current_user.location,
        )
    except Exception as e:
        logger.exception("사용자 %s 정보 조회 중 예상치 못한 오류 발생: %s", current_user.username, str(e))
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

        # 새로운 액세스 토큰 및 리프레시 토큰 생성 (sub에 이메일 사용)
        new_access_token = create_access_token(data={"sub": user.email})
        new_refresh_token = create_refresh_token()

        # 새로운 리프레시 토큰을 데이터베이스에 저장
        await save_refresh_token(db=db, user_id=user.id, refresh_token=new_refresh_token)

        logger.info("토큰 리프레시 성공: %s", user.email)

        return Token(access_token=new_access_token, refresh_token=new_refresh_token)
    except Exception as e:
        logger.exception("토큰 리프레시 중 예상치 못한 오류 발생: %s", str(e))
        raise

async def logout_user(db: AsyncSession, user_id: int, token: str):
    """
    사용자 로그아웃을 처리합니다.
    리프레시 토큰을 무효화하고 액세스 토큰을 블랙리스트에 추가합니다.
    """
    logger.info("로그아웃 요청: user_id=%d", user_id)
    try:
        # 1. 모든 리프레시 토큰 무효화
        await revoke_refresh_token(db, user_id)
        # 2. 현재 액세스 토큰을 블랙리스트에 추가
        await add_token_to_blacklist(db, token)
        logger.info("로그아웃 성공: user_id=%d", user_id)
    except Exception as e:
        logger.exception("로그아웃 처리 중 예외 발생: user_id=%d, error=%s", user_id, str(e))
        raise


async def delete_user_account(db: AsyncSession, user_id: int, access_token: str):
    """
    사용자 계정 삭제 처리.

    동작:
    - 모든 리프레시 토큰을 무효화
    - 현재 액세스 토큰을 블랙리스트에 추가
    - 사용자 레코드를 삭제
    """
    logger.info("계정 삭제 요청: user_id=%d", user_id)
    try:
        # 1) 무효화(삭제) 가능한 모든 리프레시 토큰 제거
        await revoke_refresh_token(db, user_id)

        # 2) 현재 액세스 토큰 블랙리스트에 추가
        await add_token_to_blacklist(db, access_token)

        # 3) 사용자 삭제
        result = await db.execute(select(DBUser).where(DBUser.id == user_id))
        db_user = result.scalars().first()
        if not db_user:
            logger.warning("삭제 대상 사용자 없음: user_id=%d", user_id)
            raise ValueError("user not found")

        await db.delete(db_user)
        await db.commit()

        logger.info("계정 삭제 성공: user_id=%d", user_id)
        return True
    except Exception:
        try:
            await db.rollback()
        except Exception:
            logger.exception("롤백 실패: user_id=%d", user_id)
        logger.exception("계정 삭제 중 오류 발생: user_id=%d", user_id)
        raise


async def update_user_profile(db: AsyncSession, user_id: int, payload: UserUpdateRequest) -> UserProfileResponse:
    """
    사용자가 보낸 필드만 업데이트하고, 업데이트된 프로필을 반환합니다.

    Note: This performs an in-place update on the DB user instance and commits.
    """
    try:
        result = await db.execute(select(DBUser).where(DBUser.id == user_id))
        db_user = result.scalars().first()
        if not db_user:
            raise ValueError("user not found")

        # 허용된 필드만 업데이트
        if payload.username is not None:
            db_user.username = payload.username
        if payload.profile_url is not None:
            db_user.profile_url = payload.profile_url
        if payload.bio is not None:
            db_user.bio = payload.bio
        if payload.email_opt_in is not None:
            db_user.email_opt_in = payload.email_opt_in
        if payload.location is not None:
            db_user.location = payload.location

        await db.commit()
        await db.refresh(db_user)

        # S3 키를 Presigned URL로 변환
        s3_key = getattr(db_user, "profile_url", None)
        profile_url = await get_profile_image_url_with_presigned_async(s3_key)
        
        return UserProfileResponse(
            email=db_user.email,
            username=db_user.username,
            profile_url=profile_url,  # Presigned URL 반환
            bio=db_user.bio,
            email_opt_in=db_user.email_opt_in,
            location=db_user.location,
        )
    except Exception:
        logger.exception("사용자 프로필 업데이트 중 오류 발생: user_id=%s", user_id)
        raise


async def upload_profile_image_service(
    db: AsyncSession,
    user_id: int,
    file_obj,
    filename: Optional[str] = None,
) -> ProfileImageUploadResponse:
    """
    프로필 사진을 업로드합니다.
    
    동작 흐름:
    1. S3에 파일 업로드 → S3 키 받기
    2. Image 테이블에 S3 키 저장
    3. User.profile_url에 S3 키 저장
    4. Presigned URL 생성하여 반환
    
    Args:
        db: 데이터베이스 세션
        user_id: 사용자 ID
        file_obj: 업로드할 파일 객체
        filename: 파일명 (선택사항)
    
    Returns:
        ProfileImageUploadResponse: 업로드 결과 (presigned URL 포함)
    """
    try:
        # 사용자 존재 확인
        result = await db.execute(select(DBUser).where(DBUser.id == user_id))
        db_user = result.scalars().first()
        if not db_user:
            raise ValueError("user not found")
        
        # 기존 프로필 사진이 있으면 삭제
        if db_user.profile_url:
            old_s3_key = db_user.profile_url  # S3 키가 저장되어 있음
            try:
                # S3에서 기존 이미지 삭제
                await delete_file(old_s3_key)
                logger.info(f"기존 프로필 사진 S3 삭제: {old_s3_key}")
                
                # Image 테이블에서도 삭제
                image_result = await db.execute(
                    select(Image).where(Image.image_path == old_s3_key, Image.user_id == user_id)
                )
                old_image = image_result.scalars().first()
                if old_image:
                    await db.delete(old_image)
            except Exception as e:
                logger.warning(f"기존 프로필 사진 삭제 실패 (계속 진행): {str(e)}")
        
        # 1. S3에 파일 업로드 → S3 키 받기
        s3_url = await upload_profile_image(file_obj, user_id, filename)
        
        # URL에서 S3 키 추출
        s3_key = extract_s3_key_from_url(s3_url) or s3_url.split('/')[-1]  # fallback
        
        # 2. Image 테이블에 S3 키 저장
        new_image = Image(
            user_id=user_id,
            image_path=s3_key,  # S3 키만 저장
            image_url=None,  # presigned URL은 저장하지 않음
        )
        db.add(new_image)
        await db.flush()  # image_id를 얻기 위해 flush
        
        # 3. User.profile_url에 S3 키 저장
        db_user.profile_url = s3_key
        await db.commit()
        await db.refresh(new_image)
        await db.refresh(db_user)
        
        # 4. Presigned URL 생성하여 반환
        presigned_url = await generate_presigned_url(s3_key, expiration=3600)
        
        logger.info(f"프로필 사진 업로드 성공: user_id={user_id}, s3_key={s3_key}")
        
        return ProfileImageUploadResponse(
            message="프로필 사진이 업로드되었습니다.",
            image_url=presigned_url,  # presigned URL 반환
            s3_key=s3_key,
        )
    
    except Exception as e:
        await db.rollback()
        logger.exception(f"프로필 사진 업로드 실패: user_id={user_id} - {str(e)}")
        raise


async def delete_profile_image_service(
    db: AsyncSession,
    user_id: int,
) -> bool:
    """
    프로필 사진을 삭제합니다.
    
    Args:
        db: 데이터베이스 세션
        user_id: 사용자 ID
    
    Returns:
        bool: 삭제 성공 여부
    """
    try:
        result = await db.execute(select(DBUser).where(DBUser.id == user_id))
        db_user = result.scalars().first()
        if not db_user:
            raise ValueError("user not found")
        
        if not db_user.profile_url:
            logger.warning(f"프로필 사진이 없음: user_id={user_id}")
            return False
        
        s3_key = db_user.profile_url
        
        # S3에서 삭제
        try:
            await delete_file(s3_key)
            logger.info(f"프로필 사진 S3 삭제 성공: {s3_key}")
        except Exception as e:
            logger.warning(f"S3 삭제 실패 (DB는 업데이트): {str(e)}")
        
        # Image 테이블에서 삭제
        image_result = await db.execute(
            select(Image).where(Image.image_path == s3_key, Image.user_id == user_id)
        )
        image = image_result.scalars().first()
        if image:
            await db.delete(image)
        
        # User.profile_url 초기화
        db_user.profile_url = None
        await db.commit()
        
        logger.info(f"프로필 사진 삭제 성공: user_id={user_id}")
        return True
    
    except Exception as e:
        await db.rollback()
        logger.exception(f"프로필 사진 삭제 실패: user_id={user_id} - {str(e)}")
        raise


async def get_profile_image_url_with_presigned_async(s3_key: Optional[str]) -> Optional[str]:
    """
    S3 키에서 Presigned URL을 생성합니다. (비동기 버전)
    
    Args:
        s3_key: S3 키 (경로)
    
    Returns:
        str: Presigned URL, s3_key가 None이면 None
    """
    if not s3_key:
        return None
    
    try:
        presigned_url = await generate_presigned_url(s3_key, expiration=3600)
        return presigned_url
    except Exception as e:
        logger.warning(f"Presigned URL 생성 실패: {s3_key} - {str(e)}")
        return None
