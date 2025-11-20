from enum import Enum
from pathlib import Path

class SiteStatus(str, Enum):
    """사이트 상태 열거형"""
    ACTIVE = "active"
    INACTIVE = "inactive"
    MAINTENANCE = "maintenance"

# 기본값 상수
DEFAULT_PAGE_SIZE = 10
MAX_PAGE_SIZE = 100
DEFAULT_SITE_STATUS = SiteStatus.ACTIVE

# 검증 상수
MAX_SITE_NAME_LENGTH = 255
MAX_SITE_DESCRIPTION_LENGTH = 1000
MAX_CRAWL_RULE_JSON_SIZE = 10000  # JSON 크기 제한 (바이트)

# 파일 경로 상수
# - 크롤링 스케줄 JSON 파일 경로
SCHEDULE_FILE_PATH: Path = Path(__file__).resolve().parents[1] / "crawling" / "schedules.json"


class CrawlLogSearchField(str, Enum):
    """크롤링 로그 검색 필드"""
    ALL = "ALL"
    MESSAGE = "MESSAGE"
    SITE_NAME = "SITE_NAME"

