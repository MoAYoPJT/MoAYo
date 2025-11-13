from enum import Enum

class AnnouncementType(str, Enum):
    NOTICE = "NOTICE"
    FESTIVAL = "FESTIVAL"

class AnnouncementSearchType(str, Enum):
    TITLE = "title"
    CONTENT = "content"
    TITLE_AND_CONTENT = "title_content"


class AnnouncementSortType(str, Enum):
    RECENT = "recent"
    POPULAR = "popular"


ALLOWED_TYPES = {AnnouncementType.NOTICE.value, AnnouncementType.FESTIVAL.value}

# 메인 페이지 노출 개수(각 타입별 N개)
MAIN_LIMIT = 10

# 페이지네이션 기본/최대
DEFAULT_PAGE_SIZE = 10
MAX_PAGE_SIZE = 50
