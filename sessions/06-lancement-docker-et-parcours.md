---
numero: "06"
titre: "Lancement par Docker Compose et parcours de bout en bout"
phase: "0"
depend_de: ["02", "05"]
environnement: CLOUD
precision_environnement: "Docker et navigateur absents du conteneur : `ci/parcours.sh` est vérifié en CI"
complexite: 3
fichiers_declares:
  - "compose.yaml"
  - ".env.example"
  - "scripts/initialiser-env.sh"
  - "serveur/Dockerfile"
  - "serveur/.dockerignore"
  - "interface/Dockerfile"
  - "interface/.dockerignore"
  - "interface/serveur-web/"
  - "e2e/"
  - "ci/parcours.sh"
  - "README.md"
  - "docs/LANCEMENT.md"
criteres:
  1: "`docker compose up -d` lance la base, l'API, le travailleur et l'interface ; le port publié écoute sur `127.0.0.1` par défaut (Q1) ; la commande est documentée dans `README.md`"
  2: "`scripts/initialiser-env.sh` génère un `.env` avec un mot de passe de base et une clé de session aléatoires, sans écraser un `.env` existant ; `.env.example` ne contient que des noms de variables"
  3: "`bash ci/parcours.sh` construit et lance l'application par Docker Compose, exécute Playwright avec les contrôles axe-core, écrit `junit/parcours.xml` et arrête les conteneurs même en cas d'échec"
  4: "Le parcours `e2e/tests/connexion.spec.ts` crée un administrateur par `docker compose run`, se connecte puis se déconnecte, sans aucune violation axe de niveau A ou AA"
  5: "Un fichier ajouté dans `e2e/tests/` est exécuté par `ci/parcours.sh` sans autre modification, et l'outil commun `e2e/outils/accessibilite.ts` est réutilisable"
  6: "La durée de `ci/parcours.sh` en CI est relevée dans le rapport et les trois scripts tiennent dans les 45 minutes du job"
  7: "CI verte sur la PR (job `verifications`), artefact `junit` publié ; rapport `rapports/06-lancement-docker-et-parcours.md` poussé"
recette: sessions/06-lancement-docker-et-parcours.recette.md
---

# Session 06 — Lancement par Docker Compose et parcours de bout en bout

## Objectif

Lancer toute l'application en une commande documentée et poser le script des parcours de bout en bout avec contrôles d'accessibilité.

## Spécification de référence

§ 8 (Docker Compose, une seule commande), § 10 (`ci/parcours.sh`), § 12 (lancement en une commande) ; réponse Q1 (écoute sur 127.0.0.1).

## Dépendances

Sessions fusionnées avant celle-ci : 02, 05.

## Périmètre

- `compose.yaml` : services `base` (PostgreSQL, volume nommé), `api` (migrations `alembic upgrade heads` au démarrage), `travailleur`, `interface` (fichiers construits servis par un serveur web statique qui relaie `/api` vers l'API) ; seul `interface` publie un port, sur `127.0.0.1`.
- Images : `serveur/Dockerfile` (uv, utilisateur non root), `interface/Dockerfile` (construction Node.js 24 puis service statique) ; versions d'images vérifiées et figées par étiquette précise.
- `scripts/initialiser-env.sh` et `.env.example` (`SENTINELLE_BASE_DE_DONNEES_URL`, `SENTINELLE_CLE_SESSION`, `POSTGRES_PASSWORD`, `SENTINELLE_COOKIE_SECURE`…).
- Projet Playwright dans `e2e/` (son propre `package.json` et verrou), `@axe-core/playwright`, rapport JUnit ; navigateur installé par le script en CI.
- `ci/parcours.sh`, `README.md` (présentation et lancement), `docs/LANCEMENT.md`.

## Hors périmètre

- Exposition derrière un proxy HTTPS (session 27).
- Mode démonstration (session 18).

## Points d'extension et fichiers partagés

- Point d'extension `e2e/tests/` : chaque session d'écran ajoute son propre fichier de parcours.
- `compose.yaml` et `.env.example` sont aussi modifiés par la session 27 ; `serveur/Dockerfile` par la session 28 ; `README.md` par la session 33. Toutes dépendent de celle-ci.

## Tests et documentation à adapter (recherche faite par le planificateur)

Recherche dans les sessions 01, 02, 03 et 05 : `ci/serveur.sh` et `ci/interface.sh` ne sont pas modifiés ; `docs/DEVELOPPEMENT.md` (session 01) reste inchangé, `docs/LANCEMENT.md` est un nouveau document. `README.md` ne contient que le titre du dépôt.

Avant de modifier un nom, une route, un message ou un format existant, l'agent relance `git grep -n` sur tout le dépôt. S'il trouve un test ou un document qui le fige et qui n'est pas dans `fichiers_declares`, il s'arrête et le déclare dans son compte rendu au lieu de le modifier.

## Critères d'acceptation

Voir l'en-tête : ils sont numérotés et font foi. Le rapport `rapports/06-lancement-docker-et-parcours.md` les reprend un par un, avec la preuve de chacun.

## Environnement et vérifications

`CLOUD` (Docker et navigateur absents du conteneur : `ci/parcours.sh` est vérifié en CI). Tests unitaires lancés dans le conteneur des agents quand l'outil est présent ; le reste est vérifié par la CI, et le rapport dit ce qui n'a pas pu être lancé localement. Moins de 3 000 lignes modifiées, fichiers de verrouillage exclus (§ 10). Exemples et jeux d'essai : communes fictives et domaines `.example` ou `.test` uniquement.
