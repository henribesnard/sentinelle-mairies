"""Fixtures communes aux tests du serveur.

Tests marqués `base` : ils demandent PostgreSQL, dont l'URL d'administration est lue dans
`SENTINELLE_BASE_DE_DONNEES_URL_TEST`. Sans cette variable, ils sont sautés, sauf quand
`CI=true` : la session de tests est alors refusée, car la CI ne saute jamais ces tests.

Chaque base d'essai est une base neuve, créée sur ce serveur puis supprimée à la fin.
"""

import os
import uuid
from collections.abc import Callable, Iterator
from pathlib import Path

import pytest
from alembic import command
from alembic.config import Config
from fastapi.testclient import TestClient
from sqlalchemy import Engine, create_engine, make_url, text
from sqlalchemy.orm import Session

from sentinelle.api.application import create_app
from sentinelle.config import Configuration

VARIABLE_URL_TEST = "SENTINELLE_BASE_DE_DONNEES_URL_TEST"
RACINE_SERVEUR = Path(__file__).resolve().parents[1]
URL_INJOIGNABLE = "postgresql+psycopg://essai@127.0.0.1:1/injoignable"
"""URL d'une base qui ne répond pas (port 1 fermé) : pour les tests sans PostgreSQL."""


def pytest_collection_modifyitems(config: pytest.Config, items: list[pytest.Item]) -> None:
    if os.environ.get(VARIABLE_URL_TEST):
        return
    tests_base = [item for item in items if item.get_closest_marker("base")]
    if not tests_base:
        return
    if os.environ.get("CI", "").lower() == "true":
        raise pytest.UsageError(
            f"{VARIABLE_URL_TEST} est absente alors que CI=true : "
            "les tests marqués `base` ne sont jamais sautés en CI."
        )
    saut = pytest.mark.skip(reason=f"{VARIABLE_URL_TEST} absente : PostgreSQL indisponible")
    for item in tests_base:
        item.add_marker(saut)


def config_alembic(url: str) -> Config:
    """Configuration Alembic du dépôt, pointée sur `url`, sans reconfigurer les journaux."""
    config = Config(str(RACINE_SERVEUR / "alembic.ini"))
    config.attributes["url"] = url
    config.attributes["journaux"] = False
    return config


@pytest.fixture
def configuration_alembic() -> Callable[[str], Config]:
    """Fabrique de configurations Alembic du dépôt : `configuration_alembic(url)`."""
    return config_alembic


@pytest.fixture(scope="session")
def url_base_test() -> str:
    """URL d'administration du serveur PostgreSQL d'essai."""
    url = os.environ.get(VARIABLE_URL_TEST)
    if not url:
        pytest.skip(f"{VARIABLE_URL_TEST} absente")
    return url


@pytest.fixture(scope="session")
def creer_base(url_base_test: str) -> Iterator[Callable[[], str]]:
    """Fabrique de bases vides ; chaque base créée est supprimée en fin de session."""
    administration = create_engine(url_base_test, isolation_level="AUTOCOMMIT")
    creees: list[str] = []

    def creer() -> str:
        nom = f"sentinelle_essai_{uuid.uuid4().hex[:12]}"
        with administration.connect() as connexion:
            connexion.execute(text(f'CREATE DATABASE "{nom}"'))
        creees.append(nom)
        return make_url(url_base_test).set(database=nom).render_as_string(hide_password=False)

    yield creer
    with administration.connect() as connexion:
        for nom in creees:
            connexion.execute(text(f'DROP DATABASE IF EXISTS "{nom}" WITH (FORCE)'))
    administration.dispose()


@pytest.fixture
def base_vide(creer_base: Callable[[], str]) -> str:
    """URL d'une base neuve et vide, propre au test."""
    return creer_base()


@pytest.fixture(scope="session")
def base_migree(creer_base: Callable[[], str]) -> str:
    """URL d'une base partagée par la session de tests, migrée par `alembic upgrade heads`."""
    url = creer_base()
    command.upgrade(config_alembic(url), "heads")
    return url


@pytest.fixture(scope="session")
def moteur_base(base_migree: str) -> Iterator[Engine]:
    """Moteur SQLAlchemy sur la base migrée."""
    moteur = create_engine(base_migree)
    yield moteur
    moteur.dispose()


@pytest.fixture
def session_base(moteur_base: Engine) -> Iterator[Session]:
    """Session ORM dont tout le travail, même validé, est annulé à la fin du test."""
    with moteur_base.connect() as connexion:
        transaction = connexion.begin()
        with Session(bind=connexion, join_transaction_mode="create_savepoint") as session:
            yield session
        transaction.rollback()


@pytest.fixture
def client() -> Iterator[TestClient]:
    """Client HTTP d'une application dont la base est injoignable."""
    application = create_app(Configuration(base_de_donnees_url=URL_INJOIGNABLE))
    with TestClient(application) as client_http:
        yield client_http


@pytest.fixture
def client_base(base_migree: str) -> Iterator[TestClient]:
    """Client HTTP d'une application reliée à la base migrée."""
    application = create_app(Configuration(base_de_donnees_url=base_migree))
    with TestClient(application) as client_http:
        yield client_http


@pytest.fixture
def ajouter_module(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> Iterator[Callable[[str, str, str], Path]]:
    """Dépose un module temporaire dans un point d'extension, le temps d'un test.

    `ajouter_module("sentinelle.api.routes", "essai", source)` écrit `essai.py` dans un
    dossier temporaire ajouté au chemin du paquet : la découverte le voit comme un fichier
    du paquet. Le module est oublié à la fin du test.
    """
    import importlib
    import sys

    ajoutes: list[str] = []

    def ajouter(nom_paquet: str, nom_module: str, source: str) -> Path:
        paquet = importlib.import_module(nom_paquet)
        dossier = tmp_path / nom_paquet.replace(".", "_")
        dossier.mkdir(exist_ok=True)
        fichier = dossier / f"{nom_module}.py"
        fichier.write_text(source, encoding="utf-8")
        if str(dossier) not in list(paquet.__path__):
            monkeypatch.setattr(paquet, "__path__", [*paquet.__path__, str(dossier)])
        ajoutes.append(f"{nom_paquet}.{nom_module}")
        importlib.invalidate_caches()
        return fichier

    yield ajouter
    for nom in ajoutes:
        sys.modules.pop(nom, None)
