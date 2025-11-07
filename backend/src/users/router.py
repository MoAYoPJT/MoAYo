"""
사용자 관련 라우터
"""
import logging
from typing import Optional
from fastapi import APIRouter, Depends, HTTPException, status, UploadFile, File, Response, Form
from pydantic import BaseModel, Field
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from ..database import get_db
from ..auth.schemas import User, UserLogin, Token
from ..auth.dependencies import get_current_user, bearer_scheme
from ..auth.service import revoke_refresh_token, add_token_to_blacklist
from .service import (
    authenticate_user,
    get_current_user_info,
    logout_user,
    update_user_profile,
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
from .models import Image
from ..aws.s3_service import download_file

# 로거 설정
logger = logging.getLogger(__name__)

router = APIRouter()

@router.post("/login", response_model=LoginResponse)
async def login(user: UserLogin, db: AsyncSession = Depends(get_db)):
    """
    사용자 로그인을 처리하고 액세스 토큰을 반환합니다.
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
    사용자 로그아웃을 처리하고 토큰을 무효화합니다.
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
    현재 로그인된 사용자의 정보를 반환합니다.
    """
    try:
        # 기존 get_current_user_info 재사용하셔도 되고,
        # 필요 시 service의 _build_profile_response를 활용하는 별도 read 서비스로 분리해도 됩니다.
        # 여기서는 간결함을 위해 service의 오케스트레이션을 읽기 전용처럼 재활용하지 않고
        # 기존 로직을 그대로 사용하셨던 함수를 유지하세요.
        from .service import update_user_profile  # (읽기용 별도 함수가 있다면 그걸로 교체)
        # Trick: 빈 payload로 commit 없이 현재 상태 조회 (비권장)
        # → 실제로는 전용 read 서비스/함수를 두는 걸 권장합니다.
        payload = UserUpdateRequest()  # no-op
        # 아래 라인은 기존 read 전용 서비스가 있다면 교체하세요.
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
    단일 엔드포인트(멀티파트)로 프로필/프로필 이미지 업데이트.
    규칙(파일 우선):
      - image가 있으면 교체
      - image가 없고 delete_profile_image=true면 삭제
      - 그 외는 유지
    텍스트 필드는 제공된 값만 부분 업데이트.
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

# @router.get("/me", status_code=status.HTTP_200_OK, response_model=UserProfileResponse)
# async def read_users_me(
#     current_user: User = Depends(get_current_user),
#     db: AsyncSession = Depends(get_db),
# ):
#     """
#     현재 로그인된 사용자의 정보를 반환합니다.

#     Returns:
#         - email: 이메일 주소
#         - username: 사용자 이름
#         - profile_url: 프로필 이미지 Presigned URL (없으면 null)
#         - bio: 상태 메시지 (없으면 null)
#         - email_opt_in: 이메일 수신 동의 여부
#         - location: 지역 정보 (없으면 null)
#     """
#     try:
#         user_info = await get_current_user_info(current_user, db)
#         logger.info("사용자 정보 조회 성공: user_id=%d", current_user.id)
#         return user_info
#     except Exception as e:
#         logger.exception("사용자 정보 조회 실패: user_id=%d, error=%s", current_user.id, str(e))
#         raise HTTPException(
#             status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
#             detail="사용자 정보를 조회하는 중 오류가 발생했습니다."
#         )


# @router.patch("/me", status_code=status.HTTP_200_OK, response_model=UserProfileResponse)
# async def update_me(
#     body: UserUpdateRequest,
#     current_user: User = Depends(get_current_user),
#     db: AsyncSession = Depends(get_db),
# ):
#     """
#     현재 사용자의 정보를 수정합니다. 허용된 필드만 업데이트합니다.
#     """
#     try:
#         updated = await update_user_profile(db=db, user_id=current_user.id, payload=body)
#         logger.info("사용자 정보 업데이트 성공: user_id=%d, updated_keys=%s", current_user.id, [k for k, v in body.model_dump().items() if v is not None])
#         return updated
#     except ValueError:
#         raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
#     except Exception as e:
#         logger.exception("사용자 정보 업데이트 실패: user_id=%s, error=%s", current_user.id, str(e))
#         raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="사용자 정보 업데이트 중 오류가 발생했습니다.")


class SimpleMessage(BaseModel):
    message: str


@router.delete("/me", response_model=SimpleMessage, status_code=status.HTTP_200_OK)
async def delete_me(
    current_user: User = Depends(get_current_user),
    token: str = Depends(bearer_scheme),
    db: AsyncSession = Depends(get_db),
):
    """
    계정 삭제: 인증된 사용자의 계정을 삭제합니다.
    실제 삭제를 수행하고 관련 토큰을 무효화합니다.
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
    프로필 사진을 업로드합니다.

    동작 흐름:
    1. 파일을 S3에 업로드 → S3 키 받기
    2. Image 테이블에 S3 키 저장
    3. User.profile_url에 백엔드 프록시 URL 저장
    4. Presigned URL 생성하여 반환

    Args:
        current_user: 현재 로그인한 사용자
        file: 업로드할 이미지 파일
        db: 데이터베이스 세션

    Returns:
        ProfileImageUploadResponse: 업로드 결과 (presigned URL 포함)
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
    프로필 사진을 삭제합니다.

    Args:
        current_user: 현재 로그인한 사용자
        db: 데이터베이스 세션

    Returns:
        dict: 삭제 결과 메시지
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
