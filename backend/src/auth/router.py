"""
인증 관련 라우터
"""
import logging

from fastapi import APIRouter, Depends, HTTPException, Form, File, UploadFile, status, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from ..database import get_db
from .models import User as DBUser
from .schemas import (
    UserCreate,
    User,
    Token,
    PasswordChangeRequest,
    SimpleMessage,
    RefreshTokenRequest,
    SendEmailCodeRequest,
    SendEmailCodeResponse,
    VerifyEmailCodeRequest,
    VerifyEmailCodeResponse,
)
from .service import (
    create_user,
    is_username_taken,
    is_email_taken,
    change_user_password,
    refresh_access_token,
    send_email_verification_code,
    verify_email_code,
)
from ..auth.dependencies import get_current_user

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
    **역할**: 새로운 사용자를 시스템에 등록합니다.\n
    **사용처**: 사용자가 회원가입을 요청할 때 호출됩니다.\n
    **권한**: 없음 (인증 불필요)\n

    **Args**:
    - `username` (str): 사용자 이름.
    - `email` (str): 이메일 주소.
    - `password` (str): 비밀번호.
    - `confirmPassword` (str): 비밀번호 확인.
    - `email_opt_in` (bool): 이메일 수신 동의 여부.
    - `bio` (str, optional): 자기소개 (선택 사항).
    - `region` (str): 사용자 지역.
    - `profile_image` (UploadFile, optional): 프로필 이미지 파일 (선택 사항).

    **Returns**:
    - `User`: 생성된 사용자 정보 (비밀번호 제외).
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
    **역할**: 사용자 이름의 중복 여부를 확인합니다.\n
    **사용처**: 회원가입 시 사용자 이름 입력 필드에서 실시간으로 중복 여부를 확인할 때 사용됩니다.\n
    **권한**: 없음 (인증 불필요)\n

    **Args**:
    - `username` (str): 확인할 사용자 이름.

    **Returns**:
    - `dict`: `{"available": True}` (사용 가능) 또는 `{"available": False}` (사용 불가)를 반환합니다.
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


@router.get("/email/check", status_code=status.HTTP_200_OK)
async def check_email(email: str, db: AsyncSession = Depends(get_db)):
    """
    이메일이 사용 가능한지 확인합니다.
    - 사용 가능: 200 OK와 함께 `{"available": True}`를 반환합니다.
    - 사용 불가: 200 OK와 함께 `{"available": False}`를 반환합니다.
    """
    try:
        logger.info("이메일 중복 확인 요청: %s", email)
        is_taken = await is_email_taken(db=db, email=email)
        if is_taken:
            return {"available": False}
        return {"available": True}
    except Exception as e:
        logger.error("이메일 중복 확인 실패: %s", e)
        raise HTTPException(status_code=500, detail="서버 오류")


@router.post("/email/send-code", response_model=SendEmailCodeResponse, status_code=status.HTTP_200_OK)
async def send_email_code(body: SendEmailCodeRequest, db: AsyncSession = Depends(get_db)):
    """이메일로 6자리 인증 코드를 전송합니다. (회원가입/인증용)"""
    try:
        await send_email_verification_code(db=db, email=body.email)
        return SendEmailCodeResponse(message="Verification code sent")
    except HTTPException:
        raise
    except Exception as e:
        logger.exception("인증 코드 전송 중 오류: %s", str(e))
        raise HTTPException(status_code=500, detail="서버 오류")


@router.post("/email/verify", response_model=VerifyEmailCodeResponse, status_code=status.HTTP_200_OK)
async def verify_email_code_endpoint(body: VerifyEmailCodeRequest, db: AsyncSession = Depends(get_db)):
    """이메일에 발송된 코드를 검증합니다."""
    try:
        await verify_email_code(db=db, email=body.email, code=body.code)
        return VerifyEmailCodeResponse(verified=True, message="Email verified")
    except HTTPException:
        raise
    except Exception as e:
        logger.exception("인증 코드 검증 중 오류: %s", str(e))
        raise HTTPException(status_code=500, detail="서버 오류")


@router.patch("/password", response_model=SimpleMessage, status_code=status.HTTP_200_OK)
async def change_password(
    body: PasswordChangeRequest,
    current_user: DBUser = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """
    **역할**: 현재 로그인된 사용자의 비밀번호를 변경합니다.\n
    **사용처**: 사용자가 마이페이지 등에서 비밀번호를 변경할 때 사용됩니다.\n
    **권한**: 로그인된 사용자 (Bearer Token 필요)\n

    **Args**:
    - `body` (PasswordChangeRequest): 비밀번호 변경 요청 데이터.
        - `old_password` (str): 현재 비밀번호.
        - `new_password` (str): 새 비밀번호.
        - `confirm_password` (str): 새 비밀번호 확인.

    **Returns**:
    - `SimpleMessage`: 성공 메시지.

    **Raises**:
    - `HTTPException` (400): 새 비밀번호가 이전 비밀번호와 동일하거나, 공백을 포함하는 경우.
    - `HTTPException` (404): 사용자를 찾을 수 없는 경우.
    - `HTTPException` (500): 서버 오류 발생 시.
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
    **역할**: 리프레시 토큰을 사용하여 새로운 액세스 토큰을 발급합니다.\n
    **사용처**: 액세스 토큰이 만료되었을 때, 사용자 재인증 없이 새로운 액세스 토큰을 얻기 위해 사용됩니다.\n
    **권한**: 없음 (유효한 리프레시 토큰 필요)\n

    **Args**:
    - `request` (RefreshTokenRequest): 리프레시 토큰을 포함하는 요청 바디.
        - `refresh_token` (str): 사용자에게 발급된 리프레시 토큰.

    **Returns**:
    - `Token`: 새로운 액세스 토큰과 리프레시 토큰을 포함하는 응답 객체.

    **Raises**:
    - `HTTPException` (401): 유효하지 않거나 만료된 리프레시 토큰인 경우.
    - `HTTPException` (500): 서버 오류 발생 시.
    """
    try:
        result = await refresh_access_token(db=db, refresh_token_str=request.refresh_token)
        return Token(access_token=result["access_token"], refresh_token=result["refresh_token"])
    except Exception as e:
        logger.exception("토큰 리프레시 중 오류 발생: %s", str(e))
        raise
