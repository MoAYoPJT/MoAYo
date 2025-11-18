import os
from typing import Optional

# 사이트 관리 설정
DEFAULT_SITE_ACTIVE_STATUS = os.getenv("DEFAULT_SITE_ACTIVE_STATUS", "true").lower() == "true"
AUTO_GENERATE_SITE_ID = os.getenv("AUTO_GENERATE_SITE_ID", "true").lower() == "true"

# URL 검증 설정
ALLOW_HTTP_URLS = os.getenv("ALLOW_HTTP_URLS", "false").lower() == "true"
REQUIRE_HTTPS = os.getenv("REQUIRE_HTTPS", "true").lower() == "true"

# 크롤링 설정
CRAWL_TIMEOUT_SECONDS = int(os.getenv("CRAWL_TIMEOUT_SECONDS", "30"))
MAX_CRAWL_RETRIES = int(os.getenv("MAX_CRAWL_RETRIES", "3"))

# 로깅 설정
LOG_SITE_OPERATIONS = os.getenv("LOG_SITE_OPERATIONS", "true").lower() == "true"
LOG_LEVEL = os.getenv("ADMIN_LOG_LEVEL", "INFO")

# n8n 설정
# 우선순위: N8N_WEBHOOK_URL > WEBHOOK_URL (그대로 사용) > N8N_EDITOR_BASE_URL (경로 추가)
N8N_WEBHOOK_URL = os.getenv("N8N_WEBHOOK_URL")
if not N8N_WEBHOOK_URL:
    # WEBHOOK_URL이 있으면 그대로 사용 (이미 완전한 웹훅 URL로 가정)
    N8N_WEBHOOK_URL = os.getenv("WEBHOOK_URL")
    if not N8N_WEBHOOK_URL:
        # N8N_EDITOR_BASE_URL이 있으면 경로 추가
        _webhook_base = os.getenv("N8N_EDITOR_BASE_URL")
        if _webhook_base:
            _webhook_base = _webhook_base.rstrip("/")
            N8N_WEBHOOK_URL = f"{_webhook_base}/webhook/generate-crawl-rule"
        else:
            # 기본값 (개발 환경용)
            N8N_WEBHOOK_URL = "http://n8n:5678/webhook/generate-crawl-rule"

N8N_TIMEOUT_SECONDS = int(os.getenv("N8N_TIMEOUT_SECONDS", "300"))  # 5분

# 백엔드 기본 URL: VITE_BASE_URL 또는 기본값 사용
BACKEND_BASE_URL = os.getenv("BACKEND_BASE_URL") or os.getenv("VITE_BASE_URL") or "http://backend:8000"
