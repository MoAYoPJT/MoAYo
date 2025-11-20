"""
S3 서비스 레이어
파일 업로드, 다운로드, 삭제, Presigned URL 생성 등의 기능을 제공합니다.
"""
import logging
import uuid
from pathlib import Path
from typing import BinaryIO, Optional
from urllib.parse import urljoin

import aiofiles

from .config import config
from .s3_client import get_s3_client_async

logger = logging.getLogger(__name__)


def generate_s3_key(folder: str, filename: str, prefix: Optional[str] = None) -> str:
    """
    S3 객체 키(경로)를 생성합니다.
    images/ 폴더를 기본 경로로 사용합니다.

    Args:
        folder: 폴더명 (예: 'profiles', 'announcements')
        filename: 파일명
        prefix: 추가 경로 접두사 (예: user_id, announcement_id)

    Returns:
        str: S3 객체 키 (예: 'images/profiles/123/image.jpg')
    """
    base_path = f"images/{folder}"
    if prefix:
        return f"{base_path}/{prefix}/{filename}"
    return f"{base_path}/{filename}"


async def upload_file(
    file_obj: BinaryIO,
    folder: str,
    filename: Optional[str] = None,
    prefix: Optional[str] = None,
    content_type: Optional[str] = None,
) -> str:
    """
    파일을 S3에 업로드하고 공개 URL을 반환합니다.

    Args:
        file_obj: 업로드할 파일 객체 (BinaryIO)
        folder: S3 폴더 경로 (예: 'profiles', 'announcements')
        filename: 파일명 (없으면 자동 생성)
        prefix: 추가 경로 접두사 (예: user_id, announcement_id)
        content_type: 파일 MIME 타입 (예: 'image/jpeg', 'application/pdf')

    Returns:
        str: 업로드된 파일의 공개 URL

    Raises:
        ValueError: AWS 설정이 올바르지 않거나 업로드 실패 시
    """
    try:
        # 파일명이 없으면 UUID로 생성
        if not filename:
            # 파일 확장자 추출 시도
            ext = Path(getattr(file_obj, 'filename', '')).suffix or ''
            filename = f"{uuid.uuid4()}{ext}"

        # S3 키 생성
        s3_key = generate_s3_key(folder, filename, prefix)

        # 파일 포인터를 시작 위치로 이동
        if hasattr(file_obj, 'seek'):
            file_obj.seek(0)

        # 비동기 S3 클라이언트로 업로드
        async with get_s3_client_async() as s3_client:
            # 업로드 파라미터 (기본)
            upload_kwargs = {
                'Bucket': config.BUCKET_NAME,
                'Key': s3_key,
            }

            # ContentType이 지정되면 ExtraArgs로 추가
            if content_type:
                upload_kwargs['ExtraArgs'] = {'ContentType': content_type}

            # 파일 업로드
            if hasattr(file_obj, 'read'):
                # 파일 객체인 경우
                await s3_client.upload_fileobj(file_obj, **upload_kwargs)
            else:
                # 바이트 데이터인 경우 (put_object는 ContentType을 직접 받음)
                put_kwargs = {
                    'Bucket': config.BUCKET_NAME,
                    'Key': s3_key,
                    'Body': file_obj,
                }
                if content_type:
                    put_kwargs['ContentType'] = content_type
                await s3_client.put_object(**put_kwargs)

        # 공개 URL 생성
        base_url = config.get_s3_base_url()
        file_url = urljoin(base_url, s3_key)

        logger.info(f"S3 업로드 성공: {s3_key} -> {file_url}")
        return file_url

    except Exception as e:
        logger.error(f"S3 업로드 실패: {s3_key if 's3_key' in locals() else 'unknown'} - {str(e)}")
        raise ValueError(f"파일 업로드 실패: {str(e)}")


async def upload_file_from_path(
    file_path: str,
    folder: str,
    filename: Optional[str] = None,
    prefix: Optional[str] = None,
    content_type: Optional[str] = None,
) -> str:
    """
    로컬 파일 경로에서 파일을 읽어 S3에 업로드합니다.
    크롤링 시 이미지 다운로드 후 업로드할 때 사용합니다.

    Args:
        file_path: 로컬 파일 경로
        folder: S3 폴더 경로
        filename: 파일명 (없으면 원본 파일명 사용)
        prefix: 추가 경로 접두사
        content_type: 파일 MIME 타입

    Returns:
        str: 업로드된 파일의 공개 URL
    """
    if not filename:
        filename = Path(file_path).name

    async with aiofiles.open(file_path, 'rb') as f:
        file_content = await f.read()

    # 바이트 데이터를 업로드
    from io import BytesIO
    file_obj = BytesIO(file_content)

    return await upload_file(
        file_obj=file_obj,
        folder=folder,
        filename=filename,
        prefix=prefix,
        content_type=content_type,
    )


async def download_file(
    s3_key: str,
    local_path: Optional[str] = None,
) -> bytes:
    """
    S3에서 파일을 다운로드합니다.

    Args:
        s3_key: S3 객체 키 (경로)
        local_path: 로컬 저장 경로 (선택사항, 지정하면 파일로 저장)

    Returns:
        bytes: 파일 바이트 데이터

    Raises:
        ValueError: 파일이 존재하지 않거나 다운로드 실패 시
    """
    try:
        async with get_s3_client_async() as s3_client:
            # S3에서 파일 다운로드
            response = await s3_client.get_object(
                Bucket=config.BUCKET_NAME,
                Key=s3_key,
            )

            # 파일 데이터 읽기
            file_data = await response['Body'].read()

        # 로컬 경로가 지정되면 파일로 저장
        if local_path:
            async with aiofiles.open(local_path, 'wb') as f:
                await f.write(file_data)
            logger.info(f"S3 다운로드 및 저장 완료: {s3_key} -> {local_path}")
        else:
            logger.info(f"S3 다운로드 완료: {s3_key}")

        return file_data

    except Exception as e:
        error_str = str(e)
        if '404' in error_str or 'Not Found' in error_str or 'NoSuchKey' in error_str:
            logger.error(f"S3 파일 없음: {s3_key}")
            raise ValueError(f"파일을 찾을 수 없습니다: {s3_key}")
        logger.error(f"S3 다운로드 실패: {s3_key} - {error_str}")
        raise ValueError(f"파일 다운로드 실패: {error_str}")


async def delete_file(s3_key: str) -> bool:
    """
    S3에서 파일을 삭제합니다.

    Args:
        s3_key: S3 객체 키 (경로)

    Returns:
        bool: 삭제 성공 여부

    Raises:
        ValueError: 삭제 실패 시
    """
    try:
        async with get_s3_client_async() as s3_client:
            await s3_client.delete_object(
                Bucket=config.BUCKET_NAME,
                Key=s3_key,
            )

        logger.info(f"S3 파일 삭제 성공: {s3_key}")
        return True

    except Exception as e:
        logger.error(f"S3 파일 삭제 실패: {s3_key} - {str(e)}")
        raise ValueError(f"파일 삭제 실패: {str(e)}")


async def file_exists(s3_key: str) -> bool:
    """
    S3에 파일이 존재하는지 확인합니다.

    Args:
        s3_key: S3 객체 키 (경로)

    Returns:
        bool: 파일 존재 여부
    """
    try:
        async with get_s3_client_async() as s3_client:
            await s3_client.head_object(
                Bucket=config.BUCKET_NAME,
                Key=s3_key,
            )
        return True

    except Exception as e:
        # aioboto3는 ClientError를 래핑하므로 str로 확인
        error_str = str(e)
        if '404' in error_str or 'Not Found' in error_str or 'NoSuchKey' in error_str:
            return False
        logger.error(f"S3 파일 존재 확인 실패: {s3_key} - {error_str}")
        return False


async def generate_presigned_url(
    s3_key: str,
    expiration: int = 3600,
) -> str:
    """
    S3 파일에 대한 Presigned URL을 생성합니다.
    임시 접근 URL로, 만료 시간이 지나면 무효화됩니다.

    Args:
        s3_key: S3 객체 키 (경로)
        expiration: URL 만료 시간 (초, 기본값: 1시간)

    Returns:
        str: Presigned URL

    Raises:
        ValueError: URL 생성 실패 시
    """
    try:
        # 동기 클라이언트 사용 (presigned URL은 동기 메서드만 지원)
        from .s3_client import get_cached_s3_client
        s3_client = get_cached_s3_client()

        # Presigned URL 생성
        url = s3_client.generate_presigned_url(
            'get_object',
            Params={
                'Bucket': config.BUCKET_NAME,
                'Key': s3_key,
            },
            ExpiresIn=expiration,
        )

        logger.debug(f"Presigned URL 생성: {s3_key} (만료: {expiration}초)")
        return url

    except Exception as e:
        logger.error(f"Presigned URL 생성 실패: {s3_key} - {str(e)}")
        raise ValueError(f"URL 생성 실패: {str(e)}")


def extract_s3_key_from_url(url: str) -> Optional[str]:
    """
    S3 URL에서 객체 키를 추출합니다.

    Args:
        url: S3 URL (예: https://bucket.s3.region.amazonaws.com/folder/file.jpg)

    Returns:
        str: S3 객체 키 (예: folder/file.jpg), 추출 실패 시 None
    """
    try:
        base_url = config.get_s3_base_url()
        if url.startswith(base_url):
            # BASE_URL 제거하여 키 추출
            key = url.replace(base_url, '').lstrip('/')
            return key

        # 다른 형식의 URL 처리
        if 's3.amazonaws.com' in url or '.s3.' in url:
            # URL에서 버킷명 이후 부분 추출
            parts = url.split('.s3.')
            if len(parts) > 1:
                path = parts[1].split('/', 1)
                if len(path) > 1:
                    return path[1]

        return None

    except Exception as e:
        logger.error(f"S3 키 추출 실패: {url} - {str(e)}")
        return None


# 편의 함수들 - 특정 용도별 업로드
async def upload_profile_image(
    file_obj: BinaryIO,
    user_id: int,
    filename: Optional[str] = None,
) -> str:
    """
    프로필 사진을 업로드합니다.

    Args:
        file_obj: 이미지 파일 객체
        user_id: 사용자 ID
        filename: 파일명 (없으면 자동 생성)

    Returns:
        str: 업로드된 이미지의 URL
    """
    return await upload_file(
        file_obj=file_obj,
        folder='profiles',
        filename=filename,
        prefix=str(user_id),
        content_type='image/jpeg',
    )


async def upload_announcement_thumbnail(
    file_obj: BinaryIO,
    announcement_id: int,
    filename: Optional[str] = None,
) -> str:
    """
    공지사항 썸네일 이미지를 업로드합니다.

    Args:
        file_obj: 이미지 파일 객체
        announcement_id: 공지사항 ID
        filename: 파일명 (없으면 자동 생성)

    Returns:
        str: 업로드된 이미지의 URL
    """
    return await upload_file(
        file_obj=file_obj,
        folder='announcements',
        filename=filename or 'thumbnail.jpg',
        prefix=str(announcement_id),
        content_type='image/jpeg',
    )


async def upload_announcement_attachment(
    file_obj: BinaryIO,
    announcement_id: int,
    filename: Optional[str] = None,
    content_type: Optional[str] = None,
) -> str:
    """
    공지사항 첨부 파일을 업로드합니다.

    Args:
        file_obj: 파일 객체
        announcement_id: 공지사항 ID
        filename: 파일명
        content_type: 파일 MIME 타입

    Returns:
        str: 업로드된 파일의 URL
    """
    return await upload_file(
        file_obj=file_obj,
        folder='announcements',
        filename=filename,
        prefix=f"{announcement_id}/attachments",
        content_type=content_type,
    )


async def upload_post_attachment(
    file_obj: BinaryIO,
    prefix_id: int,
    filename: Optional[str] = None,
    content_type: Optional[str] = None,
) -> str:
    """
    게시글 첨부 파일을 업로드합니다.

    Args:
        file_obj: 파일 객체
        prefix_id: 폴더 구조용 ID (post_id 등)
        filename: 파일명
        content_type: 파일 MIME 타입

    Returns:
        str: 업로드된 파일의 URL
    """
    return await upload_file(
        file_obj=file_obj,
        folder='posts',
        filename=filename,
        prefix=str(prefix_id),
        content_type=content_type,
    )

