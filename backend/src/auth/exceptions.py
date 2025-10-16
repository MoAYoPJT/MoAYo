"""
인증 관련 예외
"""
from fastapi import HTTPException, status


class DuplicateUsernameException(HTTPException):
    def __init__(self):
        super().__init__(status_code=status.HTTP_400_BAD_REQUEST, detail="이미 등록된 사용자 이름입니다.")


class DuplicateEmailException(HTTPException):
    def __init__(self):
        super().__init__(status_code=status.HTTP_400_BAD_REQUEST, detail="이미 등록된 이메일입니다.")

class PasswordNotMatchException(HTTPException):
    def __init__(self):
        super().__init__(status_code=status.HTTP_400_BAD_REQUEST, detail="비밀번호가 일치하지 않습니다.")
