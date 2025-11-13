"""
데이터베이스 모델
"""
from typing import Optional, TYPE_CHECKING

from sqlalchemy import Integer, String, DateTime, func, Boolean, ForeignKey, BigInteger
from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.db.base import Base

if TYPE_CHECKING:
    from src.bookmark.models import Bookmark
    from src.keyword.models import Notification, Subscription
    from src.users.models import Image
    from src.community.models import Post, Comment, PostLike, CommentLike, TopicInterest

class User(Base):
    """
    사용자 모델
    """
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    profile_image_id: Mapped[Optional[int]] = mapped_column(BigInteger, ForeignKey('images.id'))
    email: Mapped[str] = mapped_column(String(100), unique=True, index=True, nullable=False)
    password_hash: Mapped[str] = mapped_column(String(255), nullable=False)
    username: Mapped[str] = mapped_column(String(50), unique=True, index=True, nullable=False)
    is_email_verified: Mapped[bool] = mapped_column(Boolean, default=False)
    bio: Mapped[Optional[str]] = mapped_column(String(255))
    role: Mapped[str] = mapped_column(String(20), nullable=False, default='user')
    location: Mapped[Optional[str]] = mapped_column(String(64))
    email_opt_in: Mapped[bool] = mapped_column(Boolean, nullable=False)
    experience_level: Mapped[int] = mapped_column(Integer, default=0, nullable=False, comment="경험치/레벨")
    reliability_score: Mapped[int] = mapped_column(Integer, default=100, nullable=False, comment="신뢰도/매너온도")
    created_at: Mapped[DateTime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    updated_at: Mapped[Optional[DateTime]] = mapped_column(DateTime(timezone=True), onupdate=func.now())

    # Token relationships
    refresh_tokens: Mapped[list["RefreshToken"]] = relationship("RefreshToken", back_populates="user", cascade="all, delete-orphan")

# Bookmark relationships
    bookmarks: Mapped[list["Bookmark"]] = relationship("Bookmark", back_populates="user", cascade="all, delete-orphan")

    # Subscription relationships
    subscriptions: Mapped[list["Subscription"]] = relationship("Subscription", back_populates="user", cascade="all, delete-orphan")

    # Image relationships
    images: Mapped[list["Image"]] = relationship("Image", back_populates="user", cascade="all, delete-orphan", foreign_keys="Image.user_id")
    profile_image: Mapped[Optional["Image"]] = relationship("Image", foreign_keys=[profile_image_id])

    # Keyword subscription relationships
    subscriptions: Mapped[list["Subscription"]] = relationship(
        "Subscription", back_populates="user", cascade="all, delete-orphan"
    )

    # Notification relationships
    notifications: Mapped[list["Notification"]] = relationship(
        "Notification", back_populates="user", cascade="all, delete-orphan"
    )

    # Community relationships
    posts: Mapped[list["Post"]] = relationship("Post", back_populates="user", cascade="all, delete-orphan")
    comments: Mapped[list["Comment"]] = relationship("Comment", back_populates="user", cascade="all, delete-orphan")
    post_likes: Mapped[list["PostLike"]] = relationship("PostLike", back_populates="user", cascade="all, delete-orphan")
    comment_likes: Mapped[list["CommentLike"]] = relationship("CommentLike", back_populates="user", cascade="all, delete-orphan")
    topic_interests: Mapped[list["TopicInterest"]] = relationship("TopicInterest", back_populates="user", cascade="all, delete-orphan")

class RefreshToken(Base):
    """
    리프레시 토큰 모델
    """
    __tablename__ = "refresh_tokens"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    token_hash: Mapped[str] = mapped_column(String(255), unique=True, index=True, nullable=False)
    fingerprint: Mapped[str] = mapped_column(String(64), index=True, unique=True, nullable=False)  # 리프레시 토큰 지문
    user_id: Mapped[int] = mapped_column(Integer, ForeignKey("users.id"), nullable=False)
    expires_at: Mapped[DateTime] = mapped_column(DateTime(timezone=True), nullable=False)
    created_at: Mapped[DateTime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    updated_at: Mapped[Optional[DateTime]] = mapped_column(DateTime(timezone=True), onupdate=func.now())
    is_revoked: Mapped[bool] = mapped_column(Boolean, default=False)

    # Relationship
    user: Mapped[User] = relationship("User", back_populates="refresh_tokens")

class TokenBlacklist(Base):
    """
    무효화된 액세스 토큰 모델
    """
    __tablename__ = "token_blacklist"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    jti: Mapped[str] = mapped_column(String(255), unique=True, index=True, nullable=False)
    expires_at: Mapped[DateTime] = mapped_column(DateTime(timezone=True), nullable=False)
    created_at: Mapped[DateTime] = mapped_column(DateTime(timezone=True), server_default=func.now())

