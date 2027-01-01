---
numero: "28"
titre: "Dossier PDF d'un cas préoccupant"
phase: "3"
depend_de: ["24"]
environnement: CLOUD
precision_environnement: "tests marqués `base` et parcours vérifiés en CI (pas de Docker dans le conteneur des agents) ; recette humaine du dossier par le porteur"
complexite: 3
fichiers_declares:
  - "serveur/pyproject.toml"
  - "serveur/uv.lock"
  - "serveur/Dockerfile"
  - "serveur/src/sentinelle/dossier/"
  - "serveur/src/sentinelle/api/routes/cas_dossier.py"
  - "serveur/tests/dossier/"
  - "interface/src/pages/cas/sections/dossier.tsx"
  - "interface/src/pages/cas/sections/dossier.test.tsx"
  - "e2e/tests/dossier.spec.ts"
  - "docs/adr/0004-bibliotheque-pdf.md"
  - "docs/DOSSIER.md"
criteres:
  1: "L'ADR `docs/adr/0004-bibliotheque-pdf.md` compare au moins deux bibliothèques libres de PDF (licence, dépendances système, version vérifiée sur PyPI) et justifie le choix"
  2: "`GET /api/cas/{id}/dossier.pdf` produit le dossier d'un cas préoccupant pour un relecteur ou un administrateur, renvoie 409 pour un autre état, et journalise chaque production (tests)"
  3: "Le texte extrait du PDF contient les faits avec dates et sources, les démarches avec renvois à l'Afnic et à Cybermalveillance.gouv.fr, un modèle de message pour la mairie et la mention « ne constitue pas un avis juridique » (test)"
  4: "Le dossier d'un cas D3 recommande de mettre à jour la déclaration sur Service-Public ou de réenregistrer le nom, avec renvoi aux pages de l'Afnic (Q13, test)"
  5: "Le PDF affiche l'adresse neutralisée, aucun mot interdit (I2) ni emblème officiel (I7), et rien n'est envoyé automatiquement (I3) (tests)"
  6: "La section `dossier` de la fiche propose le téléchargement ; le parcours `e2e/tests/dossier.spec.ts` télécharge un PDF non vide, sans violation axe"
  7: "CI verte sur la PR (job `verifications`), artefact `junit` publié ; rapport `rapports/28-dossier-pdf.md` poussé"
recette: sessions/28-dossier-pdf.recette.md
---

# Session 28 — Dossier PDF d'un cas préoccupant

## Objectif

Produire pour un cas préoccupant un dossier clair, sourcé, prêt à être relu et envoyé par une personne.

## Spécification de référence

§ 6.5, § 14 (bibliothèque PDF), I2, I3, I6, I7 ; hypothèse Q13.

## Dépendances

Sessions fusionnées avant celle-ci : 24.

## Périmètre

- Choix de la bibliothèque (ADR), gabarit du dossier en français simple, route, section de fiche, parcours.
- Dépendances système ajoutées à `serveur/Dockerfile` si la bibliothèque l'exige.
- Les adresses des pages officielles citées sont relevées à la source par l'agent ; celles qu'il ne peut pas joindre sont marquées `non vérifié`.

## Hors périmètre

- Envoi du dossier (exclu, § 13).

## Points d'extension et fichiers partagés

- Ajoute `cas/sections/dossier.tsx`. Modifie `serveur/Dockerfile` (session 06, en amont).

## Tests et documentation à adapter (recherche faite par le planificateur)

Recherche dans les sessions 06 et 24 : `ci/parcours.sh` construit l'image à partir de `serveur/Dockerfile` sans figer son contenu ; `tests/decisions/` ne fige pas la production d'un dossier.

Avant de modifier un nom, une route, un message ou un format existant, l'agent relance `git grep -n` sur tout le dépôt. S'il trouve un test ou un document qui le fige et qui n'est pas dans `fichiers_declares`, il s'arrête et le déclare dans son compte rendu au lieu de le modifier.

## Critères d'acceptation

Voir l'en-tête : ils sont numérotés et font foi. Le rapport `rapports/28-dossier-pdf.md` les reprend un par un, avec la preuve de chacun.

## Environnement et vérifications

`CLOUD` (tests marqués `base` et parcours vérifiés en CI (pas de Docker dans le conteneur des agents) ; recette humaine du dossier par le porteur). Tests unitaires lancés dans le conteneur des agents quand l'outil est présent ; le reste est vérifié par la CI, et le rapport dit ce qui n'a pas pu être lancé localement. Moins de 3 000 lignes modifiées, fichiers de verrouillage exclus (§ 10). Exemples et jeux d'essai : communes fictives et domaines `.example` ou `.test` uniquement.
