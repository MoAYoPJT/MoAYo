from enum import Enum

class SiteStatus(str, Enum):
    """사이트 상태 열거형"""
    ACTIVE = "active"
    INACTIVE = "inactive"
    MAINTENANCE = "maintenance"

# TODO: 프론트와 협의 후 추가 OR 삭제
# class SiteRegionCode(str, Enum):
#     """지역 코드 열거형 (주요 도시 예시)"""
#     SEOUL = "11000"
#     BUSAN = "26000"
#     DAEGU = "27000"
#     INCHEON = "28000"
#     GWANGJU = "29000"
#     DAEJEON = "30000"
#     ULSAN = "31000"
#     GYEONGGI = "41000"

# 기본값 상수
DEFAULT_PAGE_SIZE = 10
MAX_PAGE_SIZE = 100
DEFAULT_SITE_STATUS = SiteStatus.ACTIVE

# 검증 상수
MAX_SITE_NAME_LENGTH = 255
MAX_SITE_DESCRIPTION_LENGTH = 1000
MAX_CRAWL_RULE_JSON_SIZE = 10000  # JSON 크기 제한 (바이트)
