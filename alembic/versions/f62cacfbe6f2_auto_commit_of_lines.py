"""auto commit of lines

Revision ID: f62cacfbe6f2
Revises: 98e77c25366b
Create Date: 2026-12-24 17:32:19.379996

"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa

# revision identifiers, used by Alembic.
revision: str = "f62cacfbe6f2"
down_revision: Union[str, None] = "98e77c25366b"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    size = 2
    conn = op.get_bind()
    min_id, max_id = conn.execute(
        sa.text("SELECT MIN(id), MAX(id) FROM log_events")
    ).one()
    if min_id is None or max_id is None:
        return
    for start in range(min_id, max_id + 1, size):
        end = start + size
        with op.get_context().autocommit_block():
            op.execute(
                sa.text(
                    "UPDATE log_events set raw_message = message where id >= :start and id < :end and raw_message is NULL"
                ).bindparams(start=start, end=end)
            )


def downgrade() -> None:
    pass
