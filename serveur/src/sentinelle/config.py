"""Configuration par variables d'environnement préfixées `SENTINELLE_`.

Chaque module peut déclarer sa propre classe de configuration sans toucher à ce fichier :
il hérite de `ConfigurationDeBase` (qui fixe le préfixe) et y déclare ses champs.

    class ConfigurationTravaux(ConfigurationDeBase):
        delai_attente_secondes: int = 5   # lu dans SENTINELLE_DELAI_ATTENTE_SECONDES
"""

from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict

URL_BASE_PAR_DEFAUT = "postgresql+psycopg://sentinelle@127.0.0.1:5432/sentinelle"


class ConfigurationDeBase(BaseSettings):
    """Base commune : préfixe `SENTINELLE_`, variables supplémentaires ignorées."""

    model_config = SettingsConfigDict(env_prefix="SENTINELLE_", extra="ignore")


class Configuration(ConfigurationDeBase):
    """Configuration du socle."""

    base_de_donnees_url: str = URL_BASE_PAR_DEFAUT
    """URL SQLAlchemy de la base (`SENTINELLE_BASE_DE_DONNEES_URL`)."""

    base_de_donnees_delai_connexion: int = 5
    """Délai maximal d'une connexion à la base, en secondes."""


@lru_cache
def obtenir_configuration() -> Configuration:
    """Configuration lue une fois dans l'environnement du processus."""
    return Configuration()
