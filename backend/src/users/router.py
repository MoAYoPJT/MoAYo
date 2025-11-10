"""
사용자 관련 라우터
"""
import logging
from typing import Optional

from fastapi import APIRouter, Depends, HTTPException, status, UploadFile, File, Form
from pydantic import BaseModel
from sqlalchemy.ext.asyncio import AsyncSession

from ..database import get_db
from ..auth.schemas import User, UserLogin
from ..auth.dependencies import get_current_user, bearer_scheme
from .service import (
    authenticate_user,
    logout_user,
    delete_user_account,
    upload_profile_image_service,
    delete_profile_image_service,
    update_user_profile_and_image
)
from .schemas import (
    LoginResponse,
    UserProfileResponse,
    UserUpdateRequest,
    ProfileImageUploadResponse,
)

# 로거 설정
logger = logging.getLogger(__name__)

router = APIRouter()

@router.post("/login", response_model=LoginResponse)
async def login(user: UserLogin, db: AsyncSession = Depends(get_db)):
    """
    **역할**: 사용자 로그인을 처리하고 인증 토큰을 발급합니다.\n
    **사용처**: 사용자가 이메일과 비밀번호를 사용하여 로그인할 때 호출됩니다.\n
    **권한**: 없음 (인증 불필요)\n

    **Args**:
    - `user` (UserLogin): 사용자 로그인 정보 (이메일, 비밀번호).

    **Returns**:
    - `LoginResponse`: 액세스 토큰, 리프레시 토큰, 사용자 이름, 지역을 포함하는 응답 객체.

    **Raises**:
    - `HTTPException` (401): 사용자 이름 또는 비밀번호가 올바르지 않은 경우.
    - `HTTPException` (500): 서버 오류 발생 시.
    """
    try:
        return await authenticate_user(user, db)
    except Exception as e:
        logger.exception("사용자 %s 로그인 중 예상치 못한 오류 발생: %s", getattr(user, "email", "-"), str(e))
        raise


@router.get("/logout")
async def logout(
    current_user: User = Depends(get_current_user), # User 스키마 사용
    token: str = Depends(bearer_scheme),
    db: AsyncSession = Depends(get_db)
):
    """
    **역할**: 현재 로그인된 사용자를 로그아웃 처리하고 관련 토큰을 무효화합니다.\n
    **사용처**: 사용자가 로그아웃을 요청할 때 호출됩니다.\n
    **권한**: 로그인된 사용자 (Bearer Token 필요)\n

    **Args**:
    - `token` (str): 현재 사용 중인 액세스 토큰.

    **Returns**:
    - `dict`: 로그아웃 성공 메시지.

    **Raises**:
    - `HTTPException` (401): 인증 토큰이 없거나 유효하지 않은 경우.
    - `HTTPException` (500): 서버 오류 발생 시.
    """
    await logout_user(db, current_user.id, token)
    return {"message": "로그아웃 되었습니다."}

# 변경 로직

@router.get("/me", status_code=status.HTTP_200_OK, response_model=UserProfileResponse)
async def read_users_me(
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """
    **역할**: 현재 로그인된 사용자의 프로필 정보를 조회합니다.\n
    **사용처**: 마이페이지 등에서 사용자 본인의 정보를 표시할 때 사용됩니다.\n
    **권한**: 로그인된 사용자 (Bearer Token 필요)\n

    **Args**:

    **Returns**:
    - `UserProfileResponse`: 사용자 프로필 정보.

    **Raises**:
    - `HTTPException` (401): 인증 토큰이 없거나 유효하지 않은 경우.
    - `HTTPException` (500): 서버 오류 발생 시.
    """
    try:
        from .service import update_user_profile
        payload = UserUpdateRequest()
        updated = await update_user_profile(db=db, user_id=current_user.id, payload=payload)
        return updated
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="사용자 정보를 조회하는 중 오류가 발생했습니다."
        )


@router.patch("/me", status_code=status.HTTP_200_OK, response_model=UserProfileResponse)
async def update_me(
    # 멀티파트 폼: 텍스트는 Form, 파일은 File
    username: Optional[str] = Form(None),
    bio: Optional[str] = Form(None),
    email_opt_in: Optional[bool] = Form(None),
    location: Optional[str] = Form(None),
    delete_profile_image: Optional[bool] = Form(None),
    image: Optional[UploadFile] = File(None, description="프로필 사진 이미지 파일"),
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """
    **역할**: 현재 로그인된 사용자의 프로필 정보 및 프로필 이미지를 업데이트합니다.\n
    **사용처**: 마이페이지 등에서 사용자 본인의 프로필 정보를 수정할 때 사용됩니다.\n
    **권한**: 로그인된 사용자 (Bearer Token 필요)\n

    **Args**:
    - `username` (str, optional): 변경할 사용자 이름.
    - `bio` (str, optional): 변경할 자기소개.
    - `email_opt_in` (bool, optional): 이메일 수신 동의 여부.
    - `location` (str, optional): 변경할 지역 정보.
    - `delete_profile_image` (bool, optional): 프로필 이미지 삭제 여부. `True`인 경우 현재 프로필 이미지를 삭제합니다.
    - `image` (UploadFile, optional): 새로 업로드할 프로필 이미지 파일.

    **Returns**:
    - `UserProfileResponse`: 업데이트된 사용자 프로필 정보.

    **Raises**:
    - `HTTPException` (400): 이미지 파일이 아니거나 파일 크기 제한을 초과하는 경우.
    - `HTTPException` (404): 사용자를 찾을 수 없는 경우.
    - `HTTPException` (401): 인증 토큰이 없거나 유효하지 않은 경우.
    - `HTTPException` (500): 서버 오류 발생 시.
    """
    try:
        payload = UserUpdateRequest(
            username=username,
            bio=bio,
            email_opt_in=email_opt_in,
            location=location,
            delete_profile_image=delete_profile_image,
        )
        updated = await update_user_profile_and_image(
            db=db,
            user_id=current_user.id,
            payload=payload,
            image_file=image,
        )
        return updated

    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="사용자 정보 업데이트 중 오류가 발생했습니다."
        )


class SimpleMessage(BaseModel):
    message: str


@router.delete("/me", response_model=SimpleMessage, status_code=status.HTTP_200_OK)
async def delete_me(
    current_user: User = Depends(get_current_user),
    token: str = Depends(bearer_scheme),
    db: AsyncSession = Depends(get_db),
):
    """
    **역할**: 현재 로그인된 사용자의 계정을 삭제합니다.\n
    **사용처**: 사용자가 회원 탈퇴를 요청할 때 호출됩니다.\n
    **권한**: 로그인된 사용자 (Bearer Token 필요)\n

    **Args**:

    **Returns**:
    - `SimpleMessage`: 계정 삭제 성공 메시지.

    **Raises**:
    - `HTTPException` (404): 사용자를 찾을 수 없는 경우.
    - `HTTPException` (401): 인증 토큰이 없거나 유효하지 않은 경우.
    - `HTTPException` (500): 서버 오류 발생 시.
    """
    try:
        await delete_user_account(db=db, user_id=current_user.id, access_token=token)
        logger.info("DELETE /me 성공: user_id=%d", current_user.id)
        return {"message": "계정이 삭제되었습니다."}
    except ValueError:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    except Exception as e:
        logger.exception("계정 삭제 실패: user_id=%s, error=%s", current_user.id, str(e))
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="계정 삭제 중 오류가 발생했습니다.")


@router.post(
    "/me/profile-image",
    response_model=ProfileImageUploadResponse,
    status_code=status.HTTP_200_OK,
)
async def upload_profile_image(
    current_user: User = Depends(get_current_user),
    file: UploadFile = File(..., description="프로필 사진 이미지 파일"),
    db: AsyncSession = Depends(get_db),
):
    """
    **역할**: 현재 로그인된 사용자의 프로필 이미지를 S3에 업로드하고, 관련 정보를 데이터베이스에 저장합니다.\n
    **사용처**: 사용자가 프로필 이미지를 변경하거나 새로 등록할 때 사용됩니다.\n
    **권한**: 로그인된 사용자 (Bearer Token 필요)\n

    **Args**:
    - `file` (UploadFile): 업로드할 이미지 파일.

    **Returns**:
    - `ProfileImageUploadResponse`: 업로드된 이미지의 Presigned URL과 S3 키를 포함하는 응답 객체.

    **Raises**:
    - `HTTPException` (400): 이미지 파일이 아니거나 파일 크기 제한을 초과하는 경우.
    - `HTTPException` (404): 사용자를 찾을 수 없는 경우.
    - `HTTPException` (401): 인증 토큰이 없거나 유효하지 않은 경우.
    - `HTTPException` (500): 서버 오류 발생 시.
    """
    try:
        # 이미지 파일 검증 (선택사항)
        if file.content_type and not file.content_type.startswith('image/'):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="이미지 파일만 업로드 가능합니다."
            )

        # 파일 크기 제한 (선택사항, 예: 5MB)
        file_content = await file.read()
        if len(file_content) > 5 * 1024 * 1024:  # 5MB
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="파일 크기는 5MB를 초과할 수 없습니다."
            )

        # 파일 객체를 BytesIO로 변환
        from io import BytesIO
        file_obj = BytesIO(file_content)

        # 업로드 서비스 호출
        result = await upload_profile_image_service(
            db=db,
            user_id=current_user.id,
            file_obj=file_obj,
            filename=file.filename,
        )

        logger.info(f"프로필 사진 업로드 API 성공: user_id={current_user.id}")
        return result

    except HTTPException:
        raise
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e)
        )
    except Exception as e:
        logger.exception(f"프로필 사진 업로드 API 실패: user_id={current_user.id} - {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="프로필 사진 업로드 중 오류가 발생했습니다."
        )

@router.delete(
    "/me/profile-image",
    status_code=status.HTTP_200_OK,
)
async def delete_profile_image(
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """
    **역할**: 현재 로그인된 사용자의 프로필 이미지를 삭제합니다.\n
    **사용처**: 사용자가 프로필 이미지를 삭제할 때 사용됩니다.\n
    **권한**: 로그인된 사용자 (Bearer Token 필요)\n

    **Args**:

    **Returns**:
    - `dict`: 삭제 결과 메시지.

    **Raises**:
    - `HTTPException` (404): 사용자를 찾을 수 없는 경우.
    - `HTTPException` (401): 인증 토큰이 없거나 유효하지 않은 경우.
    - `HTTPException` (500): 서버 오류 발생 시.
    """
    try:
        success = await delete_profile_image_service(db=db, user_id=current_user.id)

        if success:
            logger.info(f"프로필 사진 삭제 API 성공: user_id={current_user.id}")
            return {"message": "프로필 사진이 삭제되었습니다."}
        else:
            return {"message": "삭제할 프로필 사진이 없습니다."}

    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e)
        )
    except Exception as e:
        logger.exception(f"프로필 사진 삭제 API 실패: user_id={current_user.id} - {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="프로필 사진 삭제 중 오류가 발생했습니다."
        )
