"""Point d'extension des routes : un module ajouté dans `api/routes/` est monté."""

from collections.abc import Callable
from pathlib import Path

from fastapi.routing import iter_route_contexts
from fastapi.testclient import TestClient

from sentinelle.api.application import create_app
from sentinelle.config import Configuration

AjouterModule = Callable[[str, str, str], Path]

ROUTE_ESSAI = """
from fastapi import APIRouter

router = APIRouter()


@router.get("/essai-extension")
def essai() -> dict[str, str]:
    return {"monte": "oui"}
"""


def creer_client() -> TestClient:
    return TestClient(create_app(Configuration(base_de_donnees_url="sqlite://")))


def test_un_module_de_routes_ajoute_est_monte_sous_api(ajouter_module: AjouterModule) -> None:
    ajouter_module("sentinelle.api.routes", "zz_essai_routes", ROUTE_ESSAI)
    with creer_client() as client_http:
        reponse = client_http.get("/api/essai-extension")
    assert reponse.status_code == 200
    assert reponse.json() == {"monte": "oui"}


def test_un_module_sans_router_est_ignore(ajouter_module: AjouterModule) -> None:
    ajouter_module("sentinelle.api.routes", "zz_essai_sans_routeur", "OUTIL = 1\n")
    with creer_client() as client_http:
        assert client_http.get("/api/sante").status_code == 200


def test_la_route_de_sante_est_montee() -> None:
    application = create_app(Configuration(base_de_donnees_url="sqlite://"))
    chemins = {contexte.path for contexte in iter_route_contexts(application.router.routes)}
    assert "/api/sante" in chemins
