# 가이드

프로젝트의 일관성을 유지하고 협업을 원활하게 하기 위해 아래의 내용을 숙지해 주시기 바랍니다.

## 목차

## 개요

이 프로젝트는 FastAPI를 기반으로 한 백엔드 API 서버입니다.

## 시작하기

### 요구사항

- Python 3.12 이상
- Poetry (의존성 관리)
- Docker (데이터베이스 구동)

### 설치

1. **저장소 복제:**
    
    ```bash
    git clone <https://github.com/your-repo/backend.git>
    cd backend
    
    ```
    
2. **가상환경 생성 및 의존성 설치:**
    
    `uv`를 사용하여 가상환경을 생성하고 의존성을 설치합니다.
    
    ```bash
    uv venv
    source .venv/bin/activate
    uv pip install -r requirements/dev.txt
    
    ```
    
3. **환경 변수 설정:**
    
    `.env` 파일을 생성하고 아래의 내용을 채워넣습니다.
    
    ```
    DB_USER=your_db_user
    DB_PASSWORD=your_db_password
    DB_HOST=localhost
    DB_PORT=5432
    DB_NAME=your_db_name
    SECRET_KEY=your_secret_key
    ALGORITHM=ALGORITHM_NAME
    ACCESS_TOKEN_EXPIRE_MINUTES=30
    
    ```
    
4. **데이터베이스 실행:**
    
    Docker를 사용하여 PostgreSQL 데이터베이스를 실행합니다.
    
    ```bash
    docker-compose up -d
    
    ```
    
5. **애플리케이션 실행:**
    
    ```bash
    uvicorn src.main:app --reload
    
    ```
    
    이제 `http://127.0.0.1:8000`에서 API 서버가 실행됩니다.
    

## 프로젝트 구조

```
.
├── alembic/              # 데이터베이스 마이그레이션
├── src/                  # 소스 코드
│   ├── auth/             # 인증 관련 모듈
│   ├── users/            # 사용자 관련 모듈
│   ├── posts/            # 게시글 관련 모듈
│   ├── database.py       # 데이터베이스 설정
│   └── main.py           # FastAPI 앱 초기화
├── tests/                # 테스트 코드
├── .gitignore
├── alembic.ini           # Alembic 설정
├── Dockerfile
├── pyproject.toml        # 프로젝트 메타데이터 및 의존성
├── requirements.txt      # 의존성 목록
└── README.md

```

- **`src`**: 모든 소스 코드는 `src` 디렉토리 내에 위치합니다.
- **모듈화**: 기능별로 디렉토리를 분리하여 모듈화합니다. (예: `auth`, `users`)
- 각 모듈은 `router.py`, `service.py`, `schemas.py`, `models.py` 등으로 구성될 수 있습니다.

## 코딩 컨벤션

이 프로젝트는 `.editorconfig` 파일을 사용하여 일관된 코딩 스타일을 유지합니다.
코드 편집기가 `.editorconfig`를 지원하는지 확인하고, 지원하지 않는 경우 플러그인을 설치하여 활성화하는 것을 권장합니다.
    

## API 엔드포인트

- **라우터 분리**: 각 기능별 라우터는 해당 모듈의 `router.py` 파일에 정의합니다.
- **경로**: URL 경로는 복수형 명사를 사용합니다. (예: `/users`, `/posts`)
- **응답 모델**: `response_model`을 사용하여 응답 스키마를 명확하게 정의합니다.
- **의존성 주입**: `Depends`를 사용하여 데이터베이스 세션 등의 의존성을 주입합니다.

## 데이터베이스

- **ORM**: SQLAlchemy를 사용하여 데이터베이스와 상호작용합니다.
- **비동기**: `asyncio`와 `asyncpg`를 사용하여 비동기 방식으로 데이터베이스에 접근합니다.
- **마이그레이션**: `alembic`을 사용하여 데이터베이스 스키마를 관리합니다.
    
    ```bash
    # 마이그레이션 파일 생성
    alembic revision --autogenerate -m "마이그레이션 설명"
    
    # 마이그레이션 적용
    alembic upgrade head
    
    ```
    

## 테스트

- **프레임워크**: `pytest`를 사용하여 테스트 코드를 작성합니다.
- **테스트 파일**: 테스트 코드는 `tests` 디렉토리 내에 위치하며, `test_*.py` 형식의 파일명을 사용합니다.
- **실행**: 아래의 명령어로 테스트를 실행할 수 있습니다.
    
    ```bash
    # 모든 테스트 실행
    pytest
    
    # 특정 파일 테스트 실행 (예: tests/auth/test_auth.py)
    pytest tests/auth/test_auth.py
    
    ```
    

## 모듈 파일 구조

각 기능 모듈은 `src` 디렉토리 내에 자체 디렉토리를 가집니다. (예: `src/posts`). 일관성 있는 구조를 위해 각 모듈은 다음과 같은 파일들을 포함하는 것을 권장합니다. `posts` 모듈을 예시로 각 파일의 역할과 예시 코드를 설명합니다.

### `__init__.py`

- **역할**: 해당 디렉토리가 Python 패키지임을 나타냅니다. 비워 둘 수 있습니다.

### `router.py`

- **역할**: 해당 모듈의 API 엔드포인트(라우트)를 정의합니다. `fastapi.APIRouter`를 사용하여 라우트를 구성하고, `main.py`에서 이를 포함시킵니다.
- **예시 코드 (`src/posts/router.py`):**
    
    ```python
    from fastapi import APIRouter, Depends, HTTPException
    from sqlalchemy.ext.asyncio import AsyncSession
    from .. import database
    from ..auth.dependencies import get_current_active_user
    from . import schemas, service
    
    router = APIRouter(
        prefix="/posts",
        tags=["posts"],
        responses={404: {"description": "Not found"}},
    )
    
    @router.post("/", response_model=schemas.Post)
    async def create_post(
        post: schemas.PostCreate,
        db: AsyncSession = Depends(database.get_db),
        current_user: schemas.User = Depends(get_current_active_user)
    ):
        return await service.create_post(db=db, post=post, user_id=current_user.id)
    
    @router.get("/{post_id}", response_model=schemas.Post)
    async def read_post(post_id: int, db: AsyncSession = Depends(database.get_db)):
        db_post = await service.get_post(db, post_id=post_id)
        if db_post is None:
            raise HTTPException(status_code=404, detail="Post not found")
        return db_post
    
    ```
    

### `service.py`

- **역할**: API의 비즈니스 로직을 처리합니다. 데이터베이스 CRUD(생성, 읽기, 수정, 삭제) 작업과 같이 `router.py`에서 직접 처리하기 복잡한 로직을 함수로 분리합니다.
- **예시 코드 (`src/posts/service.py`):**
    
    ```python
    from sqlalchemy.ext.asyncio import AsyncSession
    from . import models, schemas
    
    async def get_post(db: AsyncSession, post_id: int):
        return await db.get(models.Post, post_id)
    
    async def create_post(db: AsyncSession, post: schemas.PostCreate, user_id: int):
        db_post = models.Post(**post.dict(), owner_id=user_id)
        db.add(db_post)
        await db.commit()
        await db.refresh(db_post)
        return db_post
    
    ```
    

### `schemas.py`

- **역할**: Pydantic 모델을 사용하여 API의 데이터 형태를 정의합니다. 요청(Request) 본문, 응답(Response) 모델, 그리고 데이터 전송 객체(DTO)로 사용됩니다.
- **예시 코드 (`src/posts/schemas.py`):**
    
    ```python
    from pydantic import BaseModel, ConfigDict
    from datetime import datetime
    
    class PostBase(BaseModel):
        title: str
        content: str
    
    class PostCreate(PostBase):
        pass
    
    class Post(PostBase):
        id: int
        owner_id: int
        created_at: datetime
    
        model_config = ConfigDict(from_attributes=True)
    
    ```
    

### `models.py`

- **역할**: SQLAlchemy 모델을 사용하여 데이터베이스 테이블 구조를 정의합니다. ORM(Object-Relational Mapping)을 통해 Python 클래스와 데이터베이스 테이블을 매핑합니다.
- **예시 코드 (`src/posts/models.py`):**
    
    ```python
    from sqlalchemy import Column, Integer, String, ForeignKey, DateTime
    from sqlalchemy.orm import relationship
    from sqlalchemy.sql import func
    from ..database import Base
    
    class Post(Base):
        __tablename__ = "posts"
    
        id = Column(Integer, primary_key=True, index=True)
        title = Column(String, index=True)
        content = Column(String)
        owner_id = Column(Integer, ForeignKey("users.id"))
        created_at = Column(DateTime(timezone=True), server_default=func.now())
    
        owner = relationship("User", back_populates="posts")
    
    ```
    

### `dependencies.py`

- **역할**: FastAPI의 의존성 주입(Dependency Injection) 시스템에 사용될 함수들을 정의합니다. 인증된 사용자 정보 가져오기, 특정 권한 확인 등 반복적으로 사용되는 로직을 모듈화합니다.
- **예시 코드 (`src/posts/dependencies.py`):**
    
    ```python
    from fastapi import Depends, HTTPException
    from sqlalchemy.ext.asyncio import AsyncSession
    from .. import database
    from ..auth.dependencies import get_current_active_user
    from . import service, schemas
    
    async def get_post_owner(post_id: int, db: AsyncSession = Depends(database.get_db), current_user: schemas.User = Depends(get_current_active_user)):
        post = await service.get_post(db, post_id)
        if not post:
            raise HTTPException(status_code=404, detail="Post not found")
        if post.owner_id != current_user.id:
            raise HTTPException(status_code=403, detail="Not enough permissions")
        return post
    
    ```
    

### `config.py`

- **역할**: 해당 모듈에서만 사용되는 설정 값들을 정의합니다. 환경 변수에서 값을 읽어오거나, 고정된 설정 값을 변수로 관리합니다.
- **예시 코드 (`src/posts/config.py`):**
    
    ```python
    import os
    
    POSTS_PER_PAGE = int(os.getenv("POSTS_PER_PAGE", "10"))
    
    ```
    

### `constants.py`

- **역할**: 모듈 내에서 사용되는 상수들을 정의합니다. (예: Enum, 고정 문자열 등)
- **예시 코드 (`src/posts/constants.py`):**
    
    ```python
    from enum import Enum
    
    class PostStatus(str, Enum):
        DRAFT = "draft"
        PUBLISHED = "published"
    
    ```
    

### `exceptions.py`

- **역할**: 해당 모듈과 관련된 커스텀 예외(Exception) 클래스를 정의합니다.
- **예시 코드 (`src/posts/exceptions.py`):**
    
    ```python
    class PostNotFoundException(Exception):
        def __init__(self, post_id: int):
            self.post_id = post_id
            self.message = f"Post with id {post_id} not found"
            super().__init__(self.message)
    
    ```
    

### `utils.py`

- **역할**: 특정 도메인에 종속되지 않는 유틸리티 함수들을 정의합니다. (예: 데이터 포맷팅, 복잡한 계산 등)
- **예시 코드 (`src/posts/utils.py`):**
    
    ```python
    def format_post_content(content: str) -> str:
        # 간단한 마크다운 처리 또는 HTML 이스케이프 등의 로직
        return content.strip()
    
    ```
