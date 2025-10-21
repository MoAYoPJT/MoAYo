"""
인증 관련 라우터
"""
import logging
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from ..database import get_db
from .models import User as DBUser
from .schemas import UserCreate, User, Token, UserLogin
from .service import create_access_token, create_user, is_username_taken
from fastapi import status
from ..auth.dependencies import get_current_user

# 로거 설정
logger = logging.getLogger(__name__)

router = APIRouter()

@router.post("/register", response_model=User, status_code=status.HTTP_201_CREATED)
async def register(user: UserCreate, db: AsyncSession = Depends(get_db)):
    """
    역할: 새로운 사용자를 시스템에 등록합니다.
    사용처: 사용자가 회원가입을 요청할 때 호출됩니다.
    입력:
        - user (UserCreate): 이메일, 비밀번호, 사용자 이름 등 회원가입에 필요한 정보.
        - db (AsyncSession): 데이터베이스 세션 의존성.
    출력:
        - User: 생성된 사용자 정보 (비밀번호 제외).
    """
    logger.info("사용자 등록 요청: %s", user.email)
    db_user = await create_user(db=db, user=user)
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


@router.post("/login", response_model=Token)
async def login(user: UserLogin, db: AsyncSession = Depends(get_db)):
    """
    사용자 로그인을 처리하고 액세스 토큰을 반환합니다.
    """
    result = await db.execute(select(DBUser).where(DBUser.username == user.username))
    db_user = result.scalars().first()
    if not db_user or not verify_password(user.password, db_user.password_hash):
        raise HTTPException(status_code=401, detail="사용자 이름 또는 비밀번호가 잘못되었습니다.")
    access_token = create_access_token(data={"sub": db_user.username})
    return {"access_token": access_token, "token_type": "bearer"}

@router.get("/logout")
async def logout(current_user: DBUser = Depends(get_current_user)):
    """
    사용자 로그아웃을 처리합니다.
    """
    return {"status_code": status.HTTP_200_OK}
