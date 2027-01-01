"""Découverte des modules d'un point d'extension."""

from collections.abc import Callable
from pathlib import Path

import pytest

from sentinelle.decouverte import importer_modules

AjouterModule = Callable[[str, str, str], Path]


def test_importe_les_modules_ajoutes_par_ordre_alphabetique(ajouter_module: AjouterModule) -> None:
    ajouter_module("sentinelle.commandes", "zz_essai_b", "VALEUR = 'b'\n")
    ajouter_module("sentinelle.commandes", "zz_essai_a", "VALEUR = 'a'\n")
    noms = [module.__name__ for module in importer_modules("sentinelle.commandes")]
    assert "sentinelle.commandes.zz_essai_a" in noms
    assert noms.index("sentinelle.commandes.zz_essai_a") < noms.index(
        "sentinelle.commandes.zz_essai_b"
    )
    assert noms == sorted(noms)


def test_ignore_les_modules_prives(ajouter_module: AjouterModule) -> None:
    ajouter_module("sentinelle.commandes", "_essai_prive", "VALEUR = 1\n")
    noms = [module.__name__ for module in importer_modules("sentinelle.commandes")]
    assert "sentinelle.commandes._essai_prive" not in noms


def test_une_erreur_d_import_n_est_pas_masquee(ajouter_module: AjouterModule) -> None:
    ajouter_module("sentinelle.commandes", "zz_essai_casse", "raise RuntimeError('casse')\n")
    with pytest.raises(RuntimeError, match="casse"):
        importer_modules("sentinelle.commandes")


def test_refuse_un_module_qui_n_est_pas_un_paquet() -> None:
    with pytest.raises(ValueError, match="pas un paquet"):
        importer_modules("sentinelle.decouverte")
