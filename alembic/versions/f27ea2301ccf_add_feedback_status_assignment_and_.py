"""add feedback status assignment and timestamp

Revision ID: f27ea2301ccf
Revises: b792efd91b38
Create Date: 2026-12-18 11:44:13.186050

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'f27ea2301ccf'
down_revision: Union[str, Sequence[str], None] = 'b792efd91b38'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column(
        'feedbacks',
        sa.Column(
            'status',
            sa.String(length=20),
            server_default=sa.text("'Pending'"),
            nullable=False
        )
    )

    op.add_column(
        'feedbacks',
        sa.Column(
            'assigned_to',
            sa.Integer(),
            nullable=True
        )
    )

    op.add_column(
        'feedbacks',
        sa.Column(
            'created_at',
            sa.DateTime(timezone=True),
            server_default=sa.text('CURRENT_TIMESTAMP'),
            nullable=False
        )
    )

    op.create_foreign_key(
        'fk_feedbacks_assigned_to_employees',
        'feedbacks',
        'employees',
        ['assigned_to'],
        ['id']
    )


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_constraint(
        'fk_feedbacks_assigned_to_employees',
        'feedbacks',
        type_='foreignkey'
    )

    op.drop_column('feedbacks', 'created_at')
    op.drop_column('feedbacks', 'assigned_to')
    op.drop_column('feedbacks', 'status')
