"""expand for message

Revision ID: 98e77c25366b
Revises: 80c22af3a328
Create Date: 2026-12-20 12:51:54.007225

"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa

# revision identifiers, used by Alembic.
revision: str = "98e77c25366b"
down_revision: Union[str, None] = "80c22af3a328"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column("log_events", sa.Column("raw_message", sa.String(), nullable=True))


def downgrade() -> None:
    op.drop_column("log_events", "raw_message")
