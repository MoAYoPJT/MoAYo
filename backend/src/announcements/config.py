from pydantic import BaseSettings

class Settings(BaseSettings):
    # 예: postgres+asyncpg://user:pass@host:5432/dbname
    DATABASE_URL: str

    class Config:
        env_file = ".env"

settings = Settings()  # 모듈 전역 싱글턴
