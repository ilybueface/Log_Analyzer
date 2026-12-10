"""Description of the table of organisations

Revision ID: 80c22af3a328
Revises: b50015941ec1
Create Date: 2026-12-10 11:02:00.081896

"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa

# revision identifiers, used by Alembic.
revision: str = "80c22af3a328"
down_revision: Union[str, None] = "b50015941ec1"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_unique_constraint("unique_org_name", "organisations", ["name"])

    organisations_table = sa.table(
        "organisations",
        sa.column("name", sa.String),
    )

    op.bulk_insert(
        organisations_table,
        [
            {"name": "Admin Mongo"},
        ],
    )


def downgrade() -> None:
    organisations_table = sa.table(
        "organisations",
        sa.column("name", sa.String),
    )

    op.execute(
        organisations_table.delete().where(organisations_table.c.name == "Admin Mongo")
    )

    op.drop_constraint("unique_org_name", "organisations", type_="unique")
