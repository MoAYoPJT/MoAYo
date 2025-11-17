

import os

API_KEY = os.getenv("API_KEY", "default-gpu-api-key")

ANNOUNCEMENT_BASE_URL = os.getenv("ANNOUNCEMENT_BASE_URL", "").rstrip("/")
NOTIFICATION_PAGE_URL = os.getenv("NOTIFICATION_PAGE_URL", "")
KEYWORD_SETTINGS_URL = os.getenv("KEYWORD_SETTINGS_URL", "")
KEYWORD_EMAIL_LOOKBACK_MINUTES = int(
    os.getenv("KEYWORD_EMAIL_LOOKBACK_MINUTES", "30")
)
