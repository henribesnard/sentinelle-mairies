---
numero: "17"
titre: "Écrans des réglages du score et du journal"
phase: "1"
depend_de: ["06", "11"]
environnement: CLOUD
precision_environnement: "tests marqués `base` et parcours vérifiés en CI (pas de Docker dans le conteneur des agents)"
complexite: 2
fichiers_declares:
  - "serveur/src/sentinelle/api/routes/journal.py"
  - "serveur/src/sentinelle/travaux/taches/purge_journal.py"
  - "serveur/tests/api_journal/"
  - "interface/src/pages/reglages/"
  - "interface/src/pages/journal/"
  - "e2e/tests/reglages-journal.spec.ts"
criteres:
  1: "La page `reglages` montre le poids de chaque signal et son explication ; l'administrateur le modifie, le relecteur le lit sans pouvoir le changer (tests)"
  2: "`GET /api/journal` (administrateur seulement) filtre par action, acteur et période et pagine par 100 (tests)"
  3: "Une tâche planifiée purge les entrées du journal plus anciennes que la durée de conservation, 365 jours par défaut et configurable (test marqué `base`)"
  4: "La page `journal` affiche chaque entrée en texte échappé, avec des filtres utilisables au clavier (tests)"
  5: "Le parcours `e2e/tests/reglages-journal.spec.ts` change un poids puis retrouve l'entrée correspondante dans le journal, sans violation axe"
  6: "CI verte sur la PR (job `verifications`), artefact `junit` publié ; rapport `rapports/17-reglages-et-journal.md` poussé"
recette: sessions/17-reglages-et-journal.recette.md
---

# Session 17 — Écrans des réglages du score et du journal

## Objectif

Donner à l'administrateur l'écran de réglage des poids et la lecture du journal des actions importantes.

## Spécification de référence

§ 5.3 (poids réglables), § 7 (réglages, journal), § 9 (journal).

## Dépendances

Sessions fusionnées avant celle-ci : 06, 11.

## Périmètre

- Route de lecture du journal et tâche de purge.
- Pages `reglages/` et `journal/`.
- Parcours de bout en bout.

## Hors périmètre

- Modifier la route des réglages (session 11).

## Points d'extension et fichiers partagés

- N'ajoute que des fichiers dans les points d'extension.

## Tests et documentation à adapter (recherche faite par le planificateur)

Recherche dans les sessions 03, 06 et 11 : `serveur/tests/score/` teste `PUT /api/reglages/score` sans l'écran ; `serveur/tests/comptes/` teste `journaliser` sans route de lecture. Rien à adapter.

Avant de modifier un nom, une route, un message ou un format existant, l'agent relance `git grep -n` sur tout le dépôt. S'il trouve un test ou un document qui le fige et qui n'est pas dans `fichiers_declares`, il s'arrête et le déclare dans son compte rendu au lieu de le modifier.

## Critères d'acceptation

Voir l'en-tête : ils sont numérotés et font foi. Le rapport `rapports/17-reglages-et-journal.md` les reprend un par un, avec la preuve de chacun.

## Environnement et vérifications

`CLOUD` (tests marqués `base` et parcours vérifiés en CI (pas de Docker dans le conteneur des agents)). Tests unitaires lancés dans le conteneur des agents quand l'outil est présent ; le reste est vérifié par la CI, et le rapport dit ce qui n'a pas pu être lancé localement. Moins de 3 000 lignes modifiées, fichiers de verrouillage exclus (§ 10). Exemples et jeux d'essai : communes fictives et domaines `.example` ou `.test` uniquement.
