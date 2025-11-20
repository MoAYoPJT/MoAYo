"""
인증 관련 유틸리티 함수
"""
from datetime import datetime, timezone
import hmac, hashlib

from .config import password_hash
from .config import SECRET_KEY

def verify_password(plain_password, hashed_password):
    """
    입력된 비밀번호와 해시된 비밀번호가 일치하는지 확인합니다.

    :param plain_password: 입력된 비밀번호
    :param hashed_password: 해시된 비밀번호
    :return: 일치 여부
    """
    return password_hash.verify(plain_password, hashed_password)

def get_password_hash(password):
    """
    비밀번호를 해시합니다.

    :param password: 해시할 비밀번호
    :return: 해시된 비밀번호
    """
    return password_hash.hash(password)

def now_utc() -> datetime:
    return datetime.now(timezone.utc)

def token_fingerprint(token: str) -> str:
    # 조회/인덱스용 결정적 식별자
    return hmac.new(SECRET_KEY.encode(), token.encode(), hashlib.sha256).hexdigest()


"""
이메일 인증 HTML 템플릿
- 인증 완료
- 인증 실패
- 서버 오류
"""

def get_email_verification_success_html(email: str) -> str:
    """이메일 인증 성공 HTML 템플릿"""
    return f"""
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


def get_email_verification_error_html() -> str:
    """이메일 인증 실패 HTML 템플릿"""
    return """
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


def get_server_error_html() -> str:
    """서버 오류 HTML 템플릿"""
    return """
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


def get_password_reset_ready_html() -> str:
    """비밀번호 재설정 준비 완료 HTML 템플릿"""
    return """
    <!DOCTYPE html>
    <html lang="ko">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>비밀번호 재설정</title>
        <style>
            * {
                margin: 0;
                padding: 0;
                box-sizing: border-box;
            }

            body {
                font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', 'Roboto', 'Oxygen', 'Ubuntu', 'Cantarell', sans-serif;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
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

            .success-icon {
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

            .instruction {
                color: #999;
                font-size: 14px;
                margin-top: 25px;
                padding-top: 25px;
                border-top: 1px solid #eee;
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
            <div class="success-icon">✓</div>
            <h1>비밀번호 재설정 준비 완료</h1>
            <p class="message">비밀번호 재설정이 준비되었습니다.</p>
            <p class="instruction">새 비밀번호를 입력하여 재설정을 완료해주세요.</p>

            <div class="footer">
                <p>이 창을 닫고 비밀번호 재설정 페이지로 돌아가주세요.</p>
            </div>
        </div>
    </body>
    </html>
    """


def get_password_reset_error_html() -> str:
    """비밀번호 재설정 오류 HTML 템플릿"""
    return """
    <!DOCTYPE html>
    <html lang="ko">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>비밀번호 재설정 실패</title>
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
            <h1>비밀번호 재설정 실패</h1>
            <p class="message">죄송합니다. 비밀번호 재설정에 실패했습니다.</p>
            <div class="error-details">
                <strong>오류 정보:</strong><br>
                링크가 유효하지 않거나 만료되었을 수 있습니다.<br>
                다시 비밀번호 재설정을 요청해주세요.
            </div>
            <p class="instruction">로그인 페이지로 돌아가서 다시 시도해주세요.</p>

            <div class="footer">
                <p>이 창을 닫고 로그인 페이지로 돌아가주세요.</p>
            </div>
        </div>
    </body>
    </html>
    """


def get_email_verification_email_body(confirmation_url: str, verification_code_expire_minutes: int) -> str:
    """회원가입 이메일 인증 이메일 본문"""
    return f"""
    <html>
        <body style="font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; line-height: 1.6; color: #333;">
            <div style="max-width: 600px; margin: 0 auto; padding: 20px;">
                <!-- Header -->
                <div style="text-align: center; padding-bottom: 30px; border-bottom: 2px solid #f0f0f0;">
                    <h1 style="color: #333; margin: 0; font-size: 28px;">이메일 인증</h1>
                </div>

                <!-- Main Content -->
                <div style="padding: 30px 0;">
                    <p style="font-size: 16px; margin-bottom: 10px;">안녕하세요!</p>
                    <p style="font-size: 16px; margin-bottom: 30px;">
                        회원가입을 완료하기 위해 아래 버튼을 클릭해주세요.
                    </p>

                    <!-- Button -->
                    <div style="text-align: center; margin: 40px 0;">
                        <a href="{confirmation_url}" style="
                            display: inline-block;
                            background-color: #FF8C00;
                            color: white;
                            padding: 16px 40px;
                            text-decoration: none;
                            border-radius: 8px;
                            font-size: 18px;
                            font-weight: bold;
                            transition: background-color 0.3s ease;
                            box-shadow: 0 4px 6px rgba(255, 140, 0, 0.3);
                        " onmouseover="this.style.backgroundColor='#E67E00'" onmouseout="this.style.backgroundColor='#FF8C00'">
                            인증 완료하기
                        </a>
                    </div>

                    <!-- Link -->
                    <p style="font-size: 14px; color: #666; margin: 30px 0;">
                        버튼이 작동하지 않으면 아래 링크를 복사하여 주소창에 붙여넣으세요:
                    </p>
                    <p style="font-size: 12px; color: #0066cc; word-break: break-all; background-color: #f5f5f5; padding: 15px; border-radius: 5px; margin-bottom: 30px;">
                        {confirmation_url}
                    </p>

                    <!-- Info -->
                    <div style="background-color: #fff3e0; border-left: 4px solid #FF8C00; padding: 15px; margin: 30px 0; border-radius: 4px;">
                        <p style="font-size: 14px; margin: 0; color: #333;">
                            <strong>⏰ 유효 기간:</strong> 이 링크는 <strong>{verification_code_expire_minutes}분</strong>간 유효합니다.
                        </p>
                        <p style="font-size: 14px; margin: 10px 0 0 0; color: #333;">
                            <strong>🔒 보안:</strong> 이 링크를 다른 사람과 공유하지 마세요.
                        </p>
                    </div>
                </div>

                <!-- Footer -->
                <div style="padding-top: 30px; border-top: 2px solid #f0f0f0; text-align: center; color: #999; font-size: 12px;">
                    <p style="margin: 10px 0;">이 메일은 자동 발송되었습니다. 회신하지 않으셔도 됩니다.</p>
                    <p style="margin: 5px 0;">© 2025 서비스. 모든 권리 보유.</p>
                </div>
            </div>
        </body>
    </html>
    """


def get_password_reset_email_body(reset_url: str, verification_code_expire_minutes: int) -> str:
    """비밀번호 재설정 이메일 본문"""
    return f"""
    <html>
        <body style="font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; line-height: 1.6; color: #333;">
            <div style="max-width: 600px; margin: 0 auto; padding: 20px;">
                <div style="text-align: center; padding-bottom: 30px; border-bottom: 2px solid #f0f0f0;">
                    <h1 style="color: #333; margin: 0; font-size: 28px;">비밀번호 재설정</h1>
                </div>

                <div style="padding: 30px 0;">
                    <p style="font-size: 16px; margin-bottom: 10px;">안녕하세요!</p>
                    <p style="font-size: 16px; margin-bottom: 30px;">
                        비밀번호를 재설정하기 위해 아래 버튼을 클릭해주세요.
                    </p>

                    <div style="text-align: center; margin: 40px 0;">
                        <a href="{reset_url}" style="
                            display: inline-block;
                            background-color: #FF8C00;
                            color: white;
                            padding: 16px 40px;
                            text-decoration: none;
                            border-radius: 8px;
                            font-size: 18px;
                            font-weight: bold;
                            transition: background-color 0.3s ease;
                            box-shadow: 0 4px 6px rgba(255, 140, 0, 0.3);
                        " onmouseover="this.style.backgroundColor='#E67E00'" onmouseout="this.style.backgroundColor='#FF8C00'">
                            비밀번호 재설정하기
                        </a>
                    </div>

                    <p style="font-size: 14px; color: #666; margin: 30px 0;">
                        버튼이 작동하지 않으면 아래 링크를 복사하여 주소창에 붙여넣으세요:
                    </p>
                    <p style="font-size: 12px; color: #0066cc; word-break: break-all; background-color: #f5f5f5; padding: 15px; border-radius: 5px; margin-bottom: 30px;">
                        {reset_url}
                    </p>

                    <div style="background-color: #fff3e0; border-left: 4px solid #FF8C00; padding: 15px; margin: 30px 0; border-radius: 4px;">
                        <p style="font-size: 14px; margin: 0; color: #333;">
                            <strong>⏰ 유효 기간:</strong> 이 링크는 <strong>{verification_code_expire_minutes}분</strong>간 유효합니다.
                        </p>
                        <p style="font-size: 14px; margin: 10px 0 0 0; color: #333;">
                            <strong>🔒 보안:</strong> 이 링크를 다른 사람과 공유하지 마세요.
                        </p>
                        <p style="font-size: 14px; margin: 10px 0 0 0; color: #333;">
                            <strong>❓ 요청하지 않으셨나요?</strong> 이 메일을 무시하세요.
                        </p>
                    </div>
                </div>

                <div style="padding-top: 30px; border-top: 2px solid #f0f0f0; text-align: center; color: #999; font-size: 12px;">
                    <p style="margin: 10px 0;">이 메일은 자동 발송되었습니다. 회신하지 않으셔도 됩니다.</p>
                    <p style="margin: 5px 0;">© 2025 서비스. 모든 권리 보유.</p>
                </div>
            </div>
        </body>
    </html>
    """

