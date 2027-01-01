"""Script `ci/serveur.sh` : refus en CI sans Docker, étapes attendues."""

import os
import shutil
import subprocess
from pathlib import Path

import pytest

RACINE_DEPOT = Path(__file__).resolve().parents[3]
SCRIPT = RACINE_DEPOT / "ci" / "serveur.sh"


def chemin_sans_docker(dossier: Path) -> str:
    """Dossier de programmes qui contient `dirname` mais pas `docker`."""
    dirname = shutil.which("dirname")
    assert dirname is not None
    (dossier / "dirname").symlink_to(dirname)
    return str(dossier)


def test_echoue_en_ci_quand_docker_manque(tmp_path: Path) -> None:
    bash = shutil.which("bash")
    assert bash is not None
    environnement = {**os.environ, "CI": "true", "PATH": chemin_sans_docker(tmp_path)}
    environnement.pop("SENTINELLE_BASE_DE_DONNEES_URL_TEST", None)
    resultat = subprocess.run(
        [bash, str(SCRIPT)],
        capture_output=True,
        text=True,
        env=environnement,
        cwd=tmp_path,
        check=False,
        timeout=60,
    )
    assert resultat.returncode != 0
    assert "Docker est indisponible alors que CI=true" in resultat.stderr


@pytest.mark.parametrize(
    "etape",
    [
        "set -euo pipefail",
        "uv run ruff format --check .",
        "uv run ruff check .",
        "uv run mypy",
        'uv run pytest --junitxml="$racine/junit/serveur.xml"',
        "docker run -d --rm",
        "trap arreter_postgres EXIT",
    ],
)
def test_le_script_contient_l_etape(etape: str) -> None:
    assert etape in SCRIPT.read_text(encoding="utf-8")
