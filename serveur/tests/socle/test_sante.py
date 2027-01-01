"""`GET /api/sante` : état de l'application et de la base."""

from collections.abc import Iterator

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import Engine, create_engine

from sentinelle.api.application import create_app
from sentinelle.api.dependances import obtenir_moteur
from sentinelle.config import Configuration


def test_sante_base_indisponible(client: TestClient) -> None:
    reponse = client.get("/api/sante")
    assert reponse.status_code == 200
    assert reponse.json() == {"application": "ok", "base": "indisponible"}


@pytest.fixture
def moteur_memoire() -> Iterator[Engine]:
    moteur = create_engine("sqlite://")
    yield moteur
    moteur.dispose()


def test_sante_base_qui_repond(moteur_memoire: Engine) -> None:
    application = create_app(Configuration(base_de_donnees_url="sqlite://"))
    application.dependency_overrides[obtenir_moteur] = lambda: moteur_memoire
    with TestClient(application) as client_http:
        reponse = client_http.get("/api/sante")
    assert reponse.status_code == 200
    assert reponse.json() == {"application": "ok", "base": "ok"}


def test_sante_ne_divulgue_pas_l_url_de_la_base(client: TestClient) -> None:
    texte = client.get("/api/sante").text
    assert "127.0.0.1" not in texte
    assert "injoignable" not in texte


@pytest.mark.base
def test_sante_avec_postgresql(client_base: TestClient) -> None:
    reponse = client_base.get("/api/sante")
    assert reponse.status_code == 200
    assert reponse.json() == {"application": "ok", "base": "ok"}
