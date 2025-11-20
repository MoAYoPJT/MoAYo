"""add_is_liked_to_post_likes_and_comment_likes

Revision ID: 001_add_is_liked
Revises: 
Create Date: 2025-01-18 00:00:00.000000

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '001_add_is_liked'
down_revision: Union[str, None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    # post_likes 테이블에 is_liked, updated_at 컬럼 추가
    op.add_column('post_likes', sa.Column('is_liked', sa.Boolean(), nullable=False, server_default='true'))
    op.add_column('post_likes', sa.Column('updated_at', sa.DateTime(timezone=True), server_default=sa.text('CURRENT_TIMESTAMP'), nullable=False))
    
    # comment_likes 테이블에 is_liked, updated_at 컬럼 추가
    op.add_column('comment_likes', sa.Column('is_liked', sa.Boolean(), nullable=False, server_default='true'))
    op.add_column('comment_likes', sa.Column('updated_at', sa.DateTime(timezone=True), server_default=sa.text('CURRENT_TIMESTAMP'), nullable=False))
    
    # 기존 데이터는 모두 is_liked=True로 설정 (이미 좋아요가 있는 상태이므로)


def downgrade() -> None:
    # 컬럼 제거
    op.drop_column('comment_likes', 'updated_at')
    op.drop_column('comment_likes', 'is_liked')
    op.drop_column('post_likes', 'updated_at')
    op.drop_column('post_likes', 'is_liked')

