"""phone number column adding for our users table

Revision ID: e8d6cad51a14
Revises:
Create Date: 2026-12-26 17:46:07.066141

"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa

# revision identifiers, used by Alembic.
revision: str = "e8d6cad51a14"
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column("users", sa.Column("phone_number"), sa.String(20), nullable=True)


def downgrade() -> None:
    # op.drop_column("Users", "phone_number")
    """Downgrade schema."""
    pass
