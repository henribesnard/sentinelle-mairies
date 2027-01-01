---
numero: "29"
titre: "Tableau de bord"
phase: "3"
depend_de: ["24"]
environnement: CLOUD
precision_environnement: "tests marqués `base` et parcours vérifiés en CI (pas de Docker dans le conteneur des agents)"
complexite: 2
fichiers_declares:
  - "serveur/src/sentinelle/api/routes/tableau_de_bord.py"
  - "serveur/tests/tableau_de_bord/"
  - "interface/src/pages/tableau-de-bord/"
  - "e2e/tests/tableau-de-bord.spec.ts"
criteres:
  1: "`GET /api/tableau-de-bord` renvoie le nombre de cas par état, leur évolution hebdomadaire sur 12 semaines et la date de dernière mise à jour de chaque source ; un lecteur n'y compte que ses communes (test marqué `base`)"
  2: "La page `tableau-de-bord` présente chiffres et évolution, avec un tableau équivalent à chaque graphique (tests)"
  3: "Une section ajoutée dans `interface/src/pages/tableau-de-bord/sections/` s'affiche sans autre modification (test avec une section factice)"
  4: "Le parcours `e2e/tests/tableau-de-bord.spec.ts` vérifie l'affichage à 390 px et 1440 px, sans violation axe"
  5: "CI verte sur la PR (job `verifications`), artefact `junit` publié ; rapport `rapports/29-tableau-de-bord.md` poussé"
recette: sessions/29-tableau-de-bord.recette.md
---

# Session 29 — Tableau de bord

## Objectif

Donner une vue d'ensemble des cas et de la fraîcheur des sources.

## Spécification de référence

§ 6.7, § 7 (équivalent en tableau, information pas seulement par la couleur).

## Dépendances

Sessions fusionnées avant celle-ci : 24.

## Périmètre

- Route d'agrégats filtrée par `filtrer_cas_visibles`, page et point d'extension `tableau-de-bord/sections/` (la carte s'y ajoute).

## Hors périmètre

- Carte (session 30).

## Points d'extension et fichiers partagés

- Crée le point d'extension `interface/src/pages/tableau-de-bord/sections/`.

## Tests et documentation à adapter (recherche faite par le planificateur)

Recherche dans les sessions 05 et 24 : le test de découverte des pages utilise des pages factices ; la page d'arrivée après connexion reste la première du menu (rang déclaré par la page). Rien à adapter.

Avant de modifier un nom, une route, un message ou un format existant, l'agent relance `git grep -n` sur tout le dépôt. S'il trouve un test ou un document qui le fige et qui n'est pas dans `fichiers_declares`, il s'arrête et le déclare dans son compte rendu au lieu de le modifier.

## Critères d'acceptation

Voir l'en-tête : ils sont numérotés et font foi. Le rapport `rapports/29-tableau-de-bord.md` les reprend un par un, avec la preuve de chacun.

## Environnement et vérifications

`CLOUD` (tests marqués `base` et parcours vérifiés en CI (pas de Docker dans le conteneur des agents)). Tests unitaires lancés dans le conteneur des agents quand l'outil est présent ; le reste est vérifié par la CI, et le rapport dit ce qui n'a pas pu être lancé localement. Moins de 3 000 lignes modifiées, fichiers de verrouillage exclus (§ 10). Exemples et jeux d'essai : communes fictives et domaines `.example` ou `.test` uniquement.
