"""
메인 애플리케이션 파일
"""

import asyncio
import logging

from fastapi import FastAPI, Depends
from fastapi.security import HTTPBearer
from fastapi.middleware.cors import CORSMiddleware

from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession
from dotenv import load_dotenv

from .auth.service import cleanup_expired_blacklist_tokens
from .database import get_db, engine, async_session
from .db.base import Base
from .auth.router import router as auth
from .users.router import router as users
from .admin.router import router as admin
from .announcements.router import router as announcements
from .bookmark.router import router as bookmark
from .gpu.router import router as gpu

from .keyword.router import router as keyword
from .crawling.router import router as crawling
from .crawling.scheduler import (
    init_scheduler,
    start_scheduler,
    load_schedules_from_json
)
from .crawling import models  # 모델 등록을 위해 import
from .community.router import router as community
from .community import models

# .env 파일에서 환경 변수 로드
load_dotenv()

# 로거 설정
logger = logging.getLogger(__name__)

# FastAPI 앱 생성
app = FastAPI(
    title="모아요 API",
    openapi_url="/api/openapi.json",
    docs_url="/api/docs",
    redoc_url="/api/redoc",
    servers=[
        {"url": "http://127.0.0.1:8000", "description": "Local development server"},
        {"url": "http://192.168.31.237:8000", "description": "test server"},
        {"url": "https://k13s301.p.ssafy.io", "description": "Production server"},
    ]
)



bearer_scheme = HTTPBearer()

origins = [
    "http://localhost",
    "http://localhost:80",
    "http://localhost:3000",
    "http://localhost:5173",
    "http://localhost:8000",
    "http://127.0.0.1",
    "http://127.0.0.1:80",
    "http://127.0.0.1:3000",
    "http://127.0.0.1:5173",
    "http://127.0.0.1:8000",
    "https://k13s301.p.ssafy.io"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


async def periodic_cleanup_task():
    """
    주기적으로 만료된 블랙리스트 토큰을 정리하는 백그라운드 작업.
    """
    while True:
        try:
            async with async_session() as session:
                logger.info("만료된 블랙리스트 토큰 정리 작업 시작...")
                await cleanup_expired_blacklist_tokens(session)
                logger.info("만료된 블랙리스트 토큰 정리 작업 완료.")
        except Exception as e:
            logger.error(f"백그라운드 정리 작업 중 오류 발생: {e}", exc_info=True)
        # 24시간 대기 (86400초)
        await asyncio.sleep(86400)


@app.on_event("startup")
async def startup():
    """
    애플리케이션 시작 시 데이터베이스 테이블을 생성하고 스케줄러를 초기화합니다.
    """
    try:
        async with engine.begin() as conn:
            await conn.run_sync(Base.metadata.create_all)
    except Exception as e:
        logger.error(f"데이터베이스 연결 또는 테이블 생성 실패: {e}", exc_info=True)

    # 백그라운드에서 주기적인 정리 작업 시작
    asyncio.create_task(periodic_cleanup_task())

    # 크롤링 스케줄러 초기화 및 시작
    try:
        init_scheduler()
        load_schedules_from_json()  # JSON 파일에서 스케줄 로드
        start_scheduler()
        logger.info("크롤링 스케줄러 초기화 및 시작 완료")
    except Exception as e:
        logger.error(f"크롤링 스케줄러 초기화 실패: {e}", exc_info=True)


# 라우터 포함
app.include_router(auth, prefix="/api/auth", tags=["auth"])
app.include_router(users, prefix="/api/users", tags=["users"])
app.include_router(admin, prefix="/api/admin", tags=["admin"])
app.include_router(announcements, prefix="/api/announcements", tags=["announcements"])
app.include_router(bookmark, prefix="/api/bookmark", tags=["bookmark"])
app.include_router(gpu, prefix="/api/gpu", tags=["gpu"])
app.include_router(keyword, prefix="/api/notifications", tags=["keywords"])
app.include_router(crawling, prefix="/api/crawling", tags=["crawling"])
app.include_router(community, prefix="/api/community", tags=["community"])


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
