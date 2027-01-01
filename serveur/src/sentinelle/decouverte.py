"""Découverte des modules d'un paquet : base de tous les points d'extension.

Un point d'extension est un paquet (par exemple `sentinelle.api.routes`). Chaque module
ajouté dans ce paquet est importé, dans l'ordre alphabétique de son nom, sans qu'aucun
point d'entrée ne soit modifié. Les modules dont le nom commence par `_` sont ignorés.
Une erreur d'import n'est jamais masquée : elle remonte telle quelle.
"""

import importlib
import pkgutil
from types import ModuleType


def importer_modules(nom_paquet: str) -> list[ModuleType]:
    """Importe et renvoie les modules directs du paquet `nom_paquet`, triés par nom."""
    paquet = importlib.import_module(nom_paquet)
    chemins = getattr(paquet, "__path__", None)
    if chemins is None:
        raise ValueError(f"{nom_paquet} n'est pas un paquet")
    noms = sorted(
        {info.name for info in pkgutil.iter_modules(list(chemins)) if not info.name.startswith("_")}
    )
    return [importlib.import_module(f"{nom_paquet}.{nom}") for nom in noms]
