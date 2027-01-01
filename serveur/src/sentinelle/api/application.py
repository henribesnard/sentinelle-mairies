"""Fabrique de l'application FastAPI.

Lancement : `uvicorn --factory sentinelle.api.application:create_app`.
"""

from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import APIRouter, FastAPI

import sentinelle
from sentinelle.base_de_donnees import creer_moteur
from sentinelle.config import Configuration, obtenir_configuration
from sentinelle.decouverte import importer_modules

PAQUET_ROUTES = "sentinelle.api.routes"
PREFIXE_API = "/api"


def monter_routes(app: FastAPI) -> None:
    """Monte sous `/api` le `router` de chaque module de `sentinelle.api.routes`."""
    for module in importer_modules(PAQUET_ROUTES):
        routeur = getattr(module, "router", None)
        if isinstance(routeur, APIRouter):
            app.include_router(routeur, prefix=PREFIXE_API)


def create_app(configuration: Configuration | None = None) -> FastAPI:
    """Crée l'application ; `configuration` par défaut : variables d'environnement."""
    configuration = configuration or obtenir_configuration()
    moteur = creer_moteur(configuration)

    @asynccontextmanager
    async def cycle_de_vie(_app: FastAPI) -> AsyncIterator[None]:
        yield
        moteur.dispose()

    app = FastAPI(
        title="Sentinelle des mairies",
        version=sentinelle.__version__,
        lifespan=cycle_de_vie,
        docs_url=None,
        redoc_url=None,
        openapi_url=None,
    )
    app.state.configuration = configuration
    app.state.moteur = moteur
    monter_routes(app)
    return app
