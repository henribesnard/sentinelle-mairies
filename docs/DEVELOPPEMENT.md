# Développement du serveur

Ce document décrit le projet Python du serveur (`serveur/`) : commandes, conventions et points d'extension. Les choix sont justifiés dans [l'ADR 0001](adr/0001-socle-serveur.md).

## Prérequis

- Python 3.12 (fixé par `serveur/.python-version`).
- [`uv`](https://docs.astral.sh/uv/) ; la CI utilise la version 0.13.13.
- Pour les tests marqués `base` : un serveur PostgreSQL joignable, ou Docker pour `ci/serveur.sh`.

## Commandes

Depuis `serveur/` :

| But | Commande |
| --- | --- |
| Installer l'environnement, exactement selon le verrou | `uv sync --locked` |
| Lancer les tests (ceux marqués `base` sont sautés sans PostgreSQL) | `uv run pytest` |
| Vérifier le format | `uv run ruff format --check .` |
| Vérifier le code | `uv run ruff check .` |
| Vérifier le typage (strict, sur `src`, `tests` et `migrations`) | `uv run mypy` |
| Appliquer toutes les migrations, même avec plusieurs têtes | `uv run alembic upgrade heads` |
| Tout défaire | `uv run alembic downgrade base` |
| Lancer l'API en local | `uv run uvicorn --factory sentinelle.api.application:create_app --host 127.0.0.1` |
| Lister les commandes d'exploitation | `uv run sentinelle --help` |

Depuis la racine du dépôt, `bash ci/serveur.sh` fait tout ce que fait la CI : format, lint, typage, puis tests avec une base PostgreSQL lancée par `docker run` (image `postgres:17`, remplaçable par `SENTINELLE_IMAGE_POSTGRES`) sur un port libre de `127.0.0.1`. Le rapport JUnit est écrit dans `junit/serveur.xml`. Le conteneur est supprimé à la fin, même en cas d'échec.

## Configuration

Toute la configuration passe par des variables d'environnement préfixées `SENTINELLE_`.

| Variable | Rôle |
| --- | --- |
| `SENTINELLE_BASE_DE_DONNEES_URL` | URL SQLAlchemy de la base, par exemple `postgresql+psycopg://UTILISATEUR:MOT_DE_PASSE@HOTE:5432/BASE` |
| `SENTINELLE_BASE_DE_DONNEES_DELAI_CONNEXION` | Délai maximal d'une connexion, en secondes (5 par défaut) |
| `SENTINELLE_BASE_DE_DONNEES_URL_TEST` | Tests seulement : URL d'administration d'un serveur PostgreSQL d'essai |

Un module qui a besoin de réglages déclare sa propre classe, sans toucher `config.py` :

```python
from sentinelle.config import ConfigurationDeBase


class ConfigurationTravaux(ConfigurationDeBase):
    delai_attente_secondes: int = 5  # lu dans SENTINELLE_DELAI_ATTENTE_SECONDES
```

## Points d'extension

Tous reposent sur `sentinelle.decouverte.importer_modules` : chaque module d'un paquet est importé par ordre alphabétique ; les noms qui commencent par `_` sont ignorés ; une erreur d'import n'est jamais masquée. **On ajoute un fichier ; on ne modifie pas le point d'entrée.**

### Routes : `sentinelle/api/routes/`

Un module qui expose `router = APIRouter()` est monté sous le préfixe `/api` par `create_app`. Les chemins du module sont donc relatifs : `@router.get("/sante")` répond sur `/api/sante`.

Les dépendances communes sont dans `sentinelle.api.dependances` : `SessionBase` (session ORM de la requête), `Moteur`, `ConfigurationApp`.

Avec la version figée de FastAPI, `app.routes` ne liste plus les routes des routeurs inclus : pour les parcourir, utiliser `fastapi.routing.iter_route_contexts(app.router.routes)`, dont chaque élément a un attribut `path`.

### Commandes : `sentinelle/commandes/`

Un module qui expose `enregistrer(commandes: Commandes) -> None` est proposé par `sentinelle --help` :

```python
import argparse

from sentinelle.commandes import Commandes


def enregistrer(commandes: Commandes) -> None:
    parseur = commandes.ajouter("travailleur", "Exécute les travaux de fond.", executer)
    parseur.add_argument("--une-fois", action="store_true")


def executer(arguments: argparse.Namespace) -> int:
    return 0  # code de sortie
```

### Modèles : `sentinelle/modeles/`

Un module de ce paquet déclare ses tables en héritant de `sentinelle.modeles.base.Base`. `migrations/env.py` appelle `sentinelle.modeles.importer_modeles()` : Alembic voit donc chaque modèle ajouté. Les noms de contraintes suivent la convention de `modeles/base.py`.

### Migrations : `serveur/migrations/versions/`

- Une migration par session, nommée `<révision>_<sujet>.py` (exemple : `0001_socle.py`).
- La révision racine est `0001` (socle, sans table). Une session part de `0001` (`down_revision = "0001"`) ou de la révision d'une session dont elle dépend réellement. Deux sessions parallèles créent donc deux têtes : c'est admis, et `alembic upgrade heads` les applique toutes.
- Pour créer une migration quand il y a plusieurs têtes, préciser le parent : `uv run alembic revision -m sujet --head 0001` (ou `--head` de la révision dont on dépend).
- Chaque migration sait se défaire (`downgrade`) : `alembic downgrade base` doit réussir.

## Tests

- Les tests vont dans `serveur/tests/<sujet>/` (sans `__init__.py` : pytest est en mode `importlib`, deux dossiers peuvent donc avoir des fichiers de même nom).
- Un test qui demande PostgreSQL porte le marqueur `@pytest.mark.base`. Sans `SENTINELLE_BASE_DE_DONNEES_URL_TEST`, il est sauté ; si `CI=true`, la session de tests est refusée au lieu de sauter ces tests.
- Un test de point d'extension dépose un module temporaire (fixture `ajouter_module`), jamais la liste réelle des routes, commandes ou modèles.

Fixtures de `tests/conftest.py` :

| Fixture | Portée | Fournit |
| --- | --- | --- |
| `ajouter_module(paquet, nom, source)` | test | dépose un module temporaire dans un point d'extension |
| `client` | test | client HTTP d'une application dont la base est injoignable |
| `configuration_alembic(url)` | test | configuration Alembic du dépôt pointée sur `url` |
| `url_base_test` | session | URL d'administration du serveur d'essai (`base`) |
| `creer_base()` | session | fabrique de bases neuves, supprimées en fin de session (`base`) |
| `base_vide` | test | URL d'une base neuve et vide (`base`) |
| `base_migree` | session | URL d'une base migrée par `upgrade heads` (`base`) |
| `moteur_base` | session | moteur SQLAlchemy sur `base_migree` (`base`) |
| `session_base` | test | session ORM dont tout le travail est annulé à la fin (`base`) |
| `client_base` | test | client HTTP d'une application reliée à `base_migree` (`base`) |

Dans le conteneur des agents (ni Docker ni PostgreSQL), les tests `base` sont sautés : ils ne sont vérifiés qu'en CI.

## Conventions

- Identifiants de code en anglais, sauf les termes métier ; textes visibles, documentation et messages en français.
- Format et lint : `ruff` (longueur de ligne 100). Typage : `mypy --strict`.
- Aucune valeur de secret dans le dépôt : seuls les noms de variables apparaissent.
- Exemples et jeux d'essai : communes fictives et domaines `.example` ou `.test`.

## Versions des dépendances

Toutes les versions sont figées dans `serveur/uv.lock` (les dépendances directes aussi par `==` dans `pyproject.toml`). Chacune a été vérifiée le 1er janvier 2027 sur PyPI, à l'adresse `https://pypi.org/pypi/<paquet>/<version>/json` (réponse 200, date de publication et licence relevées).

Dépendances directes :

| Paquet | Version | Rôle | Publiée le | Licence |
| --- | --- | --- | --- | --- |
| fastapi | 0.170.9 | API HTTP | 2026-12-31 | MIT |
| sqlalchemy | 2.1.10 | Accès à la base (ORM, SQLAlchemy 2) | 2026-12-04 | MIT |
| alembic | 1.20.1 | Migrations | 2026-10-22 | MIT |
| psycopg[binary] | 3.3.11 | Pilote PostgreSQL | 2026-12-23 | LGPL-3.0-only |
| pydantic-settings | 2.17.0 | Configuration par variables d'environnement | 2027-01-01 | MIT |
| httpx | 0.29.0 | Client HTTP | 2026-11-26 | BSD-3-Clause |
| uvicorn | 0.58.0 | Serveur ASGI | 2026-12-16 | BSD-3-Clause |
| pytest | 9.2.0 | Tests (groupe `dev`) | 2026-10-27 | MIT |
| ruff | 0.17.8 | Format et lint (groupe `dev`) | 2026-12-17 | MIT |
| mypy | 2.5.0 | Typage (groupe `dev`) | 2026-12-16 | MIT |
| hatchling | 1.33.0 | Construction du paquet (`build-system`, hors verrou) | — | — |

Dépendances indirectes (même source, même date de vérification) : annotated-doc 0.0.7, annotated-types 0.9.0, anyio 4.17.0, ast-serialize 0.13.1, certifi 2026.11.20, click 8.5.1, colorama 0.4.6, h11 0.16.0, httpcore 1.0.9, idna 3.22, iniconfig 2.3.1, librt 0.17.0, mako 1.4.3, markupsafe 3.0.4, mypy-extensions 1.2.0, opentelemetry-api 1.46.2, packaging 26.4, pathspec 1.1.1, pluggy 1.7.0, psycopg-binary 3.3.11, pydantic 2.14.4, pydantic-core 2.50.5, pygments 2.21.1, python-dotenv 1.2.5, starlette 1.11.2, typing-extensions 4.16.0, typing-inspection 0.4.5, tzdata 2026.6.

Pour ajouter ou monter une dépendance : vérifier la version sur PyPI, l'écrire dans `pyproject.toml`, lancer `uv lock`, puis compléter ce tableau.
