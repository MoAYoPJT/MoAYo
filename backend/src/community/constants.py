from enum import Enum


class PostSearchType(str, Enum):
    """게시글 검색 타입"""
    TITLE = "title"
    CONTENT = "content"
    TITLE_AND_CONTENT = "title_content"


class PostSortType(str, Enum):
    """게시글 정렬 타입"""
    RECENT = "recent"
    VIEWS = "views"
    LIKES = "likes"
    COMMENTS = "comments"


