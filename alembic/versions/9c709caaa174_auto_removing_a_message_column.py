"""auto removing a message column

Revision ID: 9c709caaa174
Revises: f62cacfbe6f2
Create Date: 2026-12-24 18:38:02.531307

"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa

# revision identifiers, used by Alembic.
revision: str = "9c709caaa174"
down_revision: Union[str, None] = "f62cacfbe6f2"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.drop_column("log_events", "message")


def downgrade() -> None:
    op.add_column("log_events", sa.Column("message", sa.String(), nullable=True))
    op.execute("UPDATE log_events set message = raw_message where message is NULL")
    op.alter_column("log_events", "message", nullable=False)
