"""
인증 관련 설정
"""
import os

from pwdlib import PasswordHash

# JWT 비밀 키
SECRET_KEY = os.getenv("SECRET_KEY")

# JWT 알고리즘
ALGORITHM = os.getenv("ALGORITHM", "HS256")
# 액세스 토큰 만료 시간 (분)
ACCESS_TOKEN_EXPIRE_MINUTES = 30
# 리프레시 토큰 만료 시간 (일)
REFRESH_TOKEN_EXPIRE_DAYS = 7

# 비밀번호 해시 객체
password_hash = PasswordHash.recommended()

# Email / SMTP settings (configure via environment variables)
SMTP_HOST = os.getenv("SMTP_HOST")
SMTP_PORT = int(os.getenv("SMTP_PORT", "587"))
SMTP_USER = os.getenv("SMTP_USER")
SMTP_PASSWORD = os.getenv("SMTP_PASSWORD")
FROM_EMAIL = os.getenv("FROM_EMAIL", SMTP_USER)

# Verification code expiry (minutes)
VERIFICATION_CODE_EXPIRE_MINUTES = int(os.getenv("VERIFICATION_CODE_EXPIRE_MINUTES", "5"))
# Redis URL for storing verification codes (e.g. redis://localhost:6379/0)
REDIS_URL = os.getenv("REDIS_URL")

# 프론트엔드 URL (리다이렉트용)
# 개발: http://127.0.0.1:5173
# 프로덕션: https://example.com
FRONTEND_URL = os.getenv("FRONTEND_URL", "http://127.0.0.1:5173")

