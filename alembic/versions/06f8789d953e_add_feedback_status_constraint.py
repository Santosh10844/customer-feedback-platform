"""add feedback status constraint

Revision ID: 06f8789d953e
Revises: 4271d61f57d6
Create Date: 2026-12-19 11:28:45.357132

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '06f8789d953e'
down_revision: Union[str, Sequence[str], None] = '4271d61f57d6'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None

def upgrade() -> None:
    op.create_check_constraint(
        'check_feedback_status',
        'feedbacks',
        "status IN ('Pending', 'In Progress', 'Resolved')"
    )


def downgrade() -> None:
    op.drop_constraint(
        'check_feedback_status',
        'feedbacks',
        type_='check'
    )
