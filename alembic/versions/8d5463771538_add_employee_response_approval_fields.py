"""add employee response approval fields

Revision ID: 8d5463771538
Revises: e4925403d123
Create Date: 2026-12-18 15:50:20.296057

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '8d5463771538'
down_revision: Union[str, Sequence[str], None] = 'e4925403d123'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column(
        'ai_analyses',
        sa.Column('final_response', sa.Text(), nullable=True)
    )

    op.add_column(
        'ai_analyses',
        sa.Column('approved_by', sa.Integer(), nullable=True)
    )

    op.add_column(
        'ai_analyses',
        sa.Column('approved_at', sa.DateTime(timezone=True), nullable=True)
    )

    op.create_foreign_key(
        'fk_ai_analyses_approved_by_employees',
        'ai_analyses',
        'employees',
        ['approved_by'],
        ['id']
    )


def downgrade() -> None:
    op.drop_constraint(
        'fk_ai_analyses_approved_by_employees',
        'ai_analyses',
        type_='foreignkey'
    )

    op.drop_column('ai_analyses', 'approved_at')
    op.drop_column('ai_analyses', 'approved_by')
    op.drop_column('ai_analyses', 'final_response')
