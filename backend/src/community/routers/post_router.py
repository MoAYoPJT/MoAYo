"""
커뮤니티 라우터 - 게시글 관련
"""
import logging
from typing import List, Optional

from fastapi import APIRouter, Depends, status, Query, UploadFile, File, Form
from sqlalchemy.ext.asyncio import AsyncSession

from ...database import get_db
from ...auth.models import User
from ...auth.dependencies import get_optional_user, get_current_user
from ..schemas import (
    PostCreate, PostUpdate, PostResponse, PostListResponse, SimpleMessage,
)
from ..constants import PostSearchType, PostSortType
from ..services.post_service import (
    create_post, get_post, get_posts_paginated, get_my_posts_paginated, update_post, delete_post,
    search_posts
)

# 로거 설정
logger = logging.getLogger(__name__)

router = APIRouter()

# Post Endpoints

@router.post("/posts", status_code=status.HTTP_201_CREATED, response_model=PostResponse)
async def create_post_endpoint(
    topic_id: int = Form(..., description="주제 ID"),
    title: str = Form(..., min_length=1, max_length=200, description="제목"),
    content: str = Form(..., min_length=1, description="내용"),
    attachments: List[UploadFile] = File([], description="첨부 파일들"),
    announcement_id: int = Form(None, description="연결할 공지사항 ID"),
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    **역할**: 새로운 게시글을 생성합니다.\n
    **사용처**: 커뮤니티 게시글 작성 페이지에서 사용자가 게시글을 작성할 때 호출됩니다.\n
    **권한**: 로그인된 사용자 (Bearer Token 필요)\n

    **Args**:
    - `topic_id` (int): 주제 ID.
    - `title` (str): 제목.
    - `content` (str): 내용.
    - `attachments` (List[UploadFile]): 첨부 파일들.
    - `announcement_id` (int, optional): 연결할 공지사항 ID.

    **Returns**:
    - `PostResponse`: 생성된 게시글 정보.

    **Raises**:
    - `HTTPException` (404): 존재하지 않는 주제 ID인 경우.
    - `HTTPException` (401): 인증 토큰이 없거나 유효하지 않은 경우.
    - `HTTPException` (400): 파일 유효성 검사 실패 시.
    """
    logger.info(f"게시글 생성 API 호출: user_id={current_user.id}, attachments_count={len(attachments)}")

    # 게시글 데이터 생성
    post_data = PostCreate(
        topic_id=topic_id,
        title=title,
        content=content,
        announcement_id=announcement_id
    )

    # 게시글 생성 (첨부파일 포함)
    return await create_post(db, current_user.id, post_data, attachments, size_limit=100 * 1024 * 1024)


@router.get("/posts", status_code=status.HTTP_200_OK, response_model=PostListResponse)
async def get_posts(
    page: int = Query(1, ge=1, description="조회할 페이지(1부터)"),
    page_size: int = Query(10, ge=1, le=50, description="페이지 크기"),
    topic_id: int = Query(None, description="주제 ID로 필터링"),
    db: AsyncSession = Depends(get_db),
    current_user: Optional[User] = Depends(get_optional_user)
):
    """
    **역할**: 게시글 목록을 페이지네이션하여 조회합니다.\n
    **사용처**: 커뮤니티 메인 페이지에서 게시글 목록을 표시할 때 사용됩니다.\n
    **권한**: 없음 (공개)\n

    **Args**:
    - `page` (int, optional): 조회할 페이지 번호 (1부터 시작). 기본값은 1입니다.
    - `page_size` (int, optional): 페이지당 반환할 항목의 수. 기본값은 10이며, 최대 50까지 가능합니다.
    - `topic_id` (int, optional): 특정 주제의 게시글만 조회할 때 사용.

    **Returns**:
    - `PostListResponse`: 게시글 목록과 페이지네이션 메타데이터.

    **Raises**:
    - `HTTPException` (422): 파라미터가 유효하지 않은 경우.
    """
    logger.info(f"게시글 목록 조회 API 호출: page={page}, page_size={page_size}, topic_id={topic_id}")
    current_user_id = current_user.id if current_user else None
    return await get_posts_paginated(db, page, page_size, topic_id, current_user_id)


@router.get("/posts/my", status_code=status.HTTP_200_OK, response_model=PostListResponse)
async def get_my_posts(
    page: int = Query(1, ge=1, description="조회할 페이지(1부터)"),
    page_size: int = Query(10, ge=1, le=50, description="페이지 크기"),
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    **역할**: 현재 사용자의 게시글 목록을 페이지네이션하여 조회합니다.\n
    **사용처**: 마이페이지에서 사용자가 작성한 게시글 목록을 표시할 때 사용됩니다.\n
    **권한**: 로그인된 사용자 (Bearer Token 필요)\n

    **Args**:
    - `page` (int, optional): 조회할 페이지 번호 (1부터 시작). 기본값은 1입니다.
    - `page_size` (int, optional): 페이지당 반환할 항목의 수. 기본값은 10이며, 최대 50까지 가능합니다.

    **Returns**:
    - `PostListResponse`: 사용자의 게시글 목록과 페이지네이션 메타데이터.

    **Raises**:
    - `HTTPException` (422): 파라미터가 유효하지 않은 경우.
    - `HTTPException` (401): 인증 토큰이 없거나 유효하지 않은 경우.
    """
    logger.info(f"내 게시글 목록 조회 API 호출: user_id={current_user.id}, page={page}, page_size={page_size}")
    return await get_my_posts_paginated(db, current_user.id, page, page_size)


@router.get("/posts/search", status_code=status.HTTP_200_OK, response_model=PostListResponse)
async def search_posts_endpoint(
    find: str = Query("", min_length=0, max_length=100, description="검색어(빈값 허용)"),
    page: int = Query(1, ge=1),
    page_size: int = Query(10, ge=1, le=50),
    topic_id: int | None = Query(None, description="특정 토픽 내 검색 시 지정"),
    sort_by: PostSortType = Query(PostSortType.RECENT, description="정렬: recent|views|likes|comments"),
    search_type: PostSearchType = Query(PostSearchType.TITLE_AND_CONTENT, description="검색 타입: title|content|title_content"),
    db: AsyncSession = Depends(get_db),
):
    """
    **역할**: 게시글 검색 (전체/토픽별)\n
    **정렬**: recent(최신순) | views(조회수순) | likes(좋아요순) | comments(댓글수순)
    """
    return await search_posts(
        db=db,
        find=find,
        page=page,
        page_size=page_size,
        topic_id=topic_id,
        sort_by=sort_by,
        search_type=search_type,
    )


@router.patch("/posts/{post_id}", status_code=status.HTTP_200_OK, response_model=PostResponse)
async def update_post_endpoint(
    post_id: int,
    topic_id: int = Form(None, description="주제 ID (변경 시)"),
    title: str = Form(None, min_length=1, max_length=200, description="제목"),
    content: str = Form(None, min_length=1, description="내용"),
    announcement_id: int = Form(None, description="연결할 공지사항 ID (None으로 설정하면 연결 해제)"),
    insert_files: Optional[List[UploadFile]] = File(None, description="추가할 첨부 파일들"),
    delete_files: Optional[List[int]] = Form(None, description="삭제할 첨부파일 ID 목록"),
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    **역할**: 특정 게시글을 수정합니다.\n
    **사용처**: 게시글 수정 페이지에서 사용자가 게시글을 수정할 때 호출됩니다.\n
    **권한**: 게시글 작성자만 (Bearer Token 필요)\n

    **Args**:
    - `post_id` (int): 수정할 게시글 ID.
    - `topic_id` (int, optional): 주제 ID (변경 시).
    - `title` (str, optional): 제목.
    - `content` (str, optional): 내용.
    - `announcement_id` (int, optional): 연결할 공지사항 ID (None으로 설정하면 연결 해제).
    - `insert_files` (List[UploadFile], optional): 추가할 첨부 파일들.
    - `delete_files` (List[int], optional): 삭제할 첨부파일 ID 목록.

    **Returns**:
    - `PostResponse`: 수정된 게시글 정보.

    **Raises**:
    - `HTTPException` (404): 해당 ID의 게시글을 찾을 수 없는 경우.
    - `HTTPException` (403): 게시글 작성자가 아닌 경우.
    - `HTTPException` (401): 인증 토큰이 없거나 유효하지 않은 경우.
    - `HTTPException` (400): 파일 유효성 검사 실패 시.
    """
    logger.info(f"게시글 수정 API 호출: post_id={post_id}, user_id={current_user.id}, insert_files_count={len(insert_files) if insert_files else 0}, delete_files_count={len(delete_files) if delete_files else 0}")

    # 게시글 데이터 생성
    post_data = PostUpdate(
        topic_id=topic_id,
        title=title,
        content=content,
        announcement_id=announcement_id
    )

    return await update_post(db, post_id, current_user.id, post_data, insert_files, delete_files, size_limit=100 * 1024 * 1024)


@router.delete("/posts/{post_id}", status_code=status.HTTP_200_OK, response_model=SimpleMessage)
async def delete_post_endpoint(
    post_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    **역할**: 특정 게시글을 삭제합니다.\n
    **사용처**: 게시글 상세 페이지에서 작성자 또는 관리자가 게시글을 삭제할 때 호출됩니다.\n
    **권한**: 게시글 작성자 또는 관리자 (Bearer Token 필요)\n

    **Args**:
    - `post_id` (int): 삭제할 게시글 ID.

    **Returns**:
    - `SimpleMessage`: 삭제 결과 메시지.

    **Raises**:
    - `HTTPException` (404): 해당 ID의 게시글을 찾을 수 없는 경우.
    - `HTTPException` (403): 게시글 작성자도 관리자도 아닌 경우.
    - `HTTPException` (401): 인증 토큰이 없거나 유효하지 않은 경우.
    """
    logger.info(f"게시글 삭제 API 호출: post_id={post_id}, user_id={current_user.id}, role={current_user.role}")
    is_admin = current_user.role == "admin"
    return await delete_post(db, post_id, current_user.id, is_admin=is_admin)


@router.get("/posts/{post_id}", status_code=status.HTTP_200_OK, response_model=PostResponse)
async def get_post_endpoint(
    post_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: Optional[User] = Depends(get_optional_user)
):
    """
    **역할**: 특정 게시글을 조회합니다. (조회수가 증가합니다)\n
    **사용처**: 게시글 상세 페이지에서 게시글 내용을 표시할 때 사용됩니다.\n
    **권한**: 없음 (공개)\n

    **Args**:
    - `post_id` (int): 조회할 게시글 ID.

    **Returns**:
    - `PostResponse`: 게시글 상세 정보.

    **Raises**:
    - `HTTPException` (404): 해당 ID의 게시글을 찾을 수 없는 경우.
    """
    logger.info(f"게시글 조회 API 호출: post_id={post_id}")
    current_user_id = current_user.id if current_user else None
    return await get_post(db, post_id, current_user_id)
