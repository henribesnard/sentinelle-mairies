---
numero: "23"
titre: "Détection D4 : ancienne adresse reprise"
phase: "2"
depend_de: ["12"]
environnement: CLOUD
precision_environnement: "tests marqués `base` et parcours vérifiés en CI (pas de Docker dans le conteneur des agents)"
complexite: 2
fichiers_declares:
  - "serveur/src/sentinelle/detection/regles/d4_reprise.py"
  - "serveur/src/sentinelle/detection/avis/d4_historique.py"
  - "serveur/tests/detection_d4/"
  - "docs/DETECTION-D4.md"
  - "serveur/tests/reference/cas.csv"
  - "serveur/tests/reference/metriques.json"
  - "docs/QUALITE.md"
criteres:
  1: "Un nom autrefois officiel dont la date de création est postérieure à la dernière date où il a été vu officiel, ou qui réapparaît après avoir été vu retiré, crée un cas D4 (un test par situation)"
  2: "Tant que l'historique ne compte qu'un seul import Afnic, D4 ne remonte rien et un avis de `detection/avis/` l'explique (test)"
  3: "Le cas D4 porte le signal « adresse autrefois officielle » avec les dates vues et leurs sources (test)"
  4: "Le jeu de référence gagne au moins 20 cas D4 fictifs ; `metriques.json` est mis à jour et la variation justifiée dans `docs/QUALITE.md`"
  5: "CI verte sur la PR (job `verifications`), artefact `junit` publié ; rapport `rapports/23-detection-d4.md` poussé"
recette: sessions/23-detection-d4.recette.md
---

# Session 23 — Détection D4 : ancienne adresse reprise

## Objectif

Repérer une ancienne adresse de mairie retirée puis enregistrée de nouveau.

## Spécification de référence

§ 5.1 D4 ; hypothèse « D4 » de la critique (historique à partir du premier import).

## Dépendances

Sessions fusionnées avant celle-ci : 12.

## Périmètre

- Règle D4 fondée sur l'historique des adresses officielles (session 07) et des états Afnic (session 08).
- Avis « historique insuffisant ».
- `docs/DETECTION-D4.md`, jeu de référence.

## Hors périmètre

- Archives Afnic antérieures au premier import (aucune n'est fournie).

## Points d'extension et fichiers partagés

- Ajoute des fichiers dans `regles/` et `avis/`. Partage voulu du jeu de référence avec les sessions 19 et 22 (jamais en même temps).

## Tests et documentation à adapter (recherche faite par le planificateur)

Recherche dans les sessions 09 et 12 : `tests/detection/` utilise des avis factices ; `tests/reference/` lit `metriques.json` (déclaré).

Avant de modifier un nom, une route, un message ou un format existant, l'agent relance `git grep -n` sur tout le dépôt. S'il trouve un test ou un document qui le fige et qui n'est pas dans `fichiers_declares`, il s'arrête et le déclare dans son compte rendu au lieu de le modifier.

## Critères d'acceptation

Voir l'en-tête : ils sont numérotés et font foi. Le rapport `rapports/23-detection-d4.md` les reprend un par un, avec la preuve de chacun.

## Environnement et vérifications

`CLOUD` (tests marqués `base` et parcours vérifiés en CI (pas de Docker dans le conteneur des agents)). Tests unitaires lancés dans le conteneur des agents quand l'outil est présent ; le reste est vérifié par la CI, et le rapport dit ce qui n'a pas pu être lancé localement. Moins de 3 000 lignes modifiées, fichiers de verrouillage exclus (§ 10). Exemples et jeux d'essai : communes fictives et domaines `.example` ou `.test` uniquement.
