"""
사용자 관련 라우터
"""
import logging
from fastapi import APIRouter, Depends, HTTPException, status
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

@router.get("/me", response_model=User)
async def read_users_me(current_user: User = Depends(get_current_user)):
    """
    현재 로그인된 사용자의 정보를 반환합니다.
    """
    try:
        return get_current_user_info(current_user)
    except Exception as e:
        logger.exception("사용자 %s 정보 조회 중 예상치 못한 오류 발생: %s", current_user.username, str(e))
        raise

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
    현재 사용자의 정보를 수정합니다. (미구현 — 추후 구현 예정)
    """
    logger.info("사용자 정보 수정 요청(미구현): user_id=%s, payload_keys=%s", current_user.id, list(payload.keys()) if isinstance(payload, dict) else None)
    # TODO: implement actual update logic
    return {"message": "사용자 정보 수정은 아직 구현되지 않았습니다."}


@router.patch("/password", status_code=status.HTTP_200_OK)
async def change_password(
    payload: dict,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """
    현재 사용자의 비밀번호를 변경합니다. (미구현 — 추후 구현 예정)
    """
    logger.info("비밀번호 변경 요청(미구현): user_id=%s, payload_keys=%s", current_user.id, list(payload.keys()) if isinstance(payload, dict) else None)
    # TODO: implement password change logic
    return {"message": "비밀번호 변경은 아직 구현되지 않았습니다."}


@router.delete("/me", status_code=status.HTTP_200_OK)
async def delete_me(
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """
    현재 사용자의 계정을 삭제합니다. (미구현 — 추후 구현 예정)
    """
    logger.info("계정 삭제 요청(미구현): user_id=%s", current_user.id)
    # TODO: implement account deletion logic
    return {"message": "계정 탈퇴는 아직 구현되지 않았습니다."}
