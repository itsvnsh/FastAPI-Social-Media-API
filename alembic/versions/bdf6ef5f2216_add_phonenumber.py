"""add phonenumber

Revision ID: bdf6ef5f2216
Revises: 29494eab32ca
Create Date: 2026-12-29 13:07:03.016431

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa

# revision identifiers, used by Alembic.
revision: str = 'bdf6ef5f2216'
down_revision: Union[str, Sequence[str], None] = '29494eab32ca'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column('users', sa.Column('phone_number', sa.String(), nullable=True))


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column('users', 'phone_number')
