"""Create livros table.

Revision ID: 20261207_1800
Revises:
Create Date: 2026-12-07 18:00:00

"""

from typing import Sequence, Union

import sqlalchemy as sa
from alembic import op

revision: str = '20261207_1800'
down_revision: Union[str, None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        'livros',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('titulo', sa.Text(), nullable=False),
        sa.Column('autor', sa.Text(), nullable=False),
        sa.Column('isbn', sa.Text(), nullable=False),
        sa.Column('ano_publicacao', sa.Integer(), nullable=False),
        sa.PrimaryKeyConstraint('id'),
        sqlite_autoincrement=True,
    )


def downgrade() -> None:
    op.drop_table('livros')
