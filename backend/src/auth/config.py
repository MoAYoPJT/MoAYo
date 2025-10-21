"""
인증 관련 설정
"""
import os
from pwdlib import PasswordHash

# JWT 비밀 키
SECRET_KEY = os.getenv("SECRET_KEY", "your-secret-key")
# JWT 알고리즘
ALGORITHM = os.getenv("ALGORITHM", "HS256")
# 액세스 토큰 만료 시간 (분)
ACCESS_TOKEN_EXPIRE_MINUTES = 30
# 리프레시 토큰 만료 시간 (일)
REFRESH_TOKEN_EXPIRE_DAYS = 7

# 비밀번호 해시 객체
password_hash = PasswordHash.recommended()
