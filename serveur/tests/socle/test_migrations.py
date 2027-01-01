"""Migrations : `alembic upgrade heads` et `downgrade base`, y compris avec deux têtes."""

import io
import os
from collections.abc import Callable
from pathlib import Path

import pytest
from alembic import command
from alembic.config import Config
from alembic.script import ScriptDirectory
from sqlalchemy import create_engine, inspect, text

REVISION_SOCLE = "0001"

MIGRATION_ESSAI = """
import sqlalchemy as sa
from alembic import op

revision = "{revision}"
down_revision = "{parent}"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_table("{table}", sa.Column("id", sa.Integer, primary_key=True))


def downgrade() -> None:
    op.drop_table("{table}")
"""

BRANCHES = {"essai_tete_a": "table_essai_tete_a", "essai_tete_b": "table_essai_tete_b"}


def ajouter_deux_tetes(config: Config, dossier: Path) -> None:
    """Ajoute deux migrations indépendantes, parties du socle, dans un dossier temporaire."""
    for revision, table in BRANCHES.items():
        source = MIGRATION_ESSAI.format(revision=revision, parent=REVISION_SOCLE, table=table)
        (dossier / f"{revision}_essai.py").write_text(source, encoding="utf-8")
    emplacements = config.get_main_option("version_locations") or str(
        Path(config.get_main_option("script_location") or "") / "versions"
    )
    config.set_main_option("version_locations", f"{emplacements}{os.pathsep}{dossier}")


def tables(url: str) -> set[str]:
    moteur = create_engine(url)
    try:
        return set(inspect(moteur).get_table_names())
    finally:
        moteur.dispose()


def versions_appliquees(url: str) -> set[str]:
    moteur = create_engine(url)
    try:
        with moteur.connect() as connexion:
            return {ligne[0] for ligne in connexion.execute(text("SELECT * FROM alembic_version"))}
    finally:
        moteur.dispose()


def test_la_revision_du_socle_existe(configuration_alembic: Callable[[str], Config]) -> None:
    script = ScriptDirectory.from_config(configuration_alembic("sqlite://"))
    assert script.get_revision(REVISION_SOCLE) is not None


def test_deux_tetes_produisent_le_sql_hors_ligne(
    tmp_path: Path, configuration_alembic: Callable[[str], Config]
) -> None:
    config = configuration_alembic("postgresql+psycopg://essai@127.0.0.1:1/essai")
    ajouter_deux_tetes(config, tmp_path)
    tetes = set(ScriptDirectory.from_config(config).get_heads())
    assert set(BRANCHES) <= tetes
    sortie = io.StringIO()
    config.output_buffer = sortie
    command.upgrade(config, "heads", sql=True)
    sql = sortie.getvalue()
    for table in BRANCHES.values():
        assert f"CREATE TABLE {table}" in sql


@pytest.mark.base
def test_upgrade_heads_puis_downgrade_base(
    base_vide: str, configuration_alembic: Callable[[str], Config]
) -> None:
    config = configuration_alembic(base_vide)
    command.upgrade(config, "heads")
    assert versions_appliquees(base_vide) == set(ScriptDirectory.from_config(config).get_heads())
    command.downgrade(config, "base")
    assert versions_appliquees(base_vide) == set()


@pytest.mark.base
def test_deux_tetes_independantes_montent_et_descendent(
    tmp_path: Path, base_vide: str, configuration_alembic: Callable[[str], Config]
) -> None:
    config = configuration_alembic(base_vide)
    ajouter_deux_tetes(config, tmp_path)
    command.upgrade(config, "heads")
    assert set(BRANCHES.values()) <= tables(base_vide)
    assert set(BRANCHES) <= versions_appliquees(base_vide)
    command.downgrade(config, "base")
    assert not set(BRANCHES.values()) & tables(base_vide)
    assert versions_appliquees(base_vide) == set()
