import os
from typing import Optional

# 페이지네이션 설정
SITES_PER_PAGE = int(os.getenv("SITES_PER_PAGE", "10"))
MAX_SITES_PER_PAGE = int(os.getenv("MAX_SITES_PER_PAGE", "100"))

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
