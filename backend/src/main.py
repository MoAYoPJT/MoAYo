"""
메인 애플리케이션 파일
"""
import asyncio
import logging
from fastapi import FastAPI, Depends, Request, Response
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from fastapi.middleware.cors import CORSMiddleware
from starlette.middleware.base import BaseHTTPMiddleware
from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession
import time
import psutil
import os
from dotenv import load_dotenv
from .metrics import *

from .auth.service import cleanup_expired_blacklist_tokens
from .database import get_db, engine, async_session
from .db.base import Base
from .auth.router import router as auth
from .users.router import router as users
from .admin.router import router as admin
from .admin import models as admin_models
from .announcements.router import router as announcements
from .bookmark.router import router as bookmark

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
    ]
)

bearer_scheme = HTTPBearer()

origins = [
    "*"
]

class MetricsMiddleware(BaseHTTPMiddleware):
    """Middleware to collect request metrics"""

    async def dispatch(self, request: Request, call_next):
        start_time = time.time()

        response = await call_next(request)

        duration = time.time() - start_time

        # Record metrics
        record_request(
            method=request.method,
            endpoint=request.url.path,
            status_code=response.status_code,
            duration=duration
        )

        return response

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.add_middleware(MetricsMiddleware)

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
    애플리케이션 시작 시 데이터베이스 테이블을 생성합니다.
    """
    try:
        async with engine.begin() as conn:
            await conn.run_sync(Base.metadata.create_all)
    except Exception as e:
        logger.error(f"데이터베이스 연결 또는 테이블 생성 실패: {e}", exc_info=True)

    # 백그라운드에서 주기적인 정리 작업 시작
    asyncio.create_task(periodic_cleanup_task())

# 라우터 포함
app.include_router(auth, prefix="/api/auth", tags=["auth"])
app.include_router(users, prefix="/api/users", tags=["users"])
app.include_router(admin, prefix="/api/admin", tags=["admin"])
app.include_router(announcements, prefix="/api/announcements", tags=["announcements"])
app.include_router(bookmark, prefix="/api/notifications", tags=["bookmark"])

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

@app.get("/metrics")
async def metrics():
    """
    Prometheus metrics endpoint
    """
    return Response(generate_latest(), media_type=CONTENT_TYPE_LATEST)

async def system_metrics_task():
    """
    Background task to collect system metrics
    """
    while True:
        try:
            # Update system metrics
            memory_usage = psutil.virtual_memory().used
            cpu_usage = psutil.cpu_percent(interval=1)

            update_system_metrics(memory_usage, cpu_usage)

            logger.debug(f"System metrics updated - Memory: {memory_usage} bytes, CPU: {cpu_usage}%")

        except Exception as e:
            logger.error(f"Error updating system metrics: {e}", exc_info=True)

        # Update every 30 seconds
        await asyncio.sleep(30)
