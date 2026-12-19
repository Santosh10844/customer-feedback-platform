"""add employee role constraint

Revision ID: 4271d61f57d6
Revises: 222977404d4e
Create Date: 2026-12-19 11:00:23.898019

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '4271d61f57d6'
down_revision: Union[str, Sequence[str], None] = '222977404d4e'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_check_constraint(
        'check_employee_role',
        'employees',
        "role IN ('Admin', 'Manager', 'Support')"
    )


def downgrade() -> None:
    op.drop_constraint(
        'check_employee_role',
        'employees',
        type_='check'
    )
