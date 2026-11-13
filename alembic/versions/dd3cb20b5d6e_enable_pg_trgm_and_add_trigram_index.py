"""enable pg_trgm and add trigram index

Revision ID: dd3cb20b5d6e
Revises: 8d62a8d1b8eb
Create Date: 2026-11-13 12:39:59.689318

"""
from typing import Sequence, Union

from alembic import op


# revision identifiers, used by Alembic.
revision: str = 'dd3cb20b5d6e'
down_revision: Union[str, Sequence[str], None] = '8d62a8d1b8eb'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.execute("CREATE EXTENSION IF NOT EXISTS pg_trgm")
    op.execute(
        "CREATE INDEX ix_work_updates_description_trgm "
        "ON work_updates USING gin (description gin_trgm_ops)"
    )


def downgrade() -> None:
    """Downgrade schema."""
    op.execute("DROP INDEX IF EXISTS ix_work_updates_description_trgm")
    op.execute("DROP EXTENSION IF EXISTS pg_trgm")
