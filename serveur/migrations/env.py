"""Environnement d'Alembic.

Les métadonnées cibles réunissent tous les modules de `sentinelle.modeles` (point
d'extension des modèles). L'URL de la base vient, dans l'ordre :
`config.attributes["url"]` (tests), puis `SENTINELLE_BASE_DE_DONNEES_URL`.
Une connexion déjà ouverte peut être passée par `config.attributes["connection"]`.
"""

from logging.config import fileConfig

from alembic import context
from sqlalchemy import Connection, create_engine, pool

from sentinelle.config import Configuration
from sentinelle.modeles import importer_modeles

config = context.config

if config.config_file_name is not None and config.attributes.get("journaux", True):
    fileConfig(config.config_file_name, disable_existing_loggers=False)

target_metadata = importer_modeles()


def url_base() -> str:
    url = config.attributes.get("url")
    if isinstance(url, str):
        return url
    return Configuration().base_de_donnees_url


def executer_hors_ligne() -> None:
    """Produit le SQL sans se connecter (`alembic upgrade heads --sql`)."""
    context.configure(
        url=url_base(),
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
    )
    with context.begin_transaction():
        context.run_migrations()


def executer_sur(connexion: Connection) -> None:
    context.configure(connection=connexion, target_metadata=target_metadata)
    with context.begin_transaction():
        context.run_migrations()


def executer_en_ligne() -> None:
    connexion = config.attributes.get("connection")
    if isinstance(connexion, Connection):
        executer_sur(connexion)
        return
    moteur = create_engine(url_base(), poolclass=pool.NullPool)
    try:
        with moteur.connect() as connexion_ouverte:
            executer_sur(connexion_ouverte)
    finally:
        moteur.dispose()


if context.is_offline_mode():
    executer_hors_ligne()
else:
    executer_en_ligne()
