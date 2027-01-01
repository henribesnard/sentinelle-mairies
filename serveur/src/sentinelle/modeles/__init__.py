"""Point d'extension des modèles.

Chaque module de ce paquet déclare ses tables en héritant de `sentinelle.modeles.base.Base`.
`importer_modeles()` les importe tous : `migrations/env.py` l'appelle, si bien qu'Alembic voit
chaque modèle ajouté ici sans autre modification.
"""

from sqlalchemy import MetaData

from sentinelle.decouverte import importer_modules

PAQUET_MODELES = "sentinelle.modeles"


def importer_modeles() -> MetaData:
    """Importe tous les modules de modèles et renvoie les métadonnées communes."""
    importer_modules(PAQUET_MODELES)
    from sentinelle.modeles.base import Base

    return Base.metadata
