"""
데이터베이스 설정
"""
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine
from sqlalchemy.orm import sessionmaker
import os
from dotenv import load_dotenv
import asyncio

# .env 파일에서 환경 변수 로드
load_dotenv()

# 데이터베이스 연결 URL
DATABASE_URL = f"postgresql+asyncpg://{os.getenv('POSTGRES_USER')}:{os.getenv('POSTGRES_PASSWORD')}@{os.getenv('POSTGRES_HOST')}:{os.getenv('POSTGRES_PORT')}/{os.getenv('POSTGRES_NAME')}"

# 비동기 데이터베이스 엔진 생성
engine = create_async_engine(DATABASE_URL, echo=True)
# 비동기 세션 생성
async_session = sessionmaker(bind=engine, class_=AsyncSession, expire_on_commit=False)

async def get_db():
    """
    데이터베이스 세션을 반환하는 의존성
    """
    async with async_session() as session:
        try:
            yield session
        finally:
            await session.close()
