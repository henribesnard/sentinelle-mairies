---
numero: "09"
titre: "Moteur de détection et adresses officielles disparues (D3)"
phase: "1"
depend_de: ["07", "08"]
environnement: CLOUD
precision_environnement: "tests marqués `base` et parcours vérifiés en CI (pas de Docker dans le conteneur des agents)"
complexite: 3
fichiers_declares:
  - "serveur/src/sentinelle/detection/moteur.py"
  - "serveur/src/sentinelle/detection/regles/"
  - "serveur/src/sentinelle/detection/apres/__init__.py"
  - "serveur/src/sentinelle/detection/avis/__init__.py"
  - "serveur/src/sentinelle/travaux/taches/detection.py"
  - "serveur/src/sentinelle/api/routes/detection_avis.py"
  - "serveur/tests/detection/"
  - "docs/DETECTION.md"
criteres:
  1: "Une règle ajoutée dans `sentinelle/detection/regles/` est exécutée par la tâche `detection` sans autre modification (test)"
  2: "La tâche crée ou met à jour un cas par adresse, rattaché à toutes les communes candidates ; relancée sur les mêmes données, elle ne crée aucun cas de plus (test marqué `base`)"
  3: "Deux communes homonymes ayant chacune leur site officiel ne créent aucun cas l'une contre l'autre (test marqué `base`, § 12)"
  4: "D3 : un site déclaré dont le nom est retiré selon l'Afnic crée un cas de type D3 avec la date de retrait et ses sources ; un site actif n'en crée aucun (test)"
  5: "Un site officiel hébergé sur une plateforme partagée est signalé « adresse officielle sur plateforme partagée » et exclu de la comparaison (test)"
  6: "La tâche `detection` s'enchaîne après chaque import réussi, puis exécute chaque étape ajoutée dans `sentinelle/detection/apres/` (test avec une étape factice)"
  7: "`GET /api/detection/avis` renvoie les avis fournis par les modules de `sentinelle/detection/avis/` (test avec un avis factice)"
  8: "CI verte sur la PR (job `verifications`), artefact `junit` publié ; rapport `rapports/09-moteur-de-detection-d3.md` poussé"
recette: sessions/09-moteur-de-detection-d3.recette.md
---

# Session 09 — Moteur de détection et adresses officielles disparues (D3)

## Objectif

Transformer les données importées en cas à examiner, par des règles enregistrées, et livrer la première règle : D3.

## Spécification de référence

§ 5.1 D3, § 5.2 (homonymes, plusieurs communes, plateformes), § 12 (homonymes) ; réponse Q2 ; hypothèse « adresse officielle » de la critique.

## Dépendances

Sessions fusionnées avant celle-ci : 07, 08.

## Périmètre

- Moteur : charge les règles de `detection/regles/` (point d'extension), fusionne leurs candidats par adresse, rattache toutes les communes, exclut toute adresse officielle d'une commune, crée ou met à jour les cas, ne touche jamais à l'état décidé par une personne.
- Règle D3.
- Étapes après détection (`detection/apres/`, point d'extension : le score de la session 11 s'y branche).
- Avis de détection (`detection/avis/`, point d'extension) et route de lecture (session authentifiée).
- Tâche `detection` enfilée à la fin d'un import réussi ; `docs/DETECTION.md`.

## Hors périmètre

- Règles D2, D1, D4 (sessions 10, 19, 23), score (session 11).

## Points d'extension et fichiers partagés

- Nom de test imposé : `serveur/tests/detection/test_moteur.py` pour le comportement du moteur (fusion par adresse, rattachement, exclusion des adresses officielles), que la session 25 adaptera.
- Crée `detection/regles/`, `detection/apres/` et `detection/avis/`. Les tests utilisent des règles et avis factices ; le nombre de règles réelles n'est jamais figé.
- Les tâches d'import des sessions 07 et 08 enfilent la tâche `detection` à leur fin : si elles ne l'exposent pas, la tâche `detection` s'abonne à la fin d'import sans modifier leurs fichiers (par exemple via un type de tâche enchaînée du registre de la session 02).

## Tests et documentation à adapter (recherche faite par le planificateur)

Recherche dans les sessions 07 et 08 (`serveur/tests/imports_anct/`, `serveur/tests/imports_afnic/`) : aucun test ne fige la liste des tâches enfilées après un import. `docs/IMPORTS.md` n'est pas modifié ; `docs/DETECTION.md` est nouveau.

Avant de modifier un nom, une route, un message ou un format existant, l'agent relance `git grep -n` sur tout le dépôt. S'il trouve un test ou un document qui le fige et qui n'est pas dans `fichiers_declares`, il s'arrête et le déclare dans son compte rendu au lieu de le modifier.

## Critères d'acceptation

Voir l'en-tête : ils sont numérotés et font foi. Le rapport `rapports/09-moteur-de-detection-d3.md` les reprend un par un, avec la preuve de chacun.

## Environnement et vérifications

`CLOUD` (tests marqués `base` et parcours vérifiés en CI (pas de Docker dans le conteneur des agents)). Tests unitaires lancés dans le conteneur des agents quand l'outil est présent ; le reste est vérifié par la CI, et le rapport dit ce qui n'a pas pu être lancé localement. Moins de 3 000 lignes modifiées, fichiers de verrouillage exclus (§ 10). Exemples et jeux d'essai : communes fictives et domaines `.example` ou `.test` uniquement.
