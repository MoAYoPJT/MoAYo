"""
사용자 관련 모델
인증(User)은 src/auth/models.py 의 User 를 그대로 사용합니다.
Image 모델을 추가합니다.
"""
from typing import Optional, TYPE_CHECKING
from sqlalchemy import BigInteger, Integer, String, ForeignKey, DateTime, func
from sqlalchemy.orm import Mapped, mapped_column, relationship
from src.db.base import Base
from src.auth.models import User as DBUser

if TYPE_CHECKING:
    pass

__all__ = ["User", "Image"]


class Image(Base):
    """
    이미지 모델
    이미지 URL과 S3 키(경로)를 관리합니다.
    """
    __tablename__ = "images"

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True, autoincrement=True, index=True)
    user_id: Mapped[Optional[int]] = mapped_column(
        Integer,
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=True,
        index=True,
        comment="사용자 ID (프로필 사진 등 사용자 관련 이미지)"
    )
    image_url: Mapped[Optional[str]] = mapped_column(
        String(255),
        nullable=True,
        comment="이미지 URL (공개 URL 또는 presigned URL)"
    )
    image_path: Mapped[Optional[str]] = mapped_column(
        String(255),
        nullable=True,
        comment="이미지 S3 키 (경로, 예: profiles/123/image.jpg)"
    )
    created_at: Mapped[DateTime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
        comment="생성 시각"
    )
    updated_at: Mapped[Optional[DateTime]] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        comment="수정 시각"
    )

    # Relationship
    user: Mapped[Optional[DBUser]] = relationship("User", back_populates="images", foreign_keys=[user_id])

# User는 auth/models.py에서 import
User = DBUser
