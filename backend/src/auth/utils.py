"""
인증 관련 유틸리티 함수
"""
from datetime import datetime, timezone
import hmac, hashlib

from .config import password_hash
from .config import SECRET_KEY

def verify_password(plain_password, hashed_password):
    """
    입력된 비밀번호와 해시된 비밀번호가 일치하는지 확인합니다.

    :param plain_password: 입력된 비밀번호
    :param hashed_password: 해시된 비밀번호
    :return: 일치 여부
    """
    return password_hash.verify(plain_password, hashed_password)

def get_password_hash(password):
    """
    비밀번호를 해시합니다.

    :param password: 해시할 비밀번호
    :return: 해시된 비밀번호
    """
    return password_hash.hash(password)

def now_utc() -> datetime:
    return datetime.now(timezone.utc)

def token_fingerprint(token: str) -> str:
    # 조회/인덱스용 결정적 식별자
    return hmac.new(SECRET_KEY.encode(), token.encode(), hashlib.sha256).hexdigest()
