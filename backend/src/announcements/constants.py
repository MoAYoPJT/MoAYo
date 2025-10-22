from enum import Enum

class AnnouncementType(str, Enum):
    NOTICE = "NOTICE"
    FESTIVAL = "FESTIVAL"

ALLOWED_TYPES = {AnnouncementType.NOTICE.value, AnnouncementType.FESTIVAL.value}

# 메인 페이지 노출 개수(각 타입별 N개)
MAIN_LIMIT = 10

# 목록 API 등에 사용할 때 권장값(참고)
DEFAULT_LIMIT = 10
MAX_LIMIT = 50
