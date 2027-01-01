---
numero: "10"
titre: "Détection D2 : vocabulaire communal"
phase: "1"
depend_de: ["09"]
environnement: CLOUD
precision_environnement: "tests marqués `base` et parcours vérifiés en CI (pas de Docker dans le conteneur des agents)"
complexite: 2
fichiers_declares:
  - "serveur/src/sentinelle/detection/regles/d2_vocabulaire.py"
  - "serveur/src/sentinelle/detection/filtres/d2_vocabulaire.py"
  - "serveur/src/sentinelle/detection/noms_communes.py"
  - "serveur/src/sentinelle/donnees/vocabulaire_communal.txt"
  - "serveur/src/sentinelle/donnees/noms_courants.txt"
  - "serveur/tests/detection_d2/"
  - "docs/DETECTION-D2.md"
criteres:
  1: "Le filtre D2 de `detection/filtres/` retient les noms qui associent un nom de commune normalisé (accents, tirets, articles) à un mot de la liste versionnée (`mairie`, `ville`, `commune`, `services`, `urbanisme`, `etat-civil`, `amende`, `paiement`)"
  2: "La règle D2 crée un cas rattaché à toutes les communes dont le nom correspond : `mairie-saint-fictif.fr` est rattaché aux trois communes homonymes fictives du jeu d'essai (test)"
  3: "Un nom de commune de moins de 4 lettres ou présent dans la liste versionnée des mots courants (Y, Eu, Bois, Le Port) n'est retenu que sur un segment exact délimité par un tiret ou un point (test)"
  4: "Un nom qui est l'adresse officielle d'une commune ne crée jamais de cas D2 (test)"
  5: "Sur le jeu d'essai synthétique de la session, le nombre de cas D2 obtenu est égal à la valeur attendue écrite dans le test"
  6: "CI verte sur la PR (job `verifications`), artefact `junit` publié ; rapport `rapports/10-detection-d2.md` poussé"
recette: sessions/10-detection-d2.recette.md
---

# Session 10 — Détection D2 : vocabulaire communal

## Objectif

Repérer les noms qui combinent un nom de commune et un mot du vocabulaire municipal.

## Spécification de référence

§ 5.1 D2, § 5.2 (noms identiques, noms courts ou courants, plusieurs communes).

## Dépendances

Sessions fusionnées avant celle-ci : 09.

## Périmètre

- Normalisation des noms de commune (`noms_communes.py`) : minuscules, accents, articles, « saint »/« st », tirets.
- Filtre d'import D2 (garde les noms utiles pendant l'import Afnic) et règle D2 (crée les candidats).
- Listes versionnées du vocabulaire communal et des noms courants.
- `docs/DETECTION-D2.md` : règles et exemples fictifs.

## Hors périmètre

- Poids et score (session 11).
- Variantes et fautes de frappe (D1, session 19).

## Points d'extension et fichiers partagés

- N'ajoute que des fichiers dans les points d'extension `regles/` et `filtres/` : elle tourne en parallèle de la session 11 sans fichier commun.

## Tests et documentation à adapter (recherche faite par le planificateur)

Recherche dans la session 09 (`serveur/tests/detection/`) : ses tests utilisent des règles factices et ne figent pas le nombre de règles. Rien à adapter.

Avant de modifier un nom, une route, un message ou un format existant, l'agent relance `git grep -n` sur tout le dépôt. S'il trouve un test ou un document qui le fige et qui n'est pas dans `fichiers_declares`, il s'arrête et le déclare dans son compte rendu au lieu de le modifier.

## Critères d'acceptation

Voir l'en-tête : ils sont numérotés et font foi. Le rapport `rapports/10-detection-d2.md` les reprend un par un, avec la preuve de chacun.

## Environnement et vérifications

`CLOUD` (tests marqués `base` et parcours vérifiés en CI (pas de Docker dans le conteneur des agents)). Tests unitaires lancés dans le conteneur des agents quand l'outil est présent ; le reste est vérifié par la CI, et le rapport dit ce qui n'a pas pu être lancé localement. Moins de 3 000 lignes modifiées, fichiers de verrouillage exclus (§ 10). Exemples et jeux d'essai : communes fictives et domaines `.example` ou `.test` uniquement.
