"""Dépendances FastAPI communes : configuration, moteur et session de base de données."""

from collections.abc import Iterator
from typing import Annotated

from fastapi import Depends, Request
from sqlalchemy import Engine
from sqlalchemy.orm import Session

from sentinelle.base_de_donnees import sessions
from sentinelle.config import Configuration


def obtenir_configuration_app(request: Request) -> Configuration:
    """Configuration de l'application qui traite la requête."""
    configuration: Configuration = request.app.state.configuration
    return configuration


def obtenir_moteur(request: Request) -> Engine:
    """Moteur SQLAlchemy de l'application qui traite la requête."""
    moteur: Engine = request.app.state.moteur
    return moteur


def obtenir_session(moteur: Annotated[Engine, Depends(obtenir_moteur)]) -> Iterator[Session]:
    """Session ORM ouverte pour la durée de la requête."""
    yield from sessions(moteur)


ConfigurationApp = Annotated[Configuration, Depends(obtenir_configuration_app)]
Moteur = Annotated[Engine, Depends(obtenir_moteur)]
SessionBase = Annotated[Session, Depends(obtenir_session)]
