"""Socle : révision racine commune à toutes les migrations des sessions.

Elle ne crée aucune table. Chaque session part de cette révision (`down_revision = "0001"`)
ou de la révision d'une session dont elle dépend ; deux sessions parallèles donnent donc
deux têtes, appliquées ensemble par `alembic upgrade heads`.

Revision ID: 0001
Revises:
Create Date: 2027-01-01

"""

from collections.abc import Sequence

revision: str = "0001"
down_revision: str | Sequence[str] | None = None
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    pass


def downgrade() -> None:
    pass
