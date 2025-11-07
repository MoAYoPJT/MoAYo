from fastapi import HTTPException, status

def invalid_announcement_type(detail: str = "유효하지 않은 공지사항 타입입니다.") -> HTTPException:
    return HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, detail=detail)

def db_query_failed(detail: str = "데이터베이스 조회 중 오류가 발생했습니다."):
    """
    DB 조회나 SQLAlchemy 실행 도중 예외가 발생했을 때 사용되는 HTTP 예외입니다.
    """
    return HTTPException(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        detail=detail,
    )

def announcement_not_found(detail: str = "요청한 게시물을 찾을 수 없습니다."):
    return HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=detail)
