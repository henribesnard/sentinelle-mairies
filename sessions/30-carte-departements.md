---
numero: "30"
titre: "Carte des cas par département"
phase: "3"
depend_de: ["29"]
environnement: CLOUD
precision_environnement: "Node.js peut manquer dans le conteneur : CI seule dans ce cas"
complexite: 2
fichiers_declares:
  - "interface/package.json"
  - "interface/package-lock.json"
  - "interface/src/pages/tableau-de-bord/sections/carte.tsx"
  - "interface/src/pages/tableau-de-bord/sections/carte.test.tsx"
  - "interface/src/carte/"
  - "interface/public/carte/"
  - "serveur/src/sentinelle/api/routes/tableau_de_bord_departements.py"
  - "serveur/tests/tableau_de_bord_departements/"
  - "e2e/tests/carte.spec.ts"
  - "docs/adr/0005-carte.md"
criteres:
  1: "L'ADR `docs/adr/0005-carte.md` fixe la bibliothèque de carte et la source des contours des départements (licence ouverte, version figée, obtenue par npm ou GitHub)"
  2: "Le fond de carte est embarqué : le parcours `e2e/tests/carte.spec.ts` bloque tout domaine externe et la carte s'affiche quand même, sans requête refusée"
  3: "Les départements d'outre-mer sont en encarts ; chaque département porte son nombre de cas, écrit en chiffres et pas seulement par la couleur (test)"
  4: "Un tableau équivalent, navigable au clavier, accompagne la carte, et l'attribution de la source des contours est affichée (tests)"
  5: "CI verte sur la PR (job `verifications`), artefact `junit` publié ; rapport `rapports/30-carte-departements.md` poussé"
recette: sessions/30-carte-departements.recette.md
---

# Session 30 — Carte des cas par département

## Objectif

Montrer la répartition des cas par département sur une carte embarquée, avec son équivalent accessible.

## Spécification de référence

§ 6.7, § 7 (carte et tableau), § 8 (fond de carte embarqué), § 14 (bibliothèque de carte) ; hypothèse « carte » de la critique.

## Dépendances

Sessions fusionnées avant celle-ci : 29.

## Périmètre

- Agrégat par département (route propre, filtrée pour le lecteur), composant de carte, données de contours embarquées et leur licence, section du tableau de bord.

## Hors périmètre

- Carte par commune.

## Points d'extension et fichiers partagés

- Ajoute `tableau-de-bord/sections/carte.tsx`. Modifie `interface/package.json` et son verrou (session 05, en amont) : aucune session en parallèle ne les déclare.

## Tests et documentation à adapter (recherche faite par le planificateur)

Recherche dans la session 29 : le test des sections du tableau de bord utilise une section factice ; rien ne fige la liste des sections.

Avant de modifier un nom, une route, un message ou un format existant, l'agent relance `git grep -n` sur tout le dépôt. S'il trouve un test ou un document qui le fige et qui n'est pas dans `fichiers_declares`, il s'arrête et le déclare dans son compte rendu au lieu de le modifier.

## Critères d'acceptation

Voir l'en-tête : ils sont numérotés et font foi. Le rapport `rapports/30-carte-departements.md` les reprend un par un, avec la preuve de chacun.

## Environnement et vérifications

`CLOUD` (Node.js peut manquer dans le conteneur : CI seule dans ce cas). Tests unitaires lancés dans le conteneur des agents quand l'outil est présent ; le reste est vérifié par la CI, et le rapport dit ce qui n'a pas pu être lancé localement. Moins de 3 000 lignes modifiées, fichiers de verrouillage exclus (§ 10). Exemples et jeux d'essai : communes fictives et domaines `.example` ou `.test` uniquement.
