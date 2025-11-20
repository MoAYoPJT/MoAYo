

import os

API_KEY = os.getenv("API_KEY", "default-gpu-api-key")

# VITE_BASE_URL 환경 변수에서 기본 URL 가져오기
BASE_URL = os.getenv("VITE_BASE_URL", "https://k13s301.p.ssafy.io").rstrip("/")

ANNOUNCEMENT_BASE_URL = f"{BASE_URL}/announcements"
NOTIFICATION_PAGE_URL = f"{BASE_URL}/notifications"
KEYWORD_SETTINGS_URL = f"{BASE_URL}/mypage/keyword"
KEYWORD_EMAIL_LOOKBACK_MINUTES = 30
