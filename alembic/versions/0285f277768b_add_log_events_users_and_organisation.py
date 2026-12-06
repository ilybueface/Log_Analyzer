"""add log_events, users and organisation

Revision ID: 0285f277768b
Revises:
Create Date: 2026-12-06 13:13:24.250605

"""

from typing import Sequence, Union
from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

revision: str = "0285f277768b"
down_revision: Union[str, None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None
log_type = postgresql.ENUM("NGINX", "FIREWALL", "API_GATEWAY", name="logsource")


def upgrade() -> None:
    log_type.create(op.get_bind(), checkfirst=True)
    op.create_table(
        "organisations",
        sa.Column("id", sa.Integer(), nullable=False),
        sa.Column("name", sa.String(), nullable=False),
        sa.PrimaryKeyConstraint("id"),
    )
    op.create_table(
        "log_events",
        sa.Column("id", sa.Integer(), nullable=False),
        sa.Column("organisation_id", sa.Integer(), nullable=False),
        sa.Column("event_time", sa.DateTime(timezone=True), nullable=False),
        sa.Column(
            "source",
            sa.Enum(
                "NGINX",
                "FIREWALL",
                "API_GATEWAY",
                name=log_type.name,
                create_type=False,
            ),
            nullable=False,
        ),
        sa.Column("level", sa.String(length=16), nullable=False),
        sa.Column("ip", postgresql.INET(), nullable=False),
        sa.Column("http_method", sa.String(length=10), nullable=True),
        sa.Column("request_path", sa.String(length=2048), nullable=True),
        sa.Column("status_code", sa.SmallInteger(), nullable=True),
        sa.Column("original_string", sa.String(), nullable=False),
        sa.Column("message", sa.String(), nullable=False),
        sa.Column(
            "meta",
            postgresql.JSONB(astext_type=sa.Text()),
            server_default="{}",
            nullable=False,
        ),
        sa.CheckConstraint(
            "level IN ('DEBUG', 'INFO', 'WARN', 'ERROR', 'CRITICAL')",
            name="ck_log_events_level",
        ),
        sa.ForeignKeyConstraint(
            ["organisation_id"], ["organisations.id"], ondelete="CASCADE"
        ),
        sa.PrimaryKeyConstraint("id"),
    )
    op.create_index(op.f("ix_log_events_level"), "log_events", ["level"], unique=False)
    op.create_table(
        "users",
        sa.Column("id", sa.Integer(), nullable=False),
        sa.Column("organisation_id", sa.Integer(), nullable=False),
        sa.Column("email", sa.String(length=128), nullable=False),
        sa.ForeignKeyConstraint(
            ["organisation_id"],
            ["organisations.id"],
        ),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint(
            "organisation_id", "email", name="uq_users_organisation_id_email"
        ),
    )
    op.create_index(op.f("ix_users_email"), "users", ["email"], unique=False)


def downgrade() -> None:
    op.drop_index(op.f("ix_users_email"), table_name="users")
    op.drop_table("users")
    op.drop_index(op.f("ix_log_events_level"), table_name="log_events")
    op.drop_table("log_events")
    op.drop_table("organisations")
    log_type.drop(op.get_bind(), checkfirst=True)
