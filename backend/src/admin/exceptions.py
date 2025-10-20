class SiteNotFoundException(Exception):
    """사이트를 찾을 수 없을 때 발생하는 예외"""
    def __init__(self, site_id: int):
        self.site_id = site_id
        self.message = f"Site with id {site_id} not found"
        super().__init__(self.message)

class DuplicateSiteUrlException(Exception):
    """중복된 URL로 사이트를 생성하려 할 때 발생하는 예외"""
    def __init__(self, url: str):
        self.url = url
        self.message = f"Site with URL '{url}' already exists"
        super().__init__(self.message)

class SiteValidationException(Exception):
    """사이트 데이터 검증 실패 시 발생하는 예외"""
    def __init__(self, message: str):
        self.message = message
        super().__init__(self.message)
