---
numero: "24"
titre: "Décisions des relecteurs"
phase: "2"
depend_de: ["15"]
environnement: CLOUD
precision_environnement: "tests marqués `base` et parcours vérifiés en CI (pas de Docker dans le conteneur des agents)"
complexite: 2
fichiers_declares:
  - "serveur/src/sentinelle/decisions/"
  - "serveur/src/sentinelle/modeles/decisions.py"
  - "serveur/src/sentinelle/api/routes/cas_decisions.py"
  - "serveur/migrations/versions/*_decisions.py"
  - "serveur/tests/decisions/"
  - "interface/src/pages/cas/sections/decision.tsx"
  - "interface/src/pages/cas/sections/decision.test.tsx"
  - "e2e/tests/decision.spec.ts"
criteres:
  1: "`POST /api/cas/{id}/decisions` (relecteur, administrateur) enregistre « Légitime », « À surveiller » ou « Préoccupant » avec un motif obligatoire ; un motif vide renvoie 422 (tests)"
  2: "Une décision se corrige par une nouvelle décision et `GET /api/cas/{id}/decisions` rend tout l'historique (test marqué `base`)"
  3: "Un lecteur reçoit 403 en écriture et ne lit les décisions que des cas de ses communes (test marqué `base`)"
  4: "Chaque décision est journalisée et l'état du cas suit la dernière décision (test)"
  5: "L'état préoccupant s'affiche « jugé préoccupant par un relecteur » (I2, test)"
  6: "La section `decision` de la fiche et le parcours `e2e/tests/decision.spec.ts` décident puis corrigent un cas, sans violation axe"
  7: "CI verte sur la PR (job `verifications`), artefact `junit` publié ; rapport `rapports/24-decisions.md` poussé"
recette: sessions/24-decisions.recette.md
---

# Session 24 — Décisions des relecteurs

## Objectif

Permettre au relecteur de décider d'un cas avec un motif, de corriger sa décision et d'en garder l'historique.

## Spécification de référence

§ 6.4, § 3, § 9 (décision journalisée), I2, I3 ; réponse Q2 (une décision vaut pour toutes les communes rattachées).

## Dépendances

Sessions fusionnées avant celle-ci : 15.

## Périmètre

- Modèle et service des décisions, route, section de fiche, parcours.

## Hors périmètre

- Liste des adresses légitimes et retour des cas (session 25).

## Points d'extension et fichiers partagés

- Ajoute des fichiers dans `routes/`, `modeles/`, `cas/sections/` et `e2e/tests/`.

## Tests et documentation à adapter (recherche faite par le planificateur)

Recherche dans les sessions 04, 11, 14 et 15 : l'état d'un cas est défini en session 04 et n'est pas modifié ; `tests/score/` vérifie qu'un recalcul ne touche pas l'état (inchangé). Aucun test ne fige l'état `nouveau` d'un cas décidé.

Avant de modifier un nom, une route, un message ou un format existant, l'agent relance `git grep -n` sur tout le dépôt. S'il trouve un test ou un document qui le fige et qui n'est pas dans `fichiers_declares`, il s'arrête et le déclare dans son compte rendu au lieu de le modifier.

## Critères d'acceptation

Voir l'en-tête : ils sont numérotés et font foi. Le rapport `rapports/24-decisions.md` les reprend un par un, avec la preuve de chacun.

## Environnement et vérifications

`CLOUD` (tests marqués `base` et parcours vérifiés en CI (pas de Docker dans le conteneur des agents)). Tests unitaires lancés dans le conteneur des agents quand l'outil est présent ; le reste est vérifié par la CI, et le rapport dit ce qui n'a pas pu être lancé localement. Moins de 3 000 lignes modifiées, fichiers de verrouillage exclus (§ 10). Exemples et jeux d'essai : communes fictives et domaines `.example` ou `.test` uniquement.
