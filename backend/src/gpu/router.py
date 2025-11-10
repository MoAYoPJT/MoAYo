"""
GPU 라우터 모듈
"""
import logging
from fastapi import APIRouter, Depends
from .dependencies import verify_api_key

# 로거 설정
logger = logging.getLogger(__name__)

router = APIRouter()

@router.get("/htmlcontents", status_code=200)
async def get_html_contents(api_key: str = Depends(verify_api_key)):
    """
    **역할**: 내용을 뽑아내지 않은 HTML 콘텐츠를 처리합니다.\n
    **사용처**: GPU만 해당 API에 접근할 수 있습니다.\n
    **권한**: API KEY\n

    GPU Server만 접근할 수 있도록 합니다.\n
    GPU Server는 'x-api-key' 헤더에 사전에 공유된 API Key를 포함해야 합니다.\n

    **Returns**:
    - `str`: HTML 콘텐츠 문자열.
    """
    logger.info("[GPU / GET /htmlcontents] HTML 콘텐츠 요청 처리 시작")



    return {"html_contents": "<html><body>Sample HTML Content</body></html>"}

@router.post("/insertannouncements", status_code=200)
async def insert_announcements(api_key: str = Depends(verify_api_key)):
    """
    **역할**: 공지사항 데이터를 삽입합니다.\n
    **사용처**: GPU만 해당 API에 접근할 수 있습니다.\n
    **권한**: API KEY\n

    GPU Server만 접근할 수 있도록 합니다.\n
    GPU Server는 'x-api-key' 헤더에 사전에 공유된 API Key를 포함해야 합니다.\n

    **Returns**:
    - `str`: 삽입 결과 메시지.
    """
    logger.info("[GPU / POST /insertannouncements] 공지사항 삽입 요청 처리 시작")


    return "Announcements inserted successfully"
