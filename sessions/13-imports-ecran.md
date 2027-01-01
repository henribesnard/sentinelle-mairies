---
numero: "13"
titre: "API et écran des imports"
phase: "1"
depend_de: ["06", "07", "08"]
environnement: CLOUD
precision_environnement: "tests marqués `base` et parcours vérifiés en CI (pas de Docker dans le conteneur des agents)"
complexite: 2
fichiers_declares:
  - "serveur/src/sentinelle/api/routes/imports.py"
  - "serveur/tests/api_imports/"
  - "interface/src/pages/imports/"
  - "e2e/tests/imports.spec.ts"
  - "e2e/donnees/anct-essai.csv.gz"
criteres:
  1: "`POST /api/imports` (administrateur) lance un import ANCT ou Afnic depuis la source ou un fichier déposé ; un second import lancé pendant le premier est mis en attente (test)"
  2: "`GET /api/imports` et `GET /api/imports/{id}` renvoient état, avancement, résultat et erreurs, pour l'administrateur seulement (403 sinon, test)"
  3: "Les planifications valent par défaut ANCT chaque nuit et Afnic chaque semaine (Q7) ; l'administrateur les modifie et chaque modification est journalisée (test)"
  4: "Un fichier déposé au-delà de la taille maximale configurée est refusé avec un message explicite (test)"
  5: "La page `imports` affiche avancement, résultat, erreurs avec l'action suivante, date de chaque source et mention de la source et de la licence (tests Vitest)"
  6: "Le parcours `e2e/tests/imports.spec.ts` dépose un fichier ANCT synthétique, suit l'import jusqu'à la fin et ne relève aucune violation axe"
  7: "CI verte sur la PR (job `verifications`), artefact `junit` publié ; rapport `rapports/13-imports-ecran.md` poussé"
recette: sessions/13-imports-ecran.recette.md
---

# Session 13 — API et écran des imports

## Objectif

Permettre à l'administrateur de lancer, planifier et suivre les imports, et d'en voir les erreurs.

## Spécification de référence

§ 6.1, § 7 (écran des imports, états expliqués), § 4.5 (mention de la source), § 9 (journal) ; hypothèse Q7.

## Dépendances

Sessions fusionnées avant celle-ci : 06, 07, 08.

## Périmètre

- Routes d'imports (lancement, dépôt de fichier, liste, détail, planifications).
- Page `interface/src/pages/imports/` (point d'extension des pages).
- Parcours de bout en bout et son fichier d'essai fictif.

## Hors périmètre

- Modifier les imports eux-mêmes (sessions 07 et 08).

## Points d'extension et fichiers partagés

- N'ajoute que des fichiers dans les points d'extension des routes, des pages et des parcours.

## Tests et documentation à adapter (recherche faite par le planificateur)

Recherche dans les sessions 06, 07 et 08 : `e2e/tests/connexion.spec.ts` ne fige pas le menu ; `serveur/tests/imports_anct/` et `imports_afnic/` appellent les imports directement. Rien à adapter.

Avant de modifier un nom, une route, un message ou un format existant, l'agent relance `git grep -n` sur tout le dépôt. S'il trouve un test ou un document qui le fige et qui n'est pas dans `fichiers_declares`, il s'arrête et le déclare dans son compte rendu au lieu de le modifier.

## Critères d'acceptation

Voir l'en-tête : ils sont numérotés et font foi. Le rapport `rapports/13-imports-ecran.md` les reprend un par un, avec la preuve de chacun.

## Environnement et vérifications

`CLOUD` (tests marqués `base` et parcours vérifiés en CI (pas de Docker dans le conteneur des agents)). Tests unitaires lancés dans le conteneur des agents quand l'outil est présent ; le reste est vérifié par la CI, et le rapport dit ce qui n'a pas pu être lancé localement. Moins de 3 000 lignes modifiées, fichiers de verrouillage exclus (§ 10). Exemples et jeux d'essai : communes fictives et domaines `.example` ou `.test` uniquement.
