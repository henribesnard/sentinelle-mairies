---
numero: "31"
titre: "Fiche d'une commune"
phase: "3"
depend_de: ["15", "24"]
environnement: CLOUD
precision_environnement: "tests marqués `base` et parcours vérifiés en CI (pas de Docker dans le conteneur des agents)"
complexite: 2
fichiers_declares:
  - "serveur/src/sentinelle/api/routes/communes_fiche.py"
  - "serveur/tests/api_commune/"
  - "interface/src/pages/commune/"
  - "interface/src/pages/cas/sections/communes.tsx"
  - "interface/src/pages/cas/sections/communes.test.tsx"
  - "e2e/tests/fiche-commune.spec.ts"
criteres:
  1: "`GET /api/communes/{code_insee}` renvoie les informations ANCT conservées, les adresses officielles avec leur historique et les cas rattachés ; un lecteur hors de cette commune reçoit 404 (test marqué `base`)"
  2: "La page `commune` affiche chaque information avec sa source et sa date, « inconnue » quand elle manque (I6, tests)"
  3: "La section `communes` de la fiche d'un cas mène à la fiche de chaque commune rattachée (test)"
  4: "Le parcours `e2e/tests/fiche-commune.spec.ts` ouvre une fiche de commune depuis une fiche de cas, sans violation axe"
  5: "CI verte sur la PR (job `verifications`), artefact `junit` publié ; rapport `rapports/31-fiche-commune.md` poussé"
recette: sessions/31-fiche-commune.recette.md
---

# Session 31 — Fiche d'une commune

## Objectif

Réunir pour une commune ses adresses officielles, leur historique et ses cas.

## Spécification de référence

§ 7 (fiche d'une commune), § 3, I6.

## Dépendances

Sessions fusionnées avant celle-ci : 15, 24.

## Périmètre

- Route, page, section de la fiche d'un cas, parcours.

## Hors périmètre

- Modifier les données ANCT conservées.

## Points d'extension et fichiers partagés

- Ajoute `cas/sections/communes.tsx` et une page.

## Tests et documentation à adapter (recherche faite par le planificateur)

Recherche dans les sessions 15, 16 et 24 : `GET /api/communes/recherche` (session 16) vit dans un autre fichier de routes ; le chemin `/api/communes/{code_insee}` ne doit pas capturer `recherche` (test à ajouter ici). Aucun test existant à modifier.

Avant de modifier un nom, une route, un message ou un format existant, l'agent relance `git grep -n` sur tout le dépôt. S'il trouve un test ou un document qui le fige et qui n'est pas dans `fichiers_declares`, il s'arrête et le déclare dans son compte rendu au lieu de le modifier.

## Critères d'acceptation

Voir l'en-tête : ils sont numérotés et font foi. Le rapport `rapports/31-fiche-commune.md` les reprend un par un, avec la preuve de chacun.

## Environnement et vérifications

`CLOUD` (tests marqués `base` et parcours vérifiés en CI (pas de Docker dans le conteneur des agents)). Tests unitaires lancés dans le conteneur des agents quand l'outil est présent ; le reste est vérifié par la CI, et le rapport dit ce qui n'a pas pu être lancé localement. Moins de 3 000 lignes modifiées, fichiers de verrouillage exclus (§ 10). Exemples et jeux d'essai : communes fictives et domaines `.example` ou `.test` uniquement.
