"""
메인 애플리케이션 파일
"""
from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession
import os
from dotenv import load_dotenv
from .database import get_db, engine
from .auth.models import Base
from .auth.router import router as auth
from .users.router import router as users
from .admin.router import router as admin
from .admin import models as admin_models
from .announcements.router import router as announcements

# .env 파일에서 환경 변수 로드
load_dotenv()

# FastAPI 앱 생성
app = FastAPI(
    docs_url="/api/docs",
    redoc_url="/api/redoc",
    servers=[
        {"url": "http://127.0.0.1:8000", "description": "Local development server"},
    ]
)

origins = [
    "*"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
async def startup():
    """
    애플리케이션 시작 시 데이터베이스 테이블을 생성합니다.
    """
    try:
        async with engine.begin() as conn:
            await conn.run_sync(Base.metadata.create_all)
    except Exception as e:
        print(f"데이터베이스 연결 실패: {e}")

# 라우터 포함
app.include_router(auth, prefix="/api/auth", tags=["auth"])
app.include_router(users, prefix="/api/users", tags=["users"])
app.include_router(admin, prefix="/api/admin", tags=["admin"])
app.include_router(announcements, prefix="/api/announcements", tags=["announcements"])

@app.get("/api")
def read_root():
    """
    루트 엔드포인트
    """
    return {"Hello": "World"}

@app.get("/api/test-db")
async def test_db(db: AsyncSession = Depends(get_db)):
    """
    데이터베이스 연결을 테스트합니다.
    """
    try:
        result = await db.execute(text("SELECT NOW()"))
        time = result.fetchone()[0]
        return {"message": "데이터베이스 연결 성공", "time": str(time)}
    except Exception as e:
        return {"error": str(e)}
