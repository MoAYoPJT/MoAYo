from fastapi import APIRouter

from .post_router import router as post_router
from .comment_router import router as comment_router
from .like_router import router as like_router
from .topic_router import router as topic_router

router = APIRouter()
router.include_router(post_router)
router.include_router(comment_router)
router.include_router(like_router)
router.include_router(topic_router)