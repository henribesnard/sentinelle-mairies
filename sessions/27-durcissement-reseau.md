---
numero: "27"
titre: "Durcissement réseau et exposition derrière un proxy HTTPS"
phase: "2"
depend_de: ["06"]
environnement: CLOUD
precision_environnement: "tests marqués `base` et parcours vérifiés en CI (pas de Docker dans le conteneur des agents)"
complexite: 2
fichiers_declares:
  - "serveur/src/sentinelle/api/application.py"
  - "serveur/src/sentinelle/api/proxy.py"
  - "serveur/src/sentinelle/comptes/limitation.py"
  - "serveur/src/sentinelle/comptes/cookies.py"
  - "serveur/tests/reseau/"
  - "serveur/tests/comptes/test_cookies.py"
  - "serveur/tests/comptes/test_limitation.py"
  - "compose.yaml"
  - ".env.example"
  - "docs/EXPOSITION.md"
criteres:
  1: "Le port publié écoute sur `127.0.0.1` par défaut ; écouter sur une autre adresse exige de renseigner `SENTINELLE_ADRESSE_ECOUTE` (test de la configuration Compose)"
  2: "`X-Forwarded-For` et `X-Forwarded-Proto` ne sont pris en compte que s'ils viennent d'une adresse de `SENTINELLE_PROXYS_DE_CONFIANCE` (tests avec et sans proxy de confiance)"
  3: "Derrière un proxy HTTPS de confiance, les cookies portent `Secure` et la réponse porte `Strict-Transport-Security` ; `tests/comptes/test_cookies.py` vérifie toujours `HttpOnly` et `SameSite=Strict`"
  4: "La limitation des tentatives compte l'adresse du client transmise par le proxy de confiance, pas celle du proxy ; `tests/comptes/test_limitation.py` vérifie toujours 5 échecs en 15 minutes"
  5: "`docs/EXPOSITION.md` décrit l'exposition sur un réseau local derrière un proxy HTTPS géré par le porteur, avec un exemple de configuration non fourni dans Compose"
  6: "CI verte sur la PR (job `verifications`), artefact `junit` publié ; rapport `rapports/27-durcissement-reseau.md` poussé"
recette: sessions/27-durcissement-reseau.recette.md
---

# Session 27 — Durcissement réseau et exposition derrière un proxy HTTPS

## Objectif

Appliquer la réponse Q1 : écoute locale par défaut, exposition sur réseau local seulement derrière un proxy HTTPS géré par le porteur, documentée et testée.

## Spécification de référence

Réponse Q1 ; § 9 (sessions sûres), § 13 (pas d'hébergement public).

## Dépendances

Sessions fusionnées avant celle-ci : 06.

## Périmètre

- Intergiciel de proxy de confiance, cookies `Secure` et HSTS selon le schéma transmis par un proxy de confiance, adresse réelle du client pour la limitation.
- Variables `SENTINELLE_ADRESSE_ECOUTE`, `SENTINELLE_PROXYS_DE_CONFIANCE` dans `compose.yaml` et `.env.example`.
- `docs/EXPOSITION.md`.

## Hors périmètre

- Fournir un proxy ou un certificat (option C écartée par le porteur).

## Points d'extension et fichiers partagés

- Modifie `application.py` (sessions 01 et 03), `compose.yaml` et `.env.example` (session 06) : toutes en amont. Aucune autre session ne déclare ces fichiers ensuite, sauf `README.md` par la session 33.

## Tests et documentation à adapter (recherche faite par le planificateur)

Recherche dans les sessions 03 et 06 : `serveur/tests/comptes/test_cookies.py` et `test_limitation.py` (noms imposés à la session 03) figent la pose des cookies et le comptage des échecs, que celle-ci change : ils sont déclarés. `docs/SECURITE.md` (session 03) n'est pas modifié ; il renvoie au nouveau document si besoin par une suite. `e2e/tests/connexion.spec.ts` n'est pas touché (pas de proxy en CI).

Avant de modifier un nom, une route, un message ou un format existant, l'agent relance `git grep -n` sur tout le dépôt. S'il trouve un test ou un document qui le fige et qui n'est pas dans `fichiers_declares`, il s'arrête et le déclare dans son compte rendu au lieu de le modifier.

## Critères d'acceptation

Voir l'en-tête : ils sont numérotés et font foi. Le rapport `rapports/27-durcissement-reseau.md` les reprend un par un, avec la preuve de chacun.

## Environnement et vérifications

`CLOUD` (tests marqués `base` et parcours vérifiés en CI (pas de Docker dans le conteneur des agents)). Tests unitaires lancés dans le conteneur des agents quand l'outil est présent ; le reste est vérifié par la CI, et le rapport dit ce qui n'a pas pu être lancé localement. Moins de 3 000 lignes modifiées, fichiers de verrouillage exclus (§ 10). Exemples et jeux d'essai : communes fictives et domaines `.example` ou `.test` uniquement.
