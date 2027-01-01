"""Point d'extension des commandes : un module ajouté dans `commandes/` est proposé."""

import subprocess
import sys
from collections.abc import Callable
from pathlib import Path

import pytest

from sentinelle.cli import main

AjouterModule = Callable[[str, str, str], Path]

COMMANDE_ESSAI = """
import argparse

from sentinelle.commandes import Commandes


def enregistrer(commandes: Commandes) -> None:
    parseur = commandes.ajouter(
        "essai-extension", "Commande d'essai ajoutee par un test.", executer
    )
    parseur.add_argument("--code", type=int, default=0)


def executer(arguments: argparse.Namespace) -> int:
    print("commande executee")
    return int(arguments.code)
"""


def test_une_commande_ajoutee_est_proposee_par_l_aide(
    ajouter_module: AjouterModule, capsys: pytest.CaptureFixture[str]
) -> None:
    ajouter_module("sentinelle.commandes", "zz_essai_commande", COMMANDE_ESSAI)
    with pytest.raises(SystemExit) as sortie:
        main(["--help"])
    assert sortie.value.code == 0
    aide = capsys.readouterr().out
    assert "essai-extension" in aide
    assert "Commande d'essai ajoutee par un test." in aide


def test_une_commande_ajoutee_s_execute_et_rend_son_code(
    ajouter_module: AjouterModule, capsys: pytest.CaptureFixture[str]
) -> None:
    ajouter_module("sentinelle.commandes", "zz_essai_commande", COMMANDE_ESSAI)
    assert main(["essai-extension"]) == 0
    assert "commande executee" in capsys.readouterr().out
    assert main(["essai-extension", "--code", "3"]) == 3


def test_un_module_sans_enregistrer_est_ignore(
    ajouter_module: AjouterModule, capsys: pytest.CaptureFixture[str]
) -> None:
    ajouter_module("sentinelle.commandes", "zz_essai_outil", "OUTIL = 1\n")
    with pytest.raises(SystemExit):
        main(["--help"])
    assert "usage: sentinelle" in capsys.readouterr().out


def test_sans_commande_l_aide_est_affichee_en_erreur(capsys: pytest.CaptureFixture[str]) -> None:
    assert main([]) == 2
    assert "usage: sentinelle" in capsys.readouterr().err


def test_le_programme_sentinelle_est_installe() -> None:
    programme = Path(sys.executable).parent / "sentinelle"
    resultat = subprocess.run(
        [programme, "--help"], capture_output=True, text=True, check=False, timeout=60
    )
    assert resultat.returncode == 0
    assert "usage: sentinelle" in resultat.stdout
