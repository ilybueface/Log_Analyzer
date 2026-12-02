"""empty message

Revision ID: cf456cf28fa9
Revises:
Create Date: 2026-12-02 14:47:30.436597

"""

from typing import Sequence, Union
from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

revision: str = "cf456cf28fa9"
down_revision: Union[str, None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None
log_type = postgresql.ENUM("NGINX", "FIREWALL", "API_GATEWAY", name="logsource")


def upgrade() -> None:
    log_type.create(op.get_bind(), checkfirst=True)
    op.create_table(
        "security_logs",
        sa.Column("id", sa.Integer(), nullable=False),
        sa.Column("ip", postgresql.INET(), nullable=False),
        sa.Column("event_time", sa.DateTime(timezone=True), nullable=False),
        sa.Column("status_code", sa.Integer(), nullable=True),
        sa.Column(
            "source",
            sa.Enum(*log_type.enums, name=log_type.name, create_type=False),
            nullable=False,
        ),
        sa.Column("original_string", sa.String(), nullable=False),
        sa.PrimaryKeyConstraint("id"),
    )


def downgrade() -> None:
    op.drop_table("security_logs")
    log_type.drop(op.get_bind(), checkfirst=True)
