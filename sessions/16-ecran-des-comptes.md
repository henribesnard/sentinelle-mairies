---
numero: "16"
titre: "Écran des comptes et attribution des communes"
phase: "1"
depend_de: ["04", "06"]
environnement: CLOUD
precision_environnement: "tests marqués `base` et parcours vérifiés en CI (pas de Docker dans le conteneur des agents)"
complexite: 2
fichiers_declares:
  - "serveur/src/sentinelle/api/routes/communes_recherche.py"
  - "serveur/tests/api_communes_recherche/"
  - "interface/src/pages/comptes/"
  - "e2e/tests/comptes.spec.ts"
criteres:
  1: "La page `comptes` (administrateur) liste les comptes, en crée un avec son rôle, le désactive et réinitialise son mot de passe, affiché une seule fois (tests)"
  2: "L'administrateur attribue des communes à un lecteur par une recherche sur le nom ou le code INSEE (`GET /api/communes/recherche`, test)"
  3: "Un relecteur ou un lecteur qui ouvre `/comptes` voit un message d'accès refusé, et l'API lui renvoie 403 (tests)"
  4: "Le parcours `e2e/tests/comptes.spec.ts` crée un lecteur, lui attribue une commune et le connecte, sans violation axe"
  5: "CI verte sur la PR (job `verifications`), artefact `junit` publié ; rapport `rapports/16-ecran-des-comptes.md` poussé"
recette: sessions/16-ecran-des-comptes.recette.md
---

# Session 16 — Écran des comptes et attribution des communes

## Objectif

Permettre à l'administrateur de gérer les comptes et les communes des lecteurs depuis l'interface.

## Spécification de référence

§ 3, § 7 (écran des comptes), § 9 (gestion des comptes journalisée) ; hypothèses Q12 et « comptes » de la critique.

## Dépendances

Sessions fusionnées avant celle-ci : 04, 06.

## Périmètre

- Route de recherche de communes (session authentifiée).
- Page `comptes/`.
- Parcours de bout en bout.

## Hors périmètre

- Modifier les routes de comptes ou d'attribution (sessions 03 et 04).

## Points d'extension et fichiers partagés

- N'ajoute que des fichiers dans les points d'extension.

## Tests et documentation à adapter (recherche faite par le planificateur)

Recherche dans les sessions 03, 04 et 06 : `serveur/tests/comptes/` et `serveur/tests/domaine/` appellent les routes existantes, inchangées ici.

Avant de modifier un nom, une route, un message ou un format existant, l'agent relance `git grep -n` sur tout le dépôt. S'il trouve un test ou un document qui le fige et qui n'est pas dans `fichiers_declares`, il s'arrête et le déclare dans son compte rendu au lieu de le modifier.

## Critères d'acceptation

Voir l'en-tête : ils sont numérotés et font foi. Le rapport `rapports/16-ecran-des-comptes.md` les reprend un par un, avec la preuve de chacun.

## Environnement et vérifications

`CLOUD` (tests marqués `base` et parcours vérifiés en CI (pas de Docker dans le conteneur des agents)). Tests unitaires lancés dans le conteneur des agents quand l'outil est présent ; le reste est vérifié par la CI, et le rapport dit ce qui n'a pas pu être lancé localement. Moins de 3 000 lignes modifiées, fichiers de verrouillage exclus (§ 10). Exemples et jeux d'essai : communes fictives et domaines `.example` ou `.test` uniquement.
