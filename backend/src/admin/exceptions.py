"""
크롤링 사이트 관련 예외
"""
from fastapi import HTTPException, status

class SiteNotFoundException(HTTPException):
    """사이트를 찾을 수 없을 때 발생하는 예외"""
    def __init__(self, site_id: int):
        self.site_id = site_id
        super().__init__(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"ID {site_id}에 해당하는 사이트를 찾을 수 없습니다"
        )

class DuplicateSiteUrlException(HTTPException):
    """중복된 URL로 사이트를 생성하려 할 때 발생하는 예외"""
    def __init__(self, url: str):
        self.url = url
        super().__init__(
            status_code=status.HTTP_409_CONFLICT,
            detail=f"URL '{url}'이 이미 존재합니다"
        )

class SiteValidationException(HTTPException):
    """사이트 데이터 검증 실패 시 발생하는 예외"""
    def __init__(self, message: str):
        self.message = message
        super().__init__(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail=message
        )
