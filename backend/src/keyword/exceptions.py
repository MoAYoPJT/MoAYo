"""
키워드 관련 예외 정의
"""
from fastapi import HTTPException, status


class KeywordIdsRequiredException(HTTPException):
    """구독할 키워드 ID가 전달되지 않았을 때 발생"""

    def __init__(self) -> None:
        super().__init__(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="구독할 키워드 ID를 최소 1개 이상 전달해주세요.",
        )


class KeywordNotFoundException(HTTPException):
    """요청에 존재하지 않는 키워드 ID가 포함된 경우 발생"""

    def __init__(self, missing_keyword_ids: list[int]) -> None:
        super().__init__(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"존재하지 않는 키워드 ID가 포함되어 있습니다: {missing_keyword_ids}",
        )


class KeywordSubscriptionSaveException(HTTPException):
    """키워드 구독 저장 중 오류가 발생한 경우"""

    def __init__(self) -> None:
        super().__init__(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="키워드 구독 저장 중 오류가 발생했습니다.",
        )


class NotificationIdsRequiredException(HTTPException):
    """읽음 처리할 알림 ID가 전달되지 않았을 때 발생"""

    def __init__(self) -> None:
        super().__init__(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="읽음 처리할 알림 ID를 최소 1개 이상 전달해주세요.",
        )


class NotificationNotFoundException(HTTPException):
    """요청에 존재하지 않는 알림 ID가 포함된 경우 발생"""

    def __init__(self, missing_notification_ids: list[int]) -> None:
        super().__init__(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"존재하지 않는 알림 ID가 포함되어 있습니다: {missing_notification_ids}",
        )


class NotificationAccessDeniedException(HTTPException):
    """사용자가 접근할 수 없는 알림에 접근하려고 할 때 발생"""

    def __init__(self, notification_ids: list[int]) -> None:
        super().__init__(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=f"접근할 수 없는 알림 ID가 포함되어 있습니다: {notification_ids}",
        )


class NotificationMarkReadException(HTTPException):
    """알림 읽음 처리 중 오류가 발생한 경우"""

    def __init__(self) -> None:
        super().__init__(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="알림 읽음 처리 중 오류가 발생했습니다.",
        )



