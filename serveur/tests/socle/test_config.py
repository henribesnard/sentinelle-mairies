"""Configuration par variables d'environnement préfixées `SENTINELLE_`."""

import pytest

from sentinelle.config import URL_BASE_PAR_DEFAUT, Configuration, ConfigurationDeBase


def test_url_de_la_base_lue_dans_l_environnement(monkeypatch: pytest.MonkeyPatch) -> None:
    url = "postgresql+psycopg://essai@base.test:5432/essai"
    monkeypatch.setenv("SENTINELLE_BASE_DE_DONNEES_URL", url)
    assert Configuration().base_de_donnees_url == url


def test_url_par_defaut_sans_variable(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("SENTINELLE_BASE_DE_DONNEES_URL", raising=False)
    assert Configuration().base_de_donnees_url == URL_BASE_PAR_DEFAUT


def test_un_module_declare_sa_propre_configuration(monkeypatch: pytest.MonkeyPatch) -> None:
    class ConfigurationEssai(ConfigurationDeBase):
        delai_essai: int = 3

    assert ConfigurationEssai().delai_essai == 3
    monkeypatch.setenv("SENTINELLE_DELAI_ESSAI", "12")
    monkeypatch.setenv("DELAI_ESSAI", "99")
    assert ConfigurationEssai().delai_essai == 12
