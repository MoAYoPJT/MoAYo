"""
커뮤니티 관련 모델
"""
from typing import Optional, TYPE_CHECKING

from sqlalchemy import Integer, String, DateTime, func, Boolean, ForeignKey, BigInteger, Text, PrimaryKeyConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.db.base import Base

if TYPE_CHECKING:
    from src.auth.models import User
    from src.announcements.models import Announcement

__all__ = ["Topic", "Post", "Comment", "PostLike", "CommentLike", "PostAttachment", "TopicInterest"]

class Topic(Base):
    """
    주제 모델
    """
    __tablename__ = "topics"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True, index=True)
    name: Mapped[str] = mapped_column(String(100), nullable=False, unique=True, comment="주제명")

    # Relationships
    posts: Mapped[list["Post"]] = relationship("Post", back_populates="topic", cascade="all, delete-orphan")
    interests: Mapped[list["TopicInterest"]] = relationship("TopicInterest", back_populates="topic", cascade="all, delete-orphan")


class Post(Base):
    """
    게시글 모델
    """
    __tablename__ = "posts"

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True, autoincrement=True, index=True)
    topic_id: Mapped[int] = mapped_column(Integer, ForeignKey("topics.id"), nullable=False, index=True)
    user_id: Mapped[int] = mapped_column(Integer, ForeignKey("users.id"), nullable=False, index=True)
    title: Mapped[str] = mapped_column(String(200), nullable=False, comment="제목")
    content: Mapped[str] = mapped_column(Text, nullable=False, comment="내용")
    image_url: Mapped[Optional[str]] = mapped_column(String(500), comment="이미지 URL/임베드")
    created_at: Mapped[DateTime] = mapped_column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at: Mapped[DateTime] = mapped_column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    likes_count: Mapped[int] = mapped_column(Integer, default=0, nullable=False, comment="좋아요 수")
    comments_count: Mapped[int] = mapped_column(Integer, default=0, nullable=False, comment="댓글 수")
    views_count: Mapped[int] = mapped_column(Integer, default=0, nullable=False, comment="조회 수")
    is_notice: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False, comment="공지글 여부")
    is_edited: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False, comment="수정 여부")
    announcement_id: Mapped[Optional[int]] = mapped_column(
        BigInteger,
        ForeignKey("announcements.id"),
        nullable=True,
        index=True,
        comment="연결된 공지사항 ID"
    )

    # Relationships
    topic: Mapped["Topic"] = relationship("Topic", back_populates="posts")
    user: Mapped["User"] = relationship("User", back_populates="posts")
    announcement: Mapped[Optional["Announcement"]] = relationship("Announcement", back_populates="posts")
    comments: Mapped[list["Comment"]] = relationship("Comment", back_populates="post", cascade="all, delete-orphan")
    likes: Mapped[list["PostLike"]] = relationship("PostLike", back_populates="post", cascade="all, delete-orphan")
    attachments: Mapped[list["PostAttachment"]] = relationship("PostAttachment", back_populates="post", cascade="all, delete-orphan")


class Comment(Base):
    """
    댓글 모델
    """
    __tablename__ = "comments"

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True, autoincrement=True, index=True)
    post_id: Mapped[int] = mapped_column(BigInteger, ForeignKey("posts.id"), nullable=False, index=True)
    user_id: Mapped[int] = mapped_column(Integer, ForeignKey("users.id"), nullable=False, index=True)
    content: Mapped[str] = mapped_column(String(500), nullable=False, comment="내용 (500자)")
    created_at: Mapped[DateTime] = mapped_column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at: Mapped[DateTime] = mapped_column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    likes_count: Mapped[int] = mapped_column(Integer, default=0, nullable=False, comment="좋아요 수")
    parent_comment_id: Mapped[Optional[int]] = mapped_column(BigInteger, ForeignKey("comments.id"), index=True, comment="답글일 경우")

    # Relationships
    post: Mapped["Post"] = relationship("Post", back_populates="comments")
    user: Mapped["User"] = relationship("User", back_populates="comments")
    parent_comment: Mapped[Optional["Comment"]] = relationship("Comment", remote_side=[id], back_populates="replies")
    replies: Mapped[list["Comment"]] = relationship("Comment", back_populates="parent_comment", cascade="all, delete-orphan")
    likes: Mapped[list["CommentLike"]] = relationship("CommentLike", back_populates="comment", cascade="all, delete-orphan")


class PostLike(Base):
    """
    게시글 좋아요 모델
    """
    __tablename__ = "post_likes"

    post_id: Mapped[int] = mapped_column(BigInteger, ForeignKey("posts.id"), primary_key=True)
    user_id: Mapped[int] = mapped_column(Integer, ForeignKey("users.id"), primary_key=True)
    is_liked: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False, comment="좋아요 여부 (최초 생성 시 True, 취소 시 False)")
    created_at: Mapped[DateTime] = mapped_column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at: Mapped[DateTime] = mapped_column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), nullable=False)

    # Relationships
    post: Mapped["Post"] = relationship("Post", back_populates="likes")
    user: Mapped["User"] = relationship("User", back_populates="post_likes")

    __table_args__ = (PrimaryKeyConstraint('post_id', 'user_id'),)


class CommentLike(Base):
    """
    댓글 좋아요 모델
    """
    __tablename__ = "comment_likes"

    comment_id: Mapped[int] = mapped_column(BigInteger, ForeignKey("comments.id"), primary_key=True)
    user_id: Mapped[int] = mapped_column(Integer, ForeignKey("users.id"), primary_key=True)
    is_liked: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False, comment="좋아요 여부 (최초 생성 시 True, 취소 시 False)")
    created_at: Mapped[DateTime] = mapped_column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at: Mapped[DateTime] = mapped_column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), nullable=False)

    # Relationships
    comment: Mapped["Comment"] = relationship("Comment", back_populates="likes")
    user: Mapped["User"] = relationship("User", back_populates="comment_likes")

    __table_args__ = (PrimaryKeyConstraint('comment_id', 'user_id'),)


class PostAttachment(Base):
    """
    게시글 첨부파일 모델
    게시글에 첨부된 파일들을 관리합니다. (이미지, 문서 등)
    """
    __tablename__ = "post_attachments"

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True, autoincrement=True, index=True)
    post_id: Mapped[int] = mapped_column(BigInteger, ForeignKey("posts.id"), nullable=False, index=True)
    file_url: Mapped[str] = mapped_column(String(500), nullable=False, comment="파일 S3 URL")
    filename: Mapped[str] = mapped_column(String(255), comment="원본 파일명")
    file_type: Mapped[str] = mapped_column(String(50), nullable=False, default="image", comment="파일 유형 (image, document, etc.)")
    content_type: Mapped[str] = mapped_column(String(100), comment="MIME 타입")
    file_size: Mapped[int] = mapped_column(Integer, comment="파일 크기 (bytes)")
    created_at: Mapped[DateTime] = mapped_column(DateTime(timezone=True), server_default=func.now(), nullable=False)

    # Relationships
    post: Mapped["Post"] = relationship("Post", back_populates="attachments")

class TopicInterest(Base):
    """
    주제 관심 모델 (사용자가 관심있는 주제)
    """
    __tablename__ = "topic_interests"

    topic_id: Mapped[int] = mapped_column(Integer, ForeignKey("topics.id"), primary_key=True)
    user_id: Mapped[int] = mapped_column(Integer, ForeignKey("users.id"), primary_key=True)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False, comment="활성화 여부")
    created_at: Mapped[DateTime] = mapped_column(DateTime(timezone=True), server_default=func.now(), nullable=False)

    # Relationships
    topic: Mapped["Topic"] = relationship("Topic", back_populates="interests")
    user: Mapped["User"] = relationship("User", back_populates="topic_interests")

    __table_args__ = (PrimaryKeyConstraint('topic_id', 'user_id'),)
