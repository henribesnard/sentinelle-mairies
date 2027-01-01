"""Point d'extension des modèles : un modèle ajouté dans `modeles/` est vu par Alembic."""

import subprocess
import sys
from collections.abc import Callable
from pathlib import Path

import pytest
from alembic import command
from alembic.config import Config

from sentinelle.modeles import importer_modeles
from sentinelle.modeles.base import Base

AIDE = Path(__file__).with_name("aide_alembic.py")

MODELE_ESSAI = """
from sqlalchemy.orm import Mapped, mapped_column

from sentinelle.modeles.base import Base


class EssaiExtension(Base):
    __tablename__ = "essai_extension_modele"

    id: Mapped[int] = mapped_column(primary_key=True)
    libelle: Mapped[str]
"""


def deposer_modele(dossier: Path) -> Path:
    (dossier / "zz_essai_modele.py").write_text(MODELE_ESSAI, encoding="utf-8")
    return dossier


def lancer_aide(*arguments: str) -> str:
    resultat = subprocess.run(
        [sys.executable, str(AIDE), *arguments],
        capture_output=True,
        text=True,
        check=False,
        timeout=120,
    )
    assert resultat.returncode == 0, resultat.stderr
    return resultat.stdout


def test_importer_modeles_renvoie_les_metadonnees_de_la_base() -> None:
    assert importer_modeles() is Base.metadata


def test_un_modele_ajoute_est_dans_les_metadonnees_d_alembic(tmp_path: Path) -> None:
    tables = lancer_aide(str(deposer_modele(tmp_path)), "hors-ligne").split()
    assert "essai_extension_modele" in tables


def test_sans_modele_ajoute_la_table_d_essai_est_absente(tmp_path: Path) -> None:
    tables = lancer_aide(str(tmp_path), "hors-ligne").split()
    assert "essai_extension_modele" not in tables


@pytest.mark.base
def test_alembic_detecte_la_table_d_un_modele_ajoute(
    tmp_path: Path, base_vide: str, configuration_alembic: Callable[[str], Config]
) -> None:
    command.upgrade(configuration_alembic(base_vide), "heads")
    ecarts = lancer_aide(str(deposer_modele(tmp_path)), "verifier", base_vide)
    assert "essai_extension_modele" in ecarts
