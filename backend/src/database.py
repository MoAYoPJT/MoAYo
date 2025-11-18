"""
데이터베이스 설정
"""
import os
import asyncio
import logging
from contextlib import asynccontextmanager

from dotenv import load_dotenv
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.exc import OperationalError

# .env 파일에서 환경 변수 로드
load_dotenv()

# 데이터베이스 연결 URL
DATABASE_URL = f"postgresql+asyncpg://{os.getenv('POSTGRES_USER')}:{os.getenv('POSTGRES_PASSWORD')}@{os.getenv('POSTGRES_HOST')}:{os.getenv('POSTGRES_PORT')}/{os.getenv('POSTGRES_NAME')}"

# 비동기 데이터베이스 엔진 생성
engine = create_async_engine(DATABASE_URL, echo=True)
# 비동기 세션 생성
async_session = sessionmaker(bind=engine, class_=AsyncSession, expire_on_commit=False)

# 로거 설정
logger = logging.getLogger(__name__)

@asynccontextmanager
async def retry_on_failure(retries=5, delay=2):
    """
    데이터베이스 연결 실패 시 재시도하는 컨텍스트 매니저
    """
    attempt = 0
    while attempt < retries:
        try:
            yield
            break
        except OperationalError as e:
            attempt += 1
            logger.warning(f"데이터베이스 연결 실패 (시도 {attempt}/{retries}): {e}")
            await asyncio.sleep(delay)
    else:
        logger.error("데이터베이스 연결에 실패했습니다. 모든 재시도 시도가 실패했습니다.")
        raise

async def get_db():
    """
    데이터베이스 세션을 반환하는 의존성
    """
    async with retry_on_failure():
        async with async_session() as session:
            try:
                yield session
            except Exception:
                # 예외 발생 시 롤백
                await session.rollback()
                raise
            finally:
                # 세션 정리
                await session.close()


@asynccontextmanager
async def get_db_session():
    """
    SSE 스트림 등에서 사용할 수 있는 독립적인 DB 세션 컨텍스트 매니저
    
    사용 예:
        async with get_db_session() as session:
            result = await some_query(session)
    """
    async with retry_on_failure():
        async with async_session() as session:
            try:
                yield session
            except Exception:
                await session.rollback()
                raise
            finally:
                await session.close()
