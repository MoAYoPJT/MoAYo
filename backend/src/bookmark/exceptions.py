"""
북마크 관련 예외
"""
from fastapi import HTTPException, status


class BookmarkNotFoundException(HTTPException):
    """북마크를 찾을 수 없을 때 발생하는 예외"""
    
    def __init__(self, announcement_id: int):
        super().__init__(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"ID {announcement_id}에 해당하는 북마크를 찾을 수 없습니다."
        )


class BookmarkAlreadyExistsException(HTTPException):
    """북마크가 이미 존재할 때 발생하는 예외"""
    
    def __init__(self, announcement_id: int):
        super().__init__(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"ID {announcement_id}의 공지사항은 이미 북마크되어 있습니다."
        )

