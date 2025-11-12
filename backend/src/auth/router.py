"""
인증 관련 라우터
"""
import logging

from fastapi import APIRouter, Depends, HTTPException, Form, File, UploadFile, status, Request
from fastapi.responses import StreamingResponse, HTMLResponse
from sqlalchemy.ext.asyncio import AsyncSession

from ..database import get_db
from .models import User as DBUser
from .schemas import (
    UserCreate,
    User,
    Token,
    PasswordChangeRequest,
    SimpleMessage,
    RefreshTokenRequest,
    SendEmailCodeRequest,
    SendEmailCodeResponse,
    ConfirmEmailTokenResponse,
    EmailVerificationStatusResponse,
)
from .service import (
    create_user,
    is_username_taken,
    is_email_taken,
    change_user_password,
    refresh_access_token,
    send_email_verification_code,
    confirm_email_token,
    is_email_verified,
    email_verification_sse_stream,
)
from .config import FRONTEND_URL
from ..auth.dependencies import get_current_user

# 로거 설정
logger = logging.getLogger(__name__)

router = APIRouter()

@router.post("/register", response_model=User, status_code=status.HTTP_201_CREATED)
async def register(
    username: str = Form(...),
    email: str = Form(...),
    password: str = Form(...),
    confirmPassword: str = Form(...),
    email_opt_in: bool = Form(True),
    bio: str = Form(None),
    location: str = Form(...),
    profile_image: UploadFile = File(None),
    db: AsyncSession = Depends(get_db)
):
    """
    **역할**: 새로운 사용자를 시스템에 등록합니다.\n
    **사용처**: 사용자가 회원가입을 요청할 때 호출됩니다.\n
    **권한**: 없음 (인증 불필요, 하지만 이메일 사전 인증 필수)\n

    **Args**:
    - `username` (str): 사용자 이름 (필수, 중복 불가).
    - `email` (str): 이메일 주소 (필수, 사전 인증 필수, 중복 불가).
    - `password` (str): 비밀번호 (필수).
    - `confirmPassword` (str): 비밀번호 확인 (필수, password와 일치해야 함).
    - `email_opt_in` (bool): 이메일 수신 동의 여부 (기본값: True).
    - `bio` (str, optional): 자기소개 (선택 사항).
    - `location` (str): 사용자 지역 (필수, 유효한 지역명이어야 함).
    - `profile_image` (UploadFile, optional): 프로필 이미지 파일 (선택 사항).

    **Returns**:
    - `User`: 생성된 사용자 정보 (비밀번호 제외) - HTTP 201 Created.

    **Raises**:
    - `HTTPException` (400): 비밀번호 불일치, 지역이 없거나 유효하지 않음, 필수 필드 누락.
    - `HTTPException` (403): 이메일이 인증되지 않았을 때.
    - `HTTPException` (409): 사용자 이름 또는 이메일 중복.
    - `HTTPException` (500): 서버 오류 (프로필 이미지 업로드 실패는 무시되고 계속 진행).
    """
    logger.info("사용자 등록 요청: %s", email)

    # UserCreate 객체 생성
    user_data = UserCreate(
        username=username,
        email=email,
        password=password,
        confirmPassword=confirmPassword,
        email_opt_in=email_opt_in,
        bio=bio,
        location=location,
        profile_image=profile_image if profile_image else None
    )

    try:
        db_user = await create_user(db=db, user=user_data)
        logger.info("사용자 등록 성공: user_id=%d, email=%s", db_user.id, db_user.email)
        return db_user
    except HTTPException:
        # HTTPException은 그대로 전파 (400, 403, 409 등)
        raise
    except Exception as e:
        logger.exception("사용자 등록 중 예상치 못한 오류: email=%s, error=%s", email, str(e))
        raise HTTPException(status_code=500, detail="사용자 등록에 실패했습니다.")

@router.get("/username/check", status_code=status.HTTP_200_OK)
async def check_username(username: str, db: AsyncSession = Depends(get_db)):
    """
    **역할**: 사용자 이름의 중복 여부를 확인합니다.\n
    **사용처**: 회원가입 시 사용자 이름 입력 필드에서 실시간으로 중복 여부를 확인할 때 사용됩니다.\n
    **권한**: 없음 (인증 불필요)\n

    **Args**:
    - `username` (str): 확인할 사용자 이름.

    **Returns**:
    - `dict`: `{"available": True}` (사용 가능) 또는 `{"available": False}` (사용 불가)를 반환합니다.
    """
    try:
        logger.info("사용자 이름 중복 확인 요청: %s", username)
        is_taken = await is_username_taken(db=db, username=username)
        if is_taken:
            return {"available": False}
        return {"available": True}
    except Exception as e:
        logger.error("사용자 이름 중복 확인 실패: %s", e)
        raise HTTPException(status_code=500, detail="서버 오류")


@router.get("/email/check", status_code=status.HTTP_200_OK)
async def check_email(email: str, db: AsyncSession = Depends(get_db)):
    """
    이메일이 사용 가능한지 확인합니다.
    - 사용 가능: 200 OK와 함께 `{"available": True}`를 반환합니다.
    - 사용 불가: 200 OK와 함께 `{"available": False}`를 반환합니다.
    """
    try:
        logger.info("이메일 중복 확인 요청: %s", email)
        is_taken = await is_email_taken(db=db, email=email)
        if is_taken:
            return {"available": False}
        return {"available": True}
    except Exception as e:
        logger.error("이메일 중복 확인 실패: %s", e)
        raise HTTPException(status_code=500, detail="서버 오류")


@router.post("/email/send-code", response_model=SendEmailCodeResponse, status_code=status.HTTP_200_OK)
async def send_email_code(
    body: SendEmailCodeRequest,
    request: Request,
    db: AsyncSession = Depends(get_db)
):
    """
    **역할**: 이메일로 인증 확인 링크를 전송합니다.\n
    **사용처**: 회원가입 시 이메일 인증을 시작할 때 호출됩니다.\n
    **권한**: 없음 (인증 불필요)\n

    **Args**:
    - `body` (SendEmailCodeRequest): 이메일을 포함하는 요청 바디.
        - `email` (str): 인증 링크를 받을 이메일 주소.

    **Notes**:
    - base_url은 요청 헤더로부터 자동으로 추출됩니다 (예: http://localhost:3000).
    - 개발/프로덕션 환경에 상관없이 현재 접속한 도메인을 기반으로 링크가 생성됩니다.

    **Returns**:
    - `SendEmailCodeResponse`: 성공 메시지.

    **Raises**:
    - `HTTPException` (400): 유효하지 않은 이메일 주소인 경우.
    - `HTTPException` (500): 서버 오류 발생 시.
    """
    try:
        logger.info("이메일 인증 링크 전송 요청: %s", body.email)
        # 요청 헤더로부터 base_url 자동 추출 (프로토콜 + 도메인 + 포트)
        base_url = str(request.base_url).rstrip("/")
        await send_email_verification_code(db=db, email=body.email, base_url=base_url)
        return SendEmailCodeResponse(message="Verification link sent")
    except HTTPException:
        raise
    except Exception as e:
        logger.exception("인증 링크 전송 중 오류: %s", str(e))
        raise HTTPException(status_code=500, detail="서버 오류")


@router.get("/email/confirm/{token}", response_class=HTMLResponse, status_code=status.HTTP_200_OK)
async def confirm_email_token_endpoint(token: str):
    """
    **역할**: 이메일에서 클릭한 인증 링크의 토큰을 확인합니다.\n
    **사용처**: 사용자가 이메일의 인증 링크를 클릭할 때 호출됩니다.\n
    **권한**: 없음 (토큰 기반 인증)\n

    **Args**:
    - `token` (str): 이메일 인증 링크에 포함된 UUID 토큰.

    **Returns**:
    - HTML 페이지: 인증 성공 또는 실패 메시지.

    **Raises**:
    - `HTTPException` (400): 유효하지 않거나 만료된 토큰인 경우.
    - `HTTPException` (500): 서버 오류 발생 시.
    """
    try:
        logger.info("이메일 인증 토큰 확인 요청: %s", token)
        email = await confirm_email_token(token)

        # 인증 성공 시 HTML 응답
        success_html = f"""
        <!DOCTYPE html>
        <html lang="ko">
        <head>
            <meta charset="UTF-8">
            <meta name="viewport" content="width=device-width, initial-scale=1.0">
            <title>이메일 인증 완료</title>
            <style>
                * {{
                    margin: 0;
                    padding: 0;
                    box-sizing: border-box;
                }}

                body {{
                    font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', 'Roboto', 'Oxygen', 'Ubuntu', 'Cantarell', sans-serif;
                    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                    min-height: 100vh;
                    display: flex;
                    justify-content: center;
                    align-items: center;
                }}

                .container {{
                    background: white;
                    border-radius: 16px;
                    box-shadow: 0 20px 60px rgba(0, 0, 0, 0.3);
                    padding: 60px 40px;
                    max-width: 500px;
                    text-align: center;
                    animation: slideUp 0.5s ease-out;
                }}

                @keyframes slideUp {{
                    from {{
                        opacity: 0;
                        transform: translateY(30px);
                    }}
                    to {{
                        opacity: 1;
                        transform: translateY(0);
                    }}
                }}

                .success-icon {{
                    width: 80px;
                    height: 80px;
                    margin: 0 auto 30px;
                    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                    border-radius: 50%;
                    display: flex;
                    justify-content: center;
                    align-items: center;
                    font-size: 40px;
                    animation: scaleUp 0.5s ease-out;
                }}

                @keyframes scaleUp {{
                    from {{
                        transform: scale(0);
                    }}
                    to {{
                        transform: scale(1);
                    }}
                }}

                h1 {{
                    color: #333;
                    font-size: 28px;
                    margin-bottom: 15px;
                    font-weight: 700;
                }}

                .message {{
                    color: #666;
                    font-size: 16px;
                    line-height: 1.6;
                    margin-bottom: 10px;
                }}

                .email-display {{
                    color: #667eea;
                    font-weight: 600;
                    font-size: 16px;
                    margin: 20px 0;
                    padding: 15px;
                    background: #f8f9ff;
                    border-radius: 8px;
                    word-break: break-all;
                }}

                .instruction {{
                    color: #999;
                    font-size: 14px;
                    margin-top: 25px;
                    padding-top: 25px;
                    border-top: 1px solid #eee;
                }}

                .footer {{
                    margin-top: 40px;
                    font-size: 12px;
                    color: #aaa;
                }}
            </style>
        </head>
        <body>
            <div class="container">
                <div class="success-icon">✓</div>
                <h1>이메일 인증 완료!</h1>
                <p class="message">이메일 인증이 성공적으로 완료되었습니다.</p>
                <div class="email-display">{email}</div>
                <p class="instruction">회원가입 페이지가 자동으로 업데이트됩니다.</p>

                <div class="footer">
                    <p>이 창을 닫고 회원가입을 계속 진행해주세요.</p>
                </div>
            </div>
        </body>
        </html>
        """
        return HTMLResponse(content=success_html)

    except HTTPException as e:
        # 인증 실패 시 HTML 응답
        error_html = """
        <!DOCTYPE html>
        <html lang="ko">
        <head>
            <meta charset="UTF-8">
            <meta name="viewport" content="width=device-width, initial-scale=1.0">
            <title>이메일 인증 실패</title>
            <style>
                * {
                    margin: 0;
                    padding: 0;
                    box-sizing: border-box;
                }

                body {
                    font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', 'Roboto', 'Oxygen', 'Ubuntu', 'Cantarell', sans-serif;
                    background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
                    min-height: 100vh;
                    display: flex;
                    justify-content: center;
                    align-items: center;
                }

                .container {
                    background: white;
                    border-radius: 16px;
                    box-shadow: 0 20px 60px rgba(0, 0, 0, 0.3);
                    padding: 60px 40px;
                    max-width: 500px;
                    text-align: center;
                    animation: slideUp 0.5s ease-out;
                }

                @keyframes slideUp {
                    from {
                        opacity: 0;
                        transform: translateY(30px);
                    }
                    to {
                        opacity: 1;
                        transform: translateY(0);
                    }
                }

                .error-icon {
                    width: 80px;
                    height: 80px;
                    margin: 0 auto 30px;
                    background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
                    border-radius: 50%;
                    display: flex;
                    justify-content: center;
                    align-items: center;
                    font-size: 40px;
                    color: white;
                    animation: scaleUp 0.5s ease-out;
                }

                @keyframes scaleUp {
                    from {
                        transform: scale(0);
                    }
                    to {
                        transform: scale(1);
                    }
                }

                h1 {
                    color: #333;
                    font-size: 28px;
                    margin-bottom: 15px;
                    font-weight: 700;
                }

                .message {
                    color: #666;
                    font-size: 16px;
                    line-height: 1.6;
                    margin-bottom: 10px;
                }

                .error-details {
                    color: #f5576c;
                    font-size: 14px;
                    margin: 20px 0;
                    padding: 15px;
                    background: #ffe8ec;
                    border-radius: 8px;
                    border-left: 4px solid #f5576c;
                }

                .instruction {
                    color: #999;
                    font-size: 14px;
                    margin-top: 25px;
                }

                .footer {
                    margin-top: 40px;
                    font-size: 12px;
                    color: #aaa;
                }
            </style>
        </head>
        <body>
            <div class="container">
                <div class="error-icon">✕</div>
                <h1>이메일 인증 실패</h1>
                <p class="message">죄송합니다. 이메일 인증에 실패했습니다.</p>
                <div class="error-details">
                    <strong>오류 정보:</strong><br>
                    토큰이 유효하지 않거나 만료되었을 수 있습니다.<br>
                    다시 인증 메일을 요청해주세요.
                </div>
                <p class="instruction">회원가입 페이지로 돌아가서 다시 시도해주세요.</p>

                <div class="footer">
                    <p>이 창을 닫고 회원가입 페이지로 돌아가주세요.</p>
                </div>
            </div>
        </body>
        </html>
        """
        return HTMLResponse(content=error_html, status_code=e.status_code)

    except Exception as e:
        logger.exception("이메일 인증 토큰 확인 중 오류: %s", str(e))
        error_html = """
        <!DOCTYPE html>
        <html lang="ko">
        <head>
            <meta charset="UTF-8">
            <meta name="viewport" content="width=device-width, initial-scale=1.0">
            <title>서버 오류</title>
            <style>
                * {
                    margin: 0;
                    padding: 0;
                    box-sizing: border-box;
                }

                body {
                    font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', 'Roboto', 'Oxygen', 'Ubuntu', 'Cantarell', sans-serif;
                    background: linear-gradient(135deg, #fa709a 0%, #fee140 100%);
                    min-height: 100vh;
                    display: flex;
                    justify-content: center;
                    align-items: center;
                }

                .container {
                    background: white;
                    border-radius: 16px;
                    box-shadow: 0 20px 60px rgba(0, 0, 0, 0.3);
                    padding: 60px 40px;
                    max-width: 500px;
                    text-align: center;
                }

                .error-icon {
                    width: 80px;
                    height: 80px;
                    margin: 0 auto 30px;
                    background: linear-gradient(135deg, #fa709a 0%, #fee140 100%);
                    border-radius: 50%;
                    display: flex;
                    justify-content: center;
                    align-items: center;
                    font-size: 40px;
                    color: white;
                }

                h1 {
                    color: #333;
                    font-size: 28px;
                    margin-bottom: 15px;
                    font-weight: 700;
                }

                .message {
                    color: #666;
                    font-size: 16px;
                    line-height: 1.6;
                }

                .footer {
                    margin-top: 40px;
                    font-size: 12px;
                    color: #aaa;
                }
            </style>
        </head>
        <body>
            <div class="container">
                <div class="error-icon">⚠</div>
                <h1>서버 오류 발생</h1>
                <p class="message">죄송합니다. 요청을 처리하는 과정에서 오류가 발생했습니다.<br>나중에 다시 시도해주세요.</p>

                <div class="footer">
                    <p>이 창을 닫고 회원가입 페이지로 돌아가주세요.</p>
                </div>
            </div>
        </body>
        </html>
        """
        return HTMLResponse(content=error_html, status_code=500)


@router.get("/email/status/{email}", response_model=EmailVerificationStatusResponse, status_code=status.HTTP_200_OK)
async def check_email_verification_status(email: str):
    """
    **역할**: 특정 이메일의 인증 상태를 조회합니다.\n
    **사용처**: 프론트엔드에서 이메일 인증 완료 여부를 확인할 때 사용됩니다.\n
    **권한**: 없음 (인증 불필요)\n

    **Args**:
    - `email` (str): 확인할 이메일 주소.

    **Returns**:
    - `EmailVerificationStatusResponse`: 이메일 인증 상태 정보.
    """
    try:
        verified = await is_email_verified(email)
        if verified:
            return EmailVerificationStatusResponse(
                email=email,
                verified=True,
                message="이메일이 인증되었습니다."
            )
        else:
            return EmailVerificationStatusResponse(
                email=email,
                verified=False,
                message="이메일이 아직 인증되지 않았습니다."
            )
    except Exception as e:
        logger.exception("이메일 인증 상태 조회 중 오류: %s", str(e))
        raise HTTPException(status_code=500, detail="서버 오류")


@router.get("/email/verify-sse/{email}")
async def email_verification_sse(email: str):
    """
    **역할**: SSE(Server-Sent Events)를 통해 이메일 인증 완료를 실시간으로 프론트엔드에 알립니다.\n
    **사용처**: 프론트엔드가 이 엔드포인트에 연결하면, 이메일 인증이 완료될 때까지 기다렸다가\n
              인증 완료 시 이벤트를 보냅니다.\n
    **권한**: 없음 (인증 불필요)\n

    **Args**:
    - `email` (str): 모니터링할 이메일 주소.

    **Returns**:
    - SSE 스트림 (인증 완료 시 이벤트 발송).
    """
    return StreamingResponse(
        email_verification_sse_stream(email),
        media_type="text/event-stream"
    )


@router.patch("/password", response_model=SimpleMessage, status_code=status.HTTP_200_OK)
async def change_password(
    body: PasswordChangeRequest,
    current_user: DBUser = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """
    **역할**: 현재 로그인된 사용자의 비밀번호를 변경합니다.\n
    **사용처**: 사용자가 마이페이지 등에서 비밀번호를 변경할 때 사용됩니다.\n
    **권한**: 로그인된 사용자 (Bearer Token 필요)\n

    **Args**:
    - `body` (PasswordChangeRequest): 비밀번호 변경 요청 데이터.
        - `old_password` (str): 현재 비밀번호.
        - `new_password` (str): 새 비밀번호.
        - `confirm_password` (str): 새 비밀번호 확인.

    **Returns**:
    - `SimpleMessage`: 성공 메시지.

    **Raises**:
    - `HTTPException` (400): 새 비밀번호가 이전 비밀번호와 동일하거나, 공백을 포함하는 경우.
    - `HTTPException` (404): 사용자를 찾을 수 없는 경우.
    - `HTTPException` (500): 서버 오류 발생 시.
    """
    # 간단한 정책 검증
    if body.old_password == body.new_password:
        raise HTTPException(status_code=400, detail="새 비밀번호가 이전 비밀번호와 동일합니다.")
    if " " in body.new_password:
        raise HTTPException(status_code=400, detail="비밀번호에 공백을 사용할 수 없습니다.")

    try:
        await change_user_password(
            db=db,
            user_id=current_user.id,
            old_password=body.old_password,
            new_password=body.new_password,
            confirm_password=body.confirm_password
        )
        logger.info("비밀번호 변경 성공: user_id=%d", current_user.id)
        return {"message": "비밀번호가 변경되었습니다."}
    except Exception as e:
        logger.exception("비밀번호 변경 실패: user_id=%s, error=%s", getattr(current_user, "id", "-"), str(e))
        if isinstance(e, ValueError):
            raise HTTPException(status_code=404, detail="User not found")
        raise


@router.post("/refresh", response_model=Token)
async def refresh_token(request: RefreshTokenRequest, db: AsyncSession = Depends(get_db)):
    """
    **역할**: 리프레시 토큰을 사용하여 새로운 액세스 토큰을 발급합니다.\n
    **사용처**: 액세스 토큰이 만료되었을 때, 사용자 재인증 없이 새로운 액세스 토큰을 얻기 위해 사용됩니다.\n
    **권한**: 없음 (유효한 리프레시 토큰 필요)\n

    **Args**:
    - `request` (RefreshTokenRequest): 리프레시 토큰을 포함하는 요청 바디.
        - `refresh_token` (str): 사용자에게 발급된 리프레시 토큰.

    **Returns**:
    - `Token`: 새로운 액세스 토큰과 리프레시 토큰을 포함하는 응답 객체.

    **Raises**:
    - `HTTPException` (401): 유효하지 않거나 만료된 리프레시 토큰인 경우.
    - `HTTPException` (500): 서버 오류 발생 시.
    """
    try:
        result = await refresh_access_token(db=db, refresh_token_str=request.refresh_token)
        return Token(access_token=result["access_token"], refresh_token=result["refresh_token"])
    except Exception as e:
        logger.exception("토큰 리프레시 중 오류 발생: %s", str(e))
        raise
