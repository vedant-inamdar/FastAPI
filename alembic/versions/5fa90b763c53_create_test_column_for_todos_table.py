"""Create test column for todos table

Revision ID: 5fa90b763c53
Revises: 
Create Date: 2025-06-07 17:47:41.061897

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '5fa90b763c53'
down_revision: Union[str, None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    # op.add_column('todos', sa.Column('test', sa.String(), nullable=True)) - Postgres
    #MySQL
    op.add_column('todos', sa.Column('test', sa.String(255), nullable=True))
    pass


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column('todos', 'test')
    pass
