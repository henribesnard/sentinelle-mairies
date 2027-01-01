---
numero: "22"
titre: "Signaux observés et affichage des observations"
phase: "2"
depend_de: ["12", "15", "21"]
environnement: CLOUD
precision_environnement: "tests marqués `base` et parcours vérifiés en CI (pas de Docker dans le conteneur des agents)"
complexite: 2
fichiers_declares:
  - "serveur/src/sentinelle/score/signaux/messagerie_active.py"
  - "serveur/src/sentinelle/score/signaux/site_actif.py"
  - "serveur/src/sentinelle/score/signaux/titre_mairie.py"
  - "serveur/src/sentinelle/score/signaux/redirection_officielle.py"
  - "serveur/src/sentinelle/api/routes/cas_observations.py"
  - "serveur/tests/signaux_observes/"
  - "interface/src/pages/cas/sections/observations.tsx"
  - "interface/src/pages/cas/sections/observations.test.tsx"
  - "docs/SCORE.md"
  - "serveur/tests/reference/cas.csv"
  - "serveur/tests/reference/metriques.json"
  - "docs/QUALITE.md"
criteres:
  1: "Quatre signaux s'ajoutent dans `score/signaux/` : messagerie active, site actif, titre de page citant la mairie, redirection vers le site officiel (qui baisse le score et classe le cas « probablement légitime »), chacun testé"
  2: "`GET /api/cas/{id}/observations` renvoie les observations DNS et web datées, avec les mêmes règles d'accès que la fiche (test marqué `base`)"
  3: "La section `observations` de la fiche affiche le titre de page en texte échappé, jamais en HTML (test avec un titre contenant `<script>`)"
  4: "Le jeu de référence gagne au moins 20 cas de redirection vers le site officiel ; `metriques.json` est mis à jour et la variation justifiée dans `docs/QUALITE.md`"
  5: "CI verte sur la PR (job `verifications`), artefact `junit` publié ; rapport `rapports/22-signaux-observes.md` poussé"
recette: sessions/22-signaux-observes.recette.md
---

# Session 22 — Signaux observés et affichage des observations

## Objectif

Faire compter les observations dans le score et les montrer dans la fiche.

## Spécification de référence

§ 5.2 (redirection, probablement légitime), § 5.3, § 6.3 (observations datées), § 9 (contenu non fiable échappé).

## Dépendances

Sessions fusionnées avant celle-ci : 12, 15, 21.

## Périmètre

- Quatre fichiers de signaux, la route des observations, la section de fiche, le complément de `docs/SCORE.md` et du jeu de référence.

## Hors périmètre

- Notifications de changement (session 26).

## Points d'extension et fichiers partagés

- Ajoute des fichiers dans `score/signaux/` et `cas/sections/`. Partage voulu du jeu de référence avec les sessions 19 et 23.

## Tests et documentation à adapter (recherche faite par le planificateur)

Recherche dans les sessions 11, 12 et 15 : `tests/score/` utilise un signal factice et ne fige pas la liste des signaux ; `tests/reference/` lit `metriques.json` (déclaré) ; le test des sections de la fiche utilise une section factice. `docs/SCORE.md` (session 11) décrit les signaux : déclaré pour y ajouter les quatre nouveaux.

Avant de modifier un nom, une route, un message ou un format existant, l'agent relance `git grep -n` sur tout le dépôt. S'il trouve un test ou un document qui le fige et qui n'est pas dans `fichiers_declares`, il s'arrête et le déclare dans son compte rendu au lieu de le modifier.

## Critères d'acceptation

Voir l'en-tête : ils sont numérotés et font foi. Le rapport `rapports/22-signaux-observes.md` les reprend un par un, avec la preuve de chacun.

## Environnement et vérifications

`CLOUD` (tests marqués `base` et parcours vérifiés en CI (pas de Docker dans le conteneur des agents)). Tests unitaires lancés dans le conteneur des agents quand l'outil est présent ; le reste est vérifié par la CI, et le rapport dit ce qui n'a pas pu être lancé localement. Moins de 3 000 lignes modifiées, fichiers de verrouillage exclus (§ 10). Exemples et jeux d'essai : communes fictives et domaines `.example` ou `.test` uniquement.
