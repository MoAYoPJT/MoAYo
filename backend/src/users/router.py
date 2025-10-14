"""
사용자 관련 라우터
"""
from fastapi import APIRouter, Depends
from ..auth.schemas import User
from ..auth.dependencies import get_current_active_user

router = APIRouter()

@router.get("/me", response_model=User)
async def read_users_me(current_user: User = Depends(get_current_active_user)):
    """
    현재 로그인된 사용자의 정보를 반환합니다.
    """
    return current_user
