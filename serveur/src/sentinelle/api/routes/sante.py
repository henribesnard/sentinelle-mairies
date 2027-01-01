"""`GET /api/sante` : état de l'application et de la base (route publique)."""

from typing import Literal

from fastapi import APIRouter
from fastapi.concurrency import run_in_threadpool
from pydantic import BaseModel

from sentinelle.api.dependances import Moteur
from sentinelle.base_de_donnees import base_disponible

router = APIRouter(tags=["santé"])


class EtatSante(BaseModel):
    application: Literal["ok"]
    base: Literal["ok", "indisponible"]


@router.get("/sante")
async def sante(moteur: Moteur) -> EtatSante:
    """Répond toujours 200 tant que l'application tourne ; `base` dit si la base répond."""
    disponible = await run_in_threadpool(base_disponible, moteur)
    return EtatSante(application="ok", base="ok" if disponible else "indisponible")
