# Recette — Session 01 : Socle du serveur et script de CI du serveur

Le recetteur n'a pas développé la session et ne modifie pas son code. Il vérifie chaque critère de `sessions/01-socle-serveur.md` sur la branche de la PR `[S-01]` et rend un verdict : `VALIDÉE`, `VALIDÉE AVEC RÉSERVES` ou `REFUSÉE`.

## Vérifications des critères

| N° | Critère | Vérification |
| --- | --- | --- |
| 1 | `cd serveur && uv sync --locked && uv run pytest` passe dans le conteneur des agents, les tests marqués `base` étant sautés faute de PostgreSQL | `cd serveur && uv sync --locked && uv run pytest -q` |
| 2 | `bash ci/serveur.sh` exécute `ruff format --check`, `ruff check`, `mypy` et `pytest` avec une base PostgreSQL lancée par `docker run`, et écrit `junit/serveur.xml` | lecture de `ci/serveur.sh` ; journal du job CI ; présence de `serveur.xml` dans l'artefact `junit` |
| 3 | `ci/serveur.sh` échoue quand Docker manque et que `CI=true`, au lieu de sauter les tests marqués `base` | `CI=true PATH=/usr/bin:/bin bash ci/serveur.sh; echo $?` renvoie un code non nul sur une machine sans Docker |
| 4 | `GET /api/sante` renvoie 200 avec l'état de la base ; un test montre qu'un module ajouté dans `sentinelle/api/routes/` est monté sans modifier l'application | `uv run pytest tests/socle -k 'sante or routes'` |
| 5 | Un test montre qu'une commande ajoutée dans `sentinelle/commandes/` est proposée par `sentinelle --help`, et qu'un modèle ajouté dans `sentinelle/modeles/` est vu par Alembic | `uv run pytest tests/socle -k 'commandes or modeles'` |
| 6 | `alembic upgrade heads` puis `alembic downgrade base` réussissent sur une base vide, y compris avec deux têtes de migration indépendantes (test marqué `base`) | journal CI du test de migrations |
| 7 | Toutes les versions de dépendances sont figées dans `serveur/uv.lock` et listées avec leur source de vérification dans `docs/DEVELOPPEMENT.md` | `uv lock --check` ; lecture de `docs/DEVELOPPEMENT.md` |
| 8 | CI verte sur la PR (job `verifications`), artefact `junit` publié ; rapport `rapports/01-socle-serveur.md` poussé | Onglet Checks de la PR et artefact `junit` ; `git show --stat` du rapport |

## Commandes

```sh
cd serveur && uv sync --locked && uv run pytest -q
uv run ruff format --check . && uv run ruff check . && uv run mypy src
bash ci/serveur.sh   # sur un poste avec Docker
```

## Contrôles transverses

- [ ] Seuls les fichiers déclarés et `rapports/01-socle-serveur.md` sont modifiés : `git diff --name-only origin/main...HEAD`
- [ ] Aucun test désactivé, ignoré ou supprimé : `git diff origin/main...HEAD | grep -nE '^-.*(def test_|it\(|test\()|skip|xfail|\.only\('` ne rend rien d'inquiétant
- [ ] Aucune valeur de secret ni domaine réel hors `.example` et `.test` dans les jeux d'essai : `git diff origin/main...HEAD | grep -nEi 'password=|secret=|\.fr\b'` relu ligne à ligne
- [ ] Aucun mot interdit par I2 dans les textes ajoutés : `git diff origin/main...HEAD | grep -niE 'fraudul|pirate|escroc|arnaque'` ne rend rien
- [ ] Versions des dépendances ajoutées figées dans le verrou et vérifiées à la source (rapport de session)
