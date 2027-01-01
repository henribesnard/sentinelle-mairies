---
numero: "32"
titre: "Exports CSV de la file d'examen"
phase: "3"
depend_de: ["14", "24"]
environnement: CLOUD
precision_environnement: "tests marqués `base` et parcours vérifiés en CI (pas de Docker dans le conteneur des agents)"
complexite: 2
fichiers_declares:
  - "serveur/src/sentinelle/exports/"
  - "serveur/src/sentinelle/api/routes/exports.py"
  - "serveur/tests/exports/"
  - "interface/src/pages/file-examen/actions/export.tsx"
  - "interface/src/pages/file-examen/actions/export.test.tsx"
  - "e2e/tests/export.spec.ts"
criteres:
  1: "`GET /api/exports/cas.csv` reprend les filtres de la file d'examen et contient adresse neutralisée, communes, score, signaux, état, dates et sources (Q9, test)"
  2: "Toute cellule qui commence par `=`, `+`, `-`, `@`, une tabulation ou un retour chariot est neutralisée (test)"
  3: "Relecteurs et administrateurs exportent tous les cas, un lecteur seulement ceux de ses communes, et chaque export est journalisé (test marqué `base`)"
  4: "Le bouton d'export apparaît dans la barre d'actions de la file, et le parcours `e2e/tests/export.spec.ts` télécharge un fichier CSV non vide"
  5: "CI verte sur la PR (job `verifications`), artefact `junit` publié ; rapport `rapports/32-exports-csv.md` poussé"
recette: sessions/32-exports-csv.recette.md
---

# Session 32 — Exports CSV de la file d'examen

## Objectif

Exporter la file d'examen filtrée sans risque d'injection de formules.

## Spécification de référence

§ 9 (exports CSV neutralisés, journal), § 11 (livraison 3) ; hypothèse Q9.

## Dépendances

Sessions fusionnées avant celle-ci : 14, 24.

## Périmètre

- Générateur CSV en flux, route, action de la file, parcours.

## Hors périmètre

- Autres formats d'export.

## Points d'extension et fichiers partagés

- Ajoute `file-examen/actions/export.tsx` dans le point d'extension créé par la session 14.

## Tests et documentation à adapter (recherche faite par le planificateur)

Recherche dans la session 14 : le test des actions de la file utilise une action factice. La route de liste (`cas_liste.py`) n'est pas modifiée : ses filtres sont réutilisés par import, pas recopiés.

Avant de modifier un nom, une route, un message ou un format existant, l'agent relance `git grep -n` sur tout le dépôt. S'il trouve un test ou un document qui le fige et qui n'est pas dans `fichiers_declares`, il s'arrête et le déclare dans son compte rendu au lieu de le modifier.

## Critères d'acceptation

Voir l'en-tête : ils sont numérotés et font foi. Le rapport `rapports/32-exports-csv.md` les reprend un par un, avec la preuve de chacun.

## Environnement et vérifications

`CLOUD` (tests marqués `base` et parcours vérifiés en CI (pas de Docker dans le conteneur des agents)). Tests unitaires lancés dans le conteneur des agents quand l'outil est présent ; le reste est vérifié par la CI, et le rapport dit ce qui n'a pas pu être lancé localement. Moins de 3 000 lignes modifiées, fichiers de verrouillage exclus (§ 10). Exemples et jeux d'essai : communes fictives et domaines `.example` ou `.test` uniquement.
