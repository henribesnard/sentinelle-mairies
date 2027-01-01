---
numero: "12"
titre: "Jeu de référence et contrôle de non-régression de la détection"
phase: "1"
depend_de: ["10", "11"]
environnement: CLOUD
precision_environnement: "tests marqués `base` et parcours vérifiés en CI (pas de Docker dans le conteneur des agents)"
complexite: 2
fichiers_declares:
  - "serveur/tests/reference/"
  - "docs/QUALITE.md"
criteres:
  1: "`serveur/tests/reference/cas.csv` contient au moins 200 cas fictifs étiquetés (homonymes, offices de tourisme, écoles, clubs, commerces, imitations, adresses disparues)"
  2: "Un test calcule faux positifs et oublis et les compare à `serveur/tests/reference/metriques.json` ; il échoue si l'une des deux valeurs se dégrade"
  3: "Un test refuse tout domaine du jeu hors des extensions réservées `.example` et `.test` (§ 10, dépôt public)"
  4: "`docs/QUALITE.md` publie les métriques et explique comment justifier, dans la même PR, une dégradation acceptée"
  5: "CI verte sur la PR (job `verifications`), artefact `junit` publié ; rapport `rapports/12-jeu-de-reference.md` poussé"
recette: sessions/12-jeu-de-reference.recette.md
---

# Session 12 — Jeu de référence et contrôle de non-régression de la détection

## Objectif

Mesurer les faux positifs et les oublis de la détection sur un jeu fictif étiqueté, et refuser toute règle qui les dégrade.

## Spécification de référence

§ 10 (jeu de référence de 200 cas, résultats publiés, dégradation refusée) ; hypothèses Q8 et « jeu de référence » de la critique.

## Dépendances

Sessions fusionnées avant celle-ci : 10, 11.

## Périmètre

- Jeu fictif d'au moins 200 cas : communes, adresses officielles, noms Afnic et étiquette attendue (à examiner ou non), au format des données réelles.
- Test de non-régression : détection et score sur le jeu, comparaison à `metriques.json` (valeurs figées à la première mesure, Q8).
- `docs/QUALITE.md`.

## Hors périmètre

- Cas D1, D4 et redirections : ajoutés par les sessions 19, 23 et 22, qui déclarent ces fichiers.

## Points d'extension et fichiers partagés

- `cas.csv`, `metriques.json` et `docs/QUALITE.md` seront complétés par les sessions 19, 22 et 23 ; ce partage est voulu (une seule base de mesure).

## Tests et documentation à adapter (recherche faite par le planificateur)

Recherche dans les sessions 10 et 11 : leurs tests ne lisent pas `serveur/tests/reference/`. Rien à adapter.

Avant de modifier un nom, une route, un message ou un format existant, l'agent relance `git grep -n` sur tout le dépôt. S'il trouve un test ou un document qui le fige et qui n'est pas dans `fichiers_declares`, il s'arrête et le déclare dans son compte rendu au lieu de le modifier.

## Critères d'acceptation

Voir l'en-tête : ils sont numérotés et font foi. Le rapport `rapports/12-jeu-de-reference.md` les reprend un par un, avec la preuve de chacun.

## Environnement et vérifications

`CLOUD` (tests marqués `base` et parcours vérifiés en CI (pas de Docker dans le conteneur des agents)). Tests unitaires lancés dans le conteneur des agents quand l'outil est présent ; le reste est vérifié par la CI, et le rapport dit ce qui n'a pas pu être lancé localement. Moins de 3 000 lignes modifiées, fichiers de verrouillage exclus (§ 10). Exemples et jeux d'essai : communes fictives et domaines `.example` ou `.test` uniquement.
