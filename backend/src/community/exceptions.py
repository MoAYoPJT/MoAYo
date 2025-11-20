"""
커뮤니티 관련 예외
"""
from fastapi import HTTPException, status

__all__ = [
    "PostNotFoundException",
    "CommentNotFoundException",
    "TopicNotFoundException",
    "PostLikeAlreadyExistsException",
    "CommentLikeAlreadyExistsException",
    "UnauthorizedActionException",
    "FileUploadException"
]


class PostNotFoundException(HTTPException):
    """게시글을 찾을 수 없는 경우"""
    def __init__(self, post_id: int):
        super().__init__(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"게시글을 찾을 수 없습니다. (ID: {post_id})"
        )


class CommentNotFoundException(HTTPException):
    """댓글을 찾을 수 없는 경우"""
    def __init__(self, comment_id: int):
        super().__init__(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"댓글을 찾을 수 없습니다. (ID: {comment_id})"
        )


class TopicNotFoundException(HTTPException):
    """주제를 찾을 수 없는 경우"""
    def __init__(self, topic_id: int):
        super().__init__(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"주제를 찾을 수 없습니다. (ID: {topic_id})"
        )


class PostLikeAlreadyExistsException(HTTPException):
    """이미 좋아요한 게시글인 경우"""
    def __init__(self, post_id: int):
        super().__init__(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"이미 좋아요한 게시글입니다. (ID: {post_id})"
        )


class CommentLikeAlreadyExistsException(HTTPException):
    """이미 좋아요한 댓글인 경우"""
    def __init__(self, comment_id: int):
        super().__init__(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"이미 좋아요한 댓글입니다. (ID: {comment_id})"
        )


class UnauthorizedActionException(HTTPException):
    """권한이 없는 작업인 경우"""
    def __init__(self, action: str):
        super().__init__(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=f"이 작업을 수행할 권한이 없습니다: {action}"
        )


class FileUploadException(HTTPException):
    """파일 업로드 실패인 경우"""
    def __init__(self, filename: str, reason: str):
        super().__init__(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"파일 업로드 실패: {filename} - {reason}"
        )