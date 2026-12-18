"""add employee priority override fields

Revision ID: 222977404d4e
Revises: 8d5463771538
Create Date: 2026-12-18 16:48:19.756984

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '222977404d4e'
down_revision: Union[str, Sequence[str], None] = '8d5463771538'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column(
        'ai_analyses',
        sa.Column('final_priority', sa.String(length=20), nullable=True)
    )

    op.add_column(
        'ai_analyses',
        sa.Column('priority_updated_by', sa.Integer(), nullable=True)
    )

    op.create_foreign_key(
        'fk_ai_analyses_priority_updated_by_employees',
        'ai_analyses',
        'employees',
        ['priority_updated_by'],
        ['id']
    )


def downgrade() -> None:
    op.drop_constraint(
        'fk_ai_analyses_priority_updated_by_employees',
        'ai_analyses',
        type_='foreignkey'
    )

    op.drop_column('ai_analyses', 'priority_updated_by')
    op.drop_column('ai_analyses', 'final_priority')
