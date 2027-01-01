"""Accès à la base PostgreSQL par SQLAlchemy 2 (pilote psycopg 3, mode synchrone)."""

from collections.abc import Iterator
from typing import Any

from sqlalchemy import Engine, create_engine, make_url, text
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session, sessionmaker

from sentinelle.config import Configuration


def creer_moteur(configuration: Configuration) -> Engine:
    """Crée un moteur SQLAlchemy ; aucune connexion n'est ouverte avant le premier usage."""
    url = make_url(configuration.base_de_donnees_url)
    options: dict[str, Any] = {}
    if url.get_backend_name() == "postgresql":
        options["connect_timeout"] = configuration.base_de_donnees_delai_connexion
    return create_engine(url, pool_pre_ping=True, connect_args=options)


def fabrique_de_sessions(moteur: Engine) -> sessionmaker[Session]:
    """Fabrique de sessions ORM liées à `moteur`."""
    return sessionmaker(bind=moteur, expire_on_commit=False)


def sessions(moteur: Engine) -> Iterator[Session]:
    """Ouvre une session et la ferme à la fin, même en cas d'erreur."""
    with fabrique_de_sessions(moteur)() as session:
        yield session


def base_disponible(moteur: Engine) -> bool:
    """Vrai si la base répond à une requête triviale. Aucun détail d'erreur n'est exposé."""
    try:
        with moteur.connect() as connexion:
            connexion.execute(text("SELECT 1"))
    except SQLAlchemyError:
        return False
    return True
