"""initial migration baseline

Revision ID: 15ff91ac6096
Revises:
Create Date: 2026-12-29 21:08:57.752223

"""

from collections.abc import Sequence

# revision identifiers, used by Alembic.
revision: str = "15ff91ac6096"
down_revision: str | Sequence[str] | None = None
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
