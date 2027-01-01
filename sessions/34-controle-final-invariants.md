---
numero: "34"
titre: "Contrôle final des invariants et de l'accessibilité"
phase: "3"
depend_de: ["33"]
environnement: CLOUD
precision_environnement: "tests marqués `base` et parcours vérifiés en CI (pas de Docker dans le conteneur des agents)"
complexite: 2
fichiers_declares:
  - "docs/INVARIANTS.md"
  - "serveur/tests/invariants/"
  - "e2e/tests/accessibilite.spec.ts"
  - "e2e/tests/liens-neutralises.spec.ts"
criteres:
  1: "`docs/INVARIANTS.md` associe chaque règle I1 à I7 à au moins un test automatisé nommé, ou explique pourquoi elle ne se vérifie pas par un test ; un test vérifie que chaque test cité existe"
  2: "Le parcours `e2e/tests/accessibilite.spec.ts` visite toutes les pages dans les thèmes clair et sombre, à 390 px et 1440 px, sans violation axe de niveau A ou AA, et les parcourt au clavier seul"
  3: "Le parcours `e2e/tests/liens-neutralises.spec.ts` vérifie qu'aucune page n'affiche une adresse examinée sous forme de lien `<a href>`"
  4: "Les trois scripts `ci/serveur.sh`, `ci/interface.sh` et `ci/parcours.sh` passent sur la PR et tiennent dans les 45 minutes du job ; leurs durées sont relevées dans le rapport"
  5: "CI verte sur la PR (job `verifications`), artefact `junit` publié ; rapport `rapports/34-controle-final-invariants.md` poussé"
recette: sessions/34-controle-final-invariants.recette.md
---

# Session 34 — Contrôle final des invariants et de l'accessibilité

## Objectif

Vérifier de bout en bout les critères d'acceptation du § 12 et les invariants I1 à I7.

## Spécification de référence

§ 2 (I1 à I7), § 7 (accessibilité), § 12.

## Dépendances

Sessions fusionnées avant celle-ci : 33.

## Périmètre

- Matrice des invariants, tests de cohérence, parcours transverses d'accessibilité et de neutralisation des liens.

## Hors périmètre

- Corriger un défaut trouvé dans une autre session : il est décrit dans le rapport et devient une session de correction.

## Points d'extension et fichiers partagés

- N'ajoute que des fichiers.

## Tests et documentation à adapter (recherche faite par le planificateur)

Recherche dans toutes les sessions en amont : aucun test n'est modifié ; les nouveaux tests ne lisent que l'application lancée et les noms de tests existants.

Avant de modifier un nom, une route, un message ou un format existant, l'agent relance `git grep -n` sur tout le dépôt. S'il trouve un test ou un document qui le fige et qui n'est pas dans `fichiers_declares`, il s'arrête et le déclare dans son compte rendu au lieu de le modifier.

## Critères d'acceptation

Voir l'en-tête : ils sont numérotés et font foi. Le rapport `rapports/34-controle-final-invariants.md` les reprend un par un, avec la preuve de chacun.

## Environnement et vérifications

`CLOUD` (tests marqués `base` et parcours vérifiés en CI (pas de Docker dans le conteneur des agents)). Tests unitaires lancés dans le conteneur des agents quand l'outil est présent ; le reste est vérifié par la CI, et le rapport dit ce qui n'a pas pu être lancé localement. Moins de 3 000 lignes modifiées, fichiers de verrouillage exclus (§ 10). Exemples et jeux d'essai : communes fictives et domaines `.example` ou `.test` uniquement.
