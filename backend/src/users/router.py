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
from .service import authenticate_user, get_current_user_info, refresh_access_token, logout_user, update_user_profile, delete_user_account
from .schemas import LoginResponse, RefreshTokenRequest, UserProfileResponse, UserUpdateRequest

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
        logger.exception("사용자 %s 로그인 중 예상치 못한 오류 발생: %s", getattr(user, "email", "-"), str(e))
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




@router.get("/me", status_code=status.HTTP_200_OK, response_model=UserProfileResponse)
async def read_users_me(current_user: User = Depends(get_current_user)):
    """
    현재 로그인된 사용자의 정보를 반환합니다.

    Returns:
        - email: 이메일 주소
        - username: 사용자 이름
        - profile_url: 프로필 이미지 URL (없으면 null)
        - bio: 상태 메시지 (없으면 null)
        - email_opt_in: 이메일 수신 동의 여부
        - location: 지역 정보 (없으면 null)
    """
    try:
        user_info = get_current_user_info(current_user)
        logger.info("사용자 정보 조회 성공: user_id=%d", current_user.id)
        return user_info
    except Exception as e:
        logger.exception("사용자 정보 조회 실패: user_id=%d, error=%s", current_user.id, str(e))
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="사용자 정보를 조회하는 중 오류가 발생했습니다."
        )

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

@router.patch("/me", status_code=status.HTTP_200_OK, response_model=UserProfileResponse)
async def update_me(
    body: UserUpdateRequest,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """
    현재 사용자의 정보를 수정합니다. 허용된 필드만 업데이트합니다.
    """
    try:
        updated = await update_user_profile(db=db, user_id=current_user.id, payload=body)
        logger.info("사용자 정보 업데이트 성공: user_id=%d, updated_keys=%s", current_user.id, [k for k, v in body.model_dump().items() if v is not None])
        return updated
    except ValueError:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    except Exception as e:
        logger.exception("사용자 정보 업데이트 실패: user_id=%s, error=%s", current_user.id, str(e))
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="사용자 정보 업데이트 중 오류가 발생했습니다.")


class SimpleMessage(BaseModel):
    message: str


@router.delete("/me", response_model=SimpleMessage, status_code=status.HTTP_200_OK)
async def delete_me(
    current_user: User = Depends(get_current_user),
    token: str = Depends(oauth2_scheme),
    db: AsyncSession = Depends(get_db),
):
    """
    계정 삭제: 인증된 사용자의 계정을 삭제합니다.
    실제 삭제를 수행하고 관련 토큰을 무효화합니다.
    """
    try:
        await delete_user_account(db=db, user_id=current_user.id, access_token=token)
        logger.info("DELETE /me 성공: user_id=%d", current_user.id)
        return {"message": "계정이 삭제되었습니다."}
    except ValueError:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    except Exception as e:
        logger.exception("계정 삭제 실패: user_id=%s, error=%s", current_user.id, str(e))
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="계정 삭제 중 오류가 발생했습니다.")
