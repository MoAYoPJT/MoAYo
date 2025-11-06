"""
인증 관련 라우터
"""
import logging
from fastapi import APIRouter, Depends, HTTPException, Form, File, UploadFile
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from ..database import get_db
from .models import User as DBUser
from .schemas import UserCreate, User, Token, UserLogin
from .service import create_access_token, create_user, is_username_taken
from fastapi import status, Depends
from ..auth.dependencies import get_current_user
from sqlalchemy.ext.asyncio import AsyncSession
from ..database import get_db
from .schemas import PasswordChangeRequest, SimpleMessage, RefreshTokenRequest
from .service import change_user_password, refresh_access_token

# 로거 설정
logger = logging.getLogger(__name__)

router = APIRouter()

@router.post("/register", response_model=User, status_code=status.HTTP_201_CREATED)
async def register(
    username: str = Form(...),
    email: str = Form(...),
    password: str = Form(...),
    confirmPassword: str = Form(...),
    email_opt_in: bool = Form(True),
    bio: str = Form(None),
    region: str = Form(...),
    profile_image: UploadFile = File(None),
    db: AsyncSession = Depends(get_db)
):
    """
    역할: 새로운 사용자를 시스템에 등록합니다.
    사용처: 사용자가 회원가입을 요청할 때 호출됩니다.
    입력:
    - username: 사용자 이름
    - email: 이메일 주소
    - password: 비밀번호
    - confirmPassword: 비밀번호 확인
    - email_opt_in: 이메일 수신 동의
    - bio: 자기소개 (선택사항)
    - region: 지역
    - profile_image: 프로필 이미지 파일 (선택사항)
    - db (AsyncSession): 데이터베이스 세션 의존성.
    출력:
    - User: 생성된 사용자 정보 (비밀번호 제외).
    """
    logger.info("사용자 등록 요청: %s", email)

    # UserCreate 객체 생성
    user_data = UserCreate(
        username=username,
        email=email,
        password=password,
        confirmPassword=confirmPassword,
        email_opt_in=email_opt_in,
        bio=bio,
        region=region,
        profile_image=profile_image if profile_image else None
    )

    db_user = await create_user(db=db, user=user_data)
    return db_user

@router.get("/username/check", status_code=status.HTTP_200_OK)
async def check_username(username: str, db: AsyncSession = Depends(get_db)):
    """
    사용자 이름이 사용 가능한지 확인합니다.
    - 사용 가능: 200 OK와 함께 `{"available": True}`를 반환합니다.
    - 사용 불가: 200 OK와 함께 `{"available": False}`를 반환합니다.
    """
    try:
        logger.info("사용자 이름 중복 확인 요청: %s", username)
        is_taken = await is_username_taken(db=db, username=username)
        if is_taken:
            return {"available": False}
        return {"available": True}
    except Exception as e:
        logger.error("사용자 이름 중복 확인 실패: %s", e)
        raise HTTPException(status_code=500, detail="서버 오류")


@router.patch("/password", response_model=SimpleMessage, status_code=status.HTTP_200_OK)
async def change_password(
    body: PasswordChangeRequest,
    current_user: DBUser = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """
    현재 로그인된 사용자의 비밀번호를 변경합니다.
    """
    # 간단한 정책 검증
    if body.old_password == body.new_password:
        raise HTTPException(status_code=400, detail="새 비밀번호가 이전 비밀번호와 동일합니다.")
    if " " in body.new_password:
        raise HTTPException(status_code=400, detail="비밀번호에 공백을 사용할 수 없습니다.")

    try:
        await change_user_password(
            db=db,
            user_id=current_user.id,
            old_password=body.old_password,
            new_password=body.new_password,
            confirm_password=body.confirm_password
        )
        logger.info("비밀번호 변경 성공: user_id=%d", current_user.id)
        return {"message": "비밀번호가 변경되었습니다."}
    except Exception as e:
        logger.exception("비밀번호 변경 실패: user_id=%s, error=%s", getattr(current_user, "id", "-"), str(e))
        if isinstance(e, ValueError):
            raise HTTPException(status_code=404, detail="User not found")
        raise


@router.post("/refresh", response_model=Token)
async def refresh_token(request: RefreshTokenRequest, db: AsyncSession = Depends(get_db)):
    """
    리프레시 토큰을 사용하여 새로운 액세스 토큰을 발급합니다.
    """
    try:
        result = await refresh_access_token(db=db, refresh_token_str=request.refresh_token)
        return Token(access_token=result["access_token"], refresh_token=result["refresh_token"])
    except Exception as e:
        logger.exception("토큰 리프레시 중 오류 발생: %s", str(e))
        raise
