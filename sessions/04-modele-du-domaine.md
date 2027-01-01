---
numero: "04"
titre: "Modèle du domaine et contrôle d'accès par commune"
phase: "0"
depend_de: ["03"]
environnement: CLOUD
precision_environnement: "tests marqués `base` et parcours vérifiés en CI (pas de Docker dans le conteneur des agents)"
complexite: 3
fichiers_declares:
  - "serveur/pyproject.toml"
  - "serveur/uv.lock"
  - "serveur/src/sentinelle/domaine/"
  - "serveur/src/sentinelle/modeles/domaine.py"
  - "serveur/src/sentinelle/api/routes/attributions.py"
  - "serveur/src/sentinelle/donnees/"
  - "serveur/migrations/versions/*_domaine.py"
  - "serveur/tests/domaine/"
  - "docs/MODELE-DE-DONNEES.md"
criteres:
  1: "Une migration crée les tables des communes, des adresses officielles (avec source et date), des noms de domaine retenus, de l'historique des états, des cas, des rattachements cas-communes, des signaux et des attributions lecteur-commune (test marqué `base`)"
  2: "Un cas est unique par adresse examinée et se rattache à plusieurs communes (Q2) : une contrainte d'unicité refuse un second cas pour la même adresse (test marqué `base`)"
  3: "Les états d'un cas sont définis une seule fois : `nouveau`, `legitime`, `a_surveiller`, `preoccupant`, chacun avec son libellé français"
  4: "`filtrer_cas_visibles(requete, utilisateur)` ne rend à un lecteur que les cas rattachés à l'une de ses communes, et tout aux relecteurs et administrateurs (test marqué `base` avec deux communes et deux lecteurs)"
  5: "`PUT /api/comptes/{id}/communes` attribue des communes à un lecteur (administrateur seulement, 403 pour les autres rôles) et journalise le changement"
  6: "`domaine_enregistrable()` utilise une Public Suffix List embarquée et datée, sans réseau ; tests sur `www.ville-fictive.example`, `mairie-test.fr` et un sous-domaine de plateforme partagée"
  7: "Les listes versionnées des plateformes d'hébergement partagées et des messageries grand public (`orange.fr`, `wanadoo.fr`…) sont lues chacune par une fonction testée"
  8: "Un test parcourt les messages et libellés du paquet `sentinelle` et refuse « frauduleux », « pirate », « escroc » et « arnaque » (I2)"
  9: "CI verte sur la PR (job `verifications`), artefact `junit` publié ; rapport `rapports/04-modele-du-domaine.md` poussé"
recette: sessions/04-modele-du-domaine.recette.md
---

# Session 04 — Modèle du domaine et contrôle d'accès par commune

## Objectif

Fixer le modèle de données commun à toute la détection et la règle d'accès des lecteurs, décidés par le porteur (Q2 : un cas par adresse, rattaché à toutes les communes possibles, une seule décision).

## Spécification de référence

§ 3 (lecteur limité à ses communes), § 4, § 5.2 (plusieurs communes), I2, I5, I6 ; réponse Q2 ; hypothèses Q6, Q12 et « adresse officielle » de la critique.

## Dépendances

Sessions fusionnées avant celle-ci : 03.

## Périmètre

- Modèles SQLAlchemy et migration : commune (code INSEE, libellé, département, région, population, source, date), adresse officielle (domaine, origine `site_internet` ou `adresse_messagerie`, première et dernière observation), nom de domaine retenu et historique de ses états, cas (adresse, type D1 à D4, état, score, dates), rattachement cas-commune, signal (code, poids, source, explication, date), attribution lecteur-commune.
- Un champ de source et de date sur chaque information (I6) ; aucune colonne pour un nom, courriel ou téléphone de titulaire (I5).
- Politique d'accès `filtrer_cas_visibles` et `verifier_acces_cas` (renvoie 404 au lecteur hors de ses communes, pour ne rien révéler).
- Route d'attribution des communes à un lecteur.
- Fonctions `domaine_enregistrable` (PSL embarquée dans `sentinelle/donnees/`, avec sa date et sa licence), `est_plateforme_partagee`, `est_messagerie_generique`, `neutraliser_adresse` (`exemple[.]fr`).
- Test de vocabulaire interdit (I2) sur les chaînes du serveur.

## Hors périmètre

- Aucun import (sessions 07 et 08), aucune règle de détection (09 et suivantes).

## Points d'extension et fichiers partagés

- Les états, types et tables sont définis ici une fois pour toutes, afin que les sessions suivantes ajoutent des fichiers sans modifier ce modèle.

## Tests et documentation à adapter (recherche faite par le planificateur)

Recherche dans les sessions 01 et 03 (`serveur/tests/socle/`, `serveur/tests/comptes/`) : le test des rôles de la session 03 porte sur `api/routes/comptes.py` ; la nouvelle route vit dans `attributions.py` et n'y touche pas. Le test des routes protégées s'applique de lui-même à la nouvelle route.

Avant de modifier un nom, une route, un message ou un format existant, l'agent relance `git grep -n` sur tout le dépôt. S'il trouve un test ou un document qui le fige et qui n'est pas dans `fichiers_declares`, il s'arrête et le déclare dans son compte rendu au lieu de le modifier.

## Critères d'acceptation

Voir l'en-tête : ils sont numérotés et font foi. Le rapport `rapports/04-modele-du-domaine.md` les reprend un par un, avec la preuve de chacun.

## Environnement et vérifications

`CLOUD` (tests marqués `base` et parcours vérifiés en CI (pas de Docker dans le conteneur des agents)). Tests unitaires lancés dans le conteneur des agents quand l'outil est présent ; le reste est vérifié par la CI, et le rapport dit ce qui n'a pas pu être lancé localement. Moins de 3 000 lignes modifiées, fichiers de verrouillage exclus (§ 10). Exemples et jeux d'essai : communes fictives et domaines `.example` ou `.test` uniquement.
