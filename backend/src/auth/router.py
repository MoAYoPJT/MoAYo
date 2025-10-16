"""
인증 관련 라우터
"""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from ..database import get_db
from .models import User as DBUser
from .schemas import UserCreate, User, Token, UserLogin
from .utils import verify_password
from .service import create_access_token, create_user
from fastapi import status
from ..auth.dependencies import get_current_user

router = APIRouter()

@router.post("/register", response_model=User, status_code=status.HTTP_201_CREATED)
async def register(user: UserCreate, db: AsyncSession = Depends(get_db)):
    """
    새로운 사용자를 등록합니다.
    """
    db_user = await create_user(db=db, user=user)
    return db_user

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
