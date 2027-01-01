---
numero: "07"
titre: "Import des communes et de leur présence numérique (ANCT)"
phase: "1"
depend_de: ["02", "04"]
environnement: CLOUD
precision_environnement: "aucun accès à data.gouv.fr : réponses HTTP simulées ; tests marqués `base` et parcours vérifiés en CI (pas de Docker dans le conteneur des agents)"
complexite: 2
fichiers_declares:
  - "serveur/src/sentinelle/imports/__init__.py"
  - "serveur/src/sentinelle/imports/commun.py"
  - "serveur/src/sentinelle/imports/anct.py"
  - "serveur/src/sentinelle/travaux/taches/import_anct.py"
  - "serveur/src/sentinelle/commandes/importer_anct.py"
  - "serveur/src/sentinelle/modeles/imports.py"
  - "serveur/migrations/versions/*_import_anct.py"
  - "serveur/tests/imports_anct/"
  - "serveur/tests/donnees/anct/"
  - "docs/IMPORTS.md"
criteres:
  1: "L'adresse du fichier est lue dans la description `https://www.data.gouv.fr/api/1/datasets/donnees-de-la-presence-numerique-des-territoires/`, jamais écrite en dur (tests avec réponses HTTP simulées)"
  2: "Le fichier gzip est lu en flux ; un en-tête différent des 20 colonnes du § 4.1 ou un gzip corrompu est refusé sans modifier les données visibles (test marqué `base`)"
  3: "Seules les lignes de type commune sont retenues ; `telephone` n'est jamais conservé et de `adresse_messagerie` seul le domaine non générique est gardé (I5, Q6, test)"
  4: "Deux imports du même fichier donnent des tables au contenu identique (test marqué `base`)"
  5: "Un import interrompu par une exception au milieu du fichier ne laisse aucune donnée partielle visible (test marqué `base`)"
  6: "Chaque adresse officielle porte sa source, la date de l'import et ses dates de première et dernière observation ; une adresse disparue du fichier reste dans l'historique (test marqué `base`)"
  7: "L'import est une tâche du groupe `import`, journalisée, aussi lançable sur un fichier local par `sentinelle importer-anct --fichier CHEMIN`"
  8: "Le jeu d'essai `serveur/tests/donnees/anct/` reprend le format réel avec des communes fictives et des domaines `.example` ou `.test` uniquement (test)"
  9: "CI verte sur la PR (job `verifications`), artefact `junit` publié ; rapport `rapports/07-import-anct.md` poussé"
recette: sessions/07-import-anct.recette.md
---

# Session 07 — Import des communes et de leur présence numérique (ANCT)

## Objectif

Charger le référentiel des communes et de leurs adresses officielles depuis le fichier ANCT, en flux, de façon atomique et rejouable.

## Spécification de référence

§ 4.1, § 4.5, § 8 (import en flux, pas de données partielles), § 12 (import rejoué, fichier refusé), I5, I6 ; hypothèses Q6 et « import » de la critique.

## Dépendances

Sessions fusionnées avant celle-ci : 02, 04.

## Périmètre

- Outils communs d'import (`imports/commun.py`) : téléchargement en flux vers un fichier temporaire, contrôle d'en-tête, tables de travail, bascule transactionnelle, compte rendu (lignes lues, retenues, refusées).
- Modèle d'un import (source, fichier, date, état, compteurs, erreurs) partagé par l'import Afnic.
- Filtre sur `type` : la valeur exacte pour une commune est relevée dans le jeu d'essai et marquée à revérifier sur le vrai fichier (jalon H01).
- Adresses officielles issues de `site_internet` (domaine enregistrable) et du domaine de `adresse_messagerie` quand il n'est pas générique.
- Tâche, commande, journalisation ; `docs/IMPORTS.md` (source, licence, date, mention de réutilisation).

## Hors périmètre

- Écran et API des imports (session 13).
- Détection (sessions 09 et suivantes).

## Points d'extension et fichiers partagés

- `imports/commun.py` et `modeles/imports.py` sont réutilisés, sans modification, par la session 08, qui tourne en parallèle : l'import Afnic n'écrit que ses propres fichiers.

## Tests et documentation à adapter (recherche faite par le planificateur)

Recherche dans les sessions 02 et 04 : les tests de `serveur/tests/domaine/` créent leurs communes eux-mêmes et ne figent aucun contenu importé. `docs/IMPORTS.md` est créé ici et complété par la session 08, qui en dépend par fichier partagé (les deux ne tournent pas ensemble).

Avant de modifier un nom, une route, un message ou un format existant, l'agent relance `git grep -n` sur tout le dépôt. S'il trouve un test ou un document qui le fige et qui n'est pas dans `fichiers_declares`, il s'arrête et le déclare dans son compte rendu au lieu de le modifier.

## Critères d'acceptation

Voir l'en-tête : ils sont numérotés et font foi. Le rapport `rapports/07-import-anct.md` les reprend un par un, avec la preuve de chacun.

## Environnement et vérifications

`CLOUD` (aucun accès à data.gouv.fr : réponses HTTP simulées ; tests marqués `base` et parcours vérifiés en CI (pas de Docker dans le conteneur des agents)). Tests unitaires lancés dans le conteneur des agents quand l'outil est présent ; le reste est vérifié par la CI, et le rapport dit ce qui n'a pas pu être lancé localement. Moins de 3 000 lignes modifiées, fichiers de verrouillage exclus (§ 10). Exemples et jeux d'essai : communes fictives et domaines `.example` ou `.test` uniquement.
