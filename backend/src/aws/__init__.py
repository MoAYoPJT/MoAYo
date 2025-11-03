"""
AWS 모듈
S3 파일 저장소 기능을 제공합니다.
"""

from .config import config, AWSConfig
from .s3_client import get_s3_client, get_s3_client_async, get_cached_s3_client
from .s3_service import (
    upload_file,
    upload_file_from_path,
    download_file,
    delete_file,
    file_exists,
    generate_presigned_url,
    extract_s3_key_from_url,
    generate_s3_key,
    upload_profile_image,
    upload_announcement_thumbnail,
    upload_announcement_attachment,
)

__all__ = [
    "config",
    "AWSConfig",
    "get_s3_client",
    "get_s3_client_async",
    "get_cached_s3_client",
    "upload_file",
    "upload_file_from_path",
    "download_file",
    "delete_file",
    "file_exists",
    "generate_presigned_url",
    "extract_s3_key_from_url",
    "generate_s3_key",
    "upload_profile_image",
    "upload_announcement_thumbnail",
    "upload_announcement_attachment",
]

