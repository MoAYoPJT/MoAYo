"""
사용자 관련 라우터
"""
import logging
from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel, Field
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
        logger.exception("사용자 %s 로그인 중 예상치 못한 오류 발생: %s", user.username, str(e))
        raise

@router.post("/refresh", response_model=Token)
async def refresh_token(request: RefreshTokenRequest, db: AsyncSession = Depends(get_db)):
    """
    리프레시 토큰을 사용하여 새로운 액세스 토큰을 발급합니다.
    """
    try:
        return await refresh_access_token(request.refresh_token, db)
    except Exception as e:
        logger.exception("토큰 리프레시 중 예상치 못한 오류 발생: %s", str(e))
        raise

@router.get("/me")
async def read_users_me(current_user: User = Depends(get_current_user)):
    """
    현재 로그인된 사용자의 정보를 반환합니다. (Mock 응답)
    """
    # 임시(Mock) 데이터 반환 — 프론트 개발용
    mock_user = {
        "email": "dummykim@example.com",
        "username": "김더미",
        "profile_url": None,
        "bio": "상태 메시지 더미 데이터입니다.",
        "email_opt_in": True,
        "location": None,
    }
    logger.info("Mock GET /me 반환: user_id=%s", getattr(current_user, "id", "anonymous"))
    return mock_user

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


# 미구현 API들

@router.patch("/me", status_code=status.HTTP_200_OK)
async def update_me(
    payload: dict,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """
    현재 사용자의 정보를 수정합니다. (Mock 동작 — 실제 저장은 하지 않음)
    전달된 필드만 덮어쓴 모의 사용자 객체를 반환합니다.
    """
    # 기본 mock 데이터
    mock_user = {
        "email": "dummykim@example.com",
        "username": "김더미",
        "profile_url": None,
        "bio": "상태 메시지 더미 데이터입니다.",
        "email_opt_in": True,
        "location": None,
    }

    # payload로 전달된 값만 덮어쓰기 (검증은 생략)
    if isinstance(payload, dict):
        mock_user.update(payload)

    logger.info(
        "Mock PATCH /me: user_id=%s, updated_keys=%s",
        getattr(current_user, "id", "anonymous"),
        list(payload.keys()) if isinstance(payload, dict) else None,
    )

    return mock_user


class PasswordChangeRequest(BaseModel):
    old_password: str = Field(min_length=8)
    new_password: str = Field(min_length=8)

class SimpleMessage(BaseModel):
    message: str

@router.patch("/password", response_model=SimpleMessage, status_code=status.HTTP_200_OK)
async def change_password(
    body: PasswordChangeRequest,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """
    [MOCK] 비밀번호 변경: 규칙만 검증하고 성공/실패 메시지를 반환합니다.
    실제 비밀번호 저장은 하지 않습니다.
    """
    # 예시 검증(모두 Mock)
    if body.old_password == body.new_password:
        raise HTTPException(status_code=400, detail="새 비밀번호가 이전 비밀번호와 동일합니다.")
    if " " in body.new_password:
        raise HTTPException(status_code=400, detail="비밀번호에 공백을 사용할 수 없습니다.")

    logger.info("Mock PATCH /password: user_id=%s", getattr(current_user, "id", "anonymous"))
    return {"message": "비밀번호가 변경되었습니다. (Mock)"}


@router.delete("/me", response_model=SimpleMessage, status_code=status.HTTP_200_OK)
async def delete_me(
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """
    [MOCK] 계정 삭제: 실제 삭제는 수행하지 않고 성공 메시지만 반환합니다.
    """
    logger.info("Mock DELETE /me: user_id=%s", getattr(current_user, "id", "anonymous"))
    return {"message": "계정이 삭제되었습니다. (Mock)"}
