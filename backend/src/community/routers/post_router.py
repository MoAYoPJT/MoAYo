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
from ...aws.s3_service import upload_post_attachment
from ..schemas import (
    PostCreate, PostUpdate, PostResponse, PostListResponse, SimpleMessage
)
from ..services.post_service import (
    create_post, get_post, get_posts_paginated, update_post, delete_post, add_attachments_to_post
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

    # 게시글 먼저 생성 (첨부파일 없이)
    post_response = await create_post(db, current_user.id, post_data, None)
    post_id = post_response.id

    # 파일 유효성 검사 및 업로드
    attachments_data = []
    for file in attachments:
        # 이미지 파일만 허용
        if not file.content_type or not file.content_type.startswith('image/'):
            from fastapi import HTTPException
            raise HTTPException(status_code=400, detail=f"이미지 파일만 업로드 가능합니다: {file.filename}")

        # 파일 크기 제한 (100MB) - UploadFile의 size 속성은 신뢰할 수 없으므로 실제 파일 크기를 확인
        file.file.seek(0, 2)  # 파일 끝으로 이동
        file_size = file.file.tell()
        file.file.seek(0)  # 다시 시작으로 이동

        if file_size > 100 * 1024 * 1024:
            from fastapi import HTTPException
            raise HTTPException(status_code=400, detail=f"파일 크기가 너무 큽니다 (최대 100MB): {file.filename}")

        # S3 업로드 (post_id를 prefix로 사용)
        try:
            file_url = await upload_post_attachment(
                file_obj=file.file,
                prefix_id=post_id,  # post_id를 prefix로 사용
                filename=file.filename,
                content_type=file.content_type
            )

            attachments_data.append({
                'file_url': file_url,
                'filename': file.filename,
                'file_type': 'image',
                'content_type': file.content_type,
                'file_size': file_size
            })
        except Exception as e:
            logger.error(f"파일 업로드 실패: {file.filename} - {str(e)}")
            from fastapi import HTTPException
            raise HTTPException(status_code=500, detail=f"파일 업로드 실패: {file.filename}")

    # 첨부파일을 게시글에 추가
    if attachments_data:
        await add_attachments_to_post(db, post_id, attachments_data)
        # 첨부파일이 추가되었으므로 응답을 다시 조회하여 최신 상태 반영
        post_response = await get_post(db, post_id, current_user.id)

    return post_response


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


@router.patch("/posts/{post_id}", status_code=status.HTTP_200_OK, response_model=PostResponse)
async def update_post_endpoint(
    post_id: int,
    topic_id: int = Form(None, description="주제 ID (변경 시)"),
    title: str = Form(None, min_length=1, max_length=200, description="제목"),
    content: str = Form(None, min_length=1, description="내용"),
    announcement_id: int = Form(None, description="연결할 공지사항 ID (None으로 설정하면 연결 해제)"),
    attachments: List[UploadFile] = File([], description="새 첨부 파일들 (기존 첨부파일을 대체)"),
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
    - `attachments` (List[UploadFile], optional): 새 첨부 파일들 (기존 첨부파일을 대체).

    **Returns**:
    - `PostResponse`: 수정된 게시글 정보.

    **Raises**:
    - `HTTPException` (404): 해당 ID의 게시글을 찾을 수 없는 경우.
    - `HTTPException` (403): 게시글 작성자가 아닌 경우.
    - `HTTPException` (401): 인증 토큰이 없거나 유효하지 않은 경우.
    - `HTTPException` (400): 파일 유효성 검사 실패 시.
    """
    logger.info(f"게시글 수정 API 호출: post_id={post_id}, user_id={current_user.id}, attachments_count={len(attachments)}")

    # 새 파일 유효성 검사 및 업로드
    attachments_to_add = []
    for file in attachments:
        # 이미지 파일만 허용
        if not file.content_type or not file.content_type.startswith('image/'):
            from fastapi import HTTPException
            raise HTTPException(status_code=400, detail=f"이미지 파일만 업로드 가능합니다: {file.filename}")

        # 파일 크기 제한 (5MB)
        file.file.seek(0, 2)
        file_size = file.file.tell()
        file.file.seek(0)

        if file_size > 5 * 1024 * 1024:
            from fastapi import HTTPException
            raise HTTPException(status_code=400, detail=f"파일 크기가 너무 큽니다 (최대 5MB): {file.filename}")

        # S3 업로드
        try:
            file_url = await upload_post_attachment(
                file_obj=file.file,
                prefix_id=post_id,
                filename=file.filename,
                content_type=file.content_type
            )

            attachments_to_add.append({
                'file_url': file_url,
                'filename': file.filename,
                'file_type': 'image',
                'content_type': file.content_type,
                'file_size': file_size
            })
        except Exception as e:
            logger.error(f"파일 업로드 실패: {file.filename} - {str(e)}")
            from fastapi import HTTPException
            raise HTTPException(status_code=500, detail=f"파일 업로드 실패: {file.filename}")

    # 게시글 데이터 생성
    post_data = PostUpdate(
        topic_id=topic_id,
        title=title,
        content=content,
        announcement_id=announcement_id
    )

    return await update_post(db, post_id, current_user.id, post_data, attachments_to_add)


@router.delete("/posts/{post_id}", status_code=status.HTTP_200_OK, response_model=SimpleMessage)
async def delete_post_endpoint(
    post_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    **역할**: 특정 게시글을 삭제합니다.\n
    **사용처**: 게시글 상세 페이지에서 작성자가 게시글을 삭제할 때 호출됩니다.\n
    **권한**: 게시글 작성자만 (Bearer Token 필요)\n

    **Args**:
    - `post_id` (int): 삭제할 게시글 ID.

    **Returns**:
    - `SimpleMessage`: 삭제 결과 메시지.

    **Raises**:
    - `HTTPException` (404): 해당 ID의 게시글을 찾을 수 없는 경우.
    - `HTTPException` (403): 게시글 작성자가 아닌 경우.
    - `HTTPException` (401): 인증 토큰이 없거나 유효하지 않은 경우.
    """
    logger.info(f"게시글 삭제 API 호출: post_id={post_id}, user_id={current_user.id}")
    return await delete_post(db, post_id, current_user.id)
