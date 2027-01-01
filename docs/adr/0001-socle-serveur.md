# ADR 0001 — Socle du serveur

- Date : 1er janvier 2027
- Statut : acceptée
- Session : 01

## Contexte

La spécification (§ 8) impose Python 3.12, FastAPI, PostgreSQL et `uv`. Le plan prévoit une trentaine de sessions, souvent menées en parallèle, qui ajoutent chacune des routes, des commandes, des modèles et une migration. Elles ne doivent pas avoir à modifier un fichier commun pour se brancher, sinon elles se gênent. La CI (§ 10) lance `ci/serveur.sh` avec Docker ; le conteneur des agents n'a ni Docker ni PostgreSQL.

## Décisions

1. **Accès à la base synchrone** : SQLAlchemy 2 en mode synchrone avec le pilote psycopg 3. Les routes qui touchent la base sont des fonctions ordinaires (FastAPI les exécute dans un groupe de fils). Les travaux de fond, les imports en flux et les migrations utilisent le même code, sans boucle asynchrone. Le débit attendu (un poste, quelques utilisateurs) ne justifie pas la complexité de l'asynchrone.
2. **Découverte par paquet** : `sentinelle.decouverte.importer_modules` importe chaque module d'un paquet, par ordre alphabétique, en ignorant les noms en `_` et sans masquer les erreurs d'import. Elle sert aux routes (`router`), aux commandes (`enregistrer`) et aux modèles (import pour déclarer les tables). Plutôt que des points d'entrée de paquet (`entry points`), qui demanderaient de modifier `pyproject.toml` à chaque ajout, un fichier déposé suffit.
3. **Routes sous `/api`** : l'application monte chaque routeur avec le préfixe `/api`. Toute l'API est ainsi sous un seul chemin, facile à relayer par le serveur web de l'interface. La documentation interactive d'OpenAPI n'est pas publiée (rien de public, I4).
4. **Commande en `argparse`** : la bibliothèque standard suffit pour une poignée de commandes d'exploitation, sans dépendance supplémentaire. Le registre `Commandes` masque l'objet privé d'`argparse`.
5. **Configuration par `pydantic-settings`** : une classe de base `ConfigurationDeBase` fixe le préfixe `SENTINELLE_` ; chaque module déclare sa classe.
6. **Migrations à têtes multiples** : une révision racine vide (`0001`) ; chaque session part de la racine ou de la révision dont elle dépend, et `alembic upgrade heads` applique toutes les têtes. Cela évite de fusionner les migrations à chaque intégration de sessions parallèles.
7. **`GET /api/sante` répond 200 tant que l'application tourne** et dit si la base répond (`ok` ou `indisponible`), sans détail d'erreur ni adresse.
8. **Tests `base`** : sautés sans `SENTINELLE_BASE_DE_DONNEES_URL_TEST`, sauf si `CI=true` où la session de tests est refusée ; `ci/serveur.sh` refuse aussi de tourner en CI sans Docker. Chaque test `base` travaille sur une base neuve créée sur le serveur d'essai, puis supprimée.

## Conséquences

- Une session ajoute ses fichiers sans toucher `application.py`, `cli.py`, `env.py` ni `config.py`.
- Un module mal écrit dans un point d'extension casse le démarrage au lieu d'être ignoré : c'est voulu, l'erreur se voit tout de suite dans les tests.
- L'ordre de montage des routes est alphabétique : deux modules ne doivent pas déclarer le même chemin.
- Une migration qui dépend d'une autre session doit le dire par `down_revision` ou `depends_on`, sinon l'ordre entre têtes n'est pas garanti.
