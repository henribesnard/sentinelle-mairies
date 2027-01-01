---
numero: "01"
titre: "Socle du serveur et script de CI du serveur"
phase: "0"
environnement: CLOUD
precision_environnement: "PostgreSQL et Docker absents du conteneur : tests marqués `base` et parcours vérifiés en CI (pas de Docker dans le conteneur des agents)"
complexite: 2
fichiers_declares:
  - "serveur/pyproject.toml"
  - "serveur/uv.lock"
  - "serveur/.python-version"
  - "serveur/alembic.ini"
  - "serveur/src/sentinelle/__init__.py"
  - "serveur/src/sentinelle/config.py"
  - "serveur/src/sentinelle/base_de_donnees.py"
  - "serveur/src/sentinelle/decouverte.py"
  - "serveur/src/sentinelle/cli.py"
  - "serveur/src/sentinelle/api/"
  - "serveur/src/sentinelle/commandes/__init__.py"
  - "serveur/src/sentinelle/modeles/__init__.py"
  - "serveur/src/sentinelle/modeles/base.py"
  - "serveur/migrations/env.py"
  - "serveur/migrations/script.py.mako"
  - "serveur/migrations/versions/*_socle.py"
  - "serveur/tests/conftest.py"
  - "serveur/tests/socle/"
  - "ci/serveur.sh"
  - ".gitignore"
  - "docs/DEVELOPPEMENT.md"
  - "docs/adr/0001-socle-serveur.md"
criteres:
  1: "`cd serveur && uv sync --locked && uv run pytest` passe dans le conteneur des agents, les tests marqués `base` étant sautés faute de PostgreSQL"
  2: "`bash ci/serveur.sh` exécute `ruff format --check`, `ruff check`, `mypy` et `pytest` avec une base PostgreSQL lancée par `docker run`, et écrit `junit/serveur.xml`"
  3: "`ci/serveur.sh` échoue quand Docker manque et que `CI=true`, au lieu de sauter les tests marqués `base`"
  4: "`GET /api/sante` renvoie 200 avec l'état de la base ; un test montre qu'un module ajouté dans `sentinelle/api/routes/` est monté sans modifier l'application"
  5: "Un test montre qu'une commande ajoutée dans `sentinelle/commandes/` est proposée par `sentinelle --help`, et qu'un modèle ajouté dans `sentinelle/modeles/` est vu par Alembic"
  6: "`alembic upgrade heads` puis `alembic downgrade base` réussissent sur une base vide, y compris avec deux têtes de migration indépendantes (test marqué `base`)"
  7: "Toutes les versions de dépendances sont figées dans `serveur/uv.lock` et listées avec leur source de vérification dans `docs/DEVELOPPEMENT.md`"
  8: "CI verte sur la PR (job `verifications`), artefact `junit` publié ; rapport `rapports/01-socle-serveur.md` poussé"
recette: sessions/01-socle-serveur.recette.md
---

# Session 01 — Socle du serveur et script de CI du serveur

## Objectif

Poser le projet Python du serveur (FastAPI, SQLAlchemy, Alembic, PostgreSQL) et le script `ci/serveur.sh`, avec les points d'extension dont toutes les sessions suivantes ont besoin pour travailler en parallèle sans se marcher dessus.

## Spécification de référence

§ 8 (architecture, `uv`, dossiers), § 10 (CI, conteneur des agents, JUnit), § 4.5 (revérification des constats).

## Dépendances

Aucune : première session.

## Périmètre

- Projet `uv` dans `serveur/`, paquet `sentinelle` sous `serveur/src/sentinelle/`, Python 3.12 ; FastAPI, SQLAlchemy 2, Alembic, pilote PostgreSQL, `httpx`, `pytest`, `ruff`, `mypy` (versions vérifiées sur PyPI et figées).
- Configuration par variables d'environnement préfixées `SENTINELLE_` (au moins `SENTINELLE_BASE_DE_DONNEES_URL`) ; chaque module pourra déclarer sa propre classe de configuration sans toucher `config.py`.
- Fabrique d'application `sentinelle.api.application:create_app` qui monte automatiquement chaque module de `sentinelle/api/routes/` exposant un `router` (point d'extension des routes).
- Commande `sentinelle` (`cli.py`) qui découvre chaque module de `sentinelle/commandes/` exposant une fonction d'enregistrement (point d'extension des commandes).
- Base déclarative dans `modeles/base.py` ; `migrations/env.py` importe tous les modules de `sentinelle/modeles/` (point d'extension des modèles). Chaque session ajoute sa propre migration `serveur/migrations/versions/<id>_<sujet>.py` ; les migrations s'appliquent avec `alembic upgrade heads`, ce qui tolère deux têtes créées par des sessions parallèles.
- Route `GET /api/sante` (publique) : état de l'application et de la base.
- `ci/serveur.sh` : `set -euo pipefail`, lance PostgreSQL par `docker run` sur un port libre, attend qu'il réponde, exécute format, lint, typage et tests, écrit `junit/serveur.xml`, arrête le conteneur même en cas d'échec (`trap`).
- Marqueur pytest `base` : les tests qui demandent PostgreSQL sont sautés quand `SENTINELLE_BASE_DE_DONNEES_URL_TEST` est absente, sauf en CI où le script échoue si Docker manque.
- `.gitignore` (dont `.env`, `junit/`, `.venv/`, `node_modules/`), `docs/DEVELOPPEMENT.md` (commandes, conventions, points d'extension), ADR 0001.
- § 4.5 : data.gouv.fr et afnic.fr ne sont pas joignables depuis le conteneur ; le rapport le consigne et renvoie la revérification à l'essai manuel du porteur (jalon H01).

## Hors périmètre

- Aucun modèle métier, aucune authentification (session 03).
- Pas de Docker Compose (session 06).
- Ne pas modifier `.github/workflows/ci.yml`.

## Points d'extension et fichiers partagés

- Crée les points d'extension `api/routes/`, `commandes/`, `modeles/` et les migrations à têtes multiples. Les tests de découverte utilisent des modules temporaires créés par le test, jamais la liste réelle des routes ou commandes (une liste exacte bloquerait les sessions suivantes).

## Tests et documentation à adapter (recherche faite par le planificateur)

`git ls-files` au commit 7d4d9bf : `README.md`, `spec/SPECIFICATION.md`, `.github/workflows/ci.yml`, `sessions/critique.yaml`. Aucun test ni document existant ne fige de comportement. `junit/depot.xml` est écrit par la CI : le rapport du serveur porte un autre nom.

Avant de modifier un nom, une route, un message ou un format existant, l'agent relance `git grep -n` sur tout le dépôt. S'il trouve un test ou un document qui le fige et qui n'est pas dans `fichiers_declares`, il s'arrête et le déclare dans son compte rendu au lieu de le modifier.

## Critères d'acceptation

Voir l'en-tête : ils sont numérotés et font foi. Le rapport `rapports/01-socle-serveur.md` les reprend un par un, avec la preuve de chacun.

## Environnement et vérifications

`CLOUD` (PostgreSQL et Docker absents du conteneur : tests marqués `base` et parcours vérifiés en CI (pas de Docker dans le conteneur des agents)). Tests unitaires lancés dans le conteneur des agents quand l'outil est présent ; le reste est vérifié par la CI, et le rapport dit ce qui n'a pas pu être lancé localement. Moins de 3 000 lignes modifiées, fichiers de verrouillage exclus (§ 10). Exemples et jeux d'essai : communes fictives et domaines `.example` ou `.test` uniquement.
