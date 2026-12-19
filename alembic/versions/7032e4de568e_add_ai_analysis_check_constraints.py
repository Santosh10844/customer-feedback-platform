"""add ai analysis check constraints

Revision ID: 7032e4de568e
Revises: 06f8789d953e
Create Date: 2026-12-19 12:09:25.956961

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '7032e4de568e'
down_revision: Union[str, Sequence[str], None] = '06f8789d953e'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_check_constraint(
        'check_ai_sentiment',
        'ai_analyses',
        "sentiment IN ('Positive', 'Negative', 'Neutral')"
    )

    op.create_check_constraint(
        'check_ai_category',
        'ai_analyses',
        "category IN ('Delivery', 'Product Quality', 'Payment', 'Customer Support', 'App & Technical Issues')"
    )

    op.create_check_constraint(
        'check_ai_priority',
        'ai_analyses',
        "priority IN ('Critical', 'High', 'Normal')"
    )

    op.create_check_constraint(
        'check_ai_final_priority',
        'ai_analyses',
        "final_priority IS NULL OR final_priority IN ('Critical', 'High', 'Normal')"
    )


def downgrade() -> None:
    op.drop_constraint(
        'check_ai_final_priority',
        'ai_analyses',
        type_='check'
    )

    op.drop_constraint(
        'check_ai_priority',
        'ai_analyses',
        type_='check'
    )

    op.drop_constraint(
        'check_ai_category',
        'ai_analyses',
        type_='check'
    )

    op.drop_constraint(
        'check_ai_sentiment',
        'ai_analyses',
        type_='check'
    )
