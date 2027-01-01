---
numero: "15"
titre: "Fiche d'un cas"
phase: "1"
depend_de: ["06", "11"]
environnement: CLOUD
precision_environnement: "tests marqués `base` et parcours vérifiés en CI (pas de Docker dans le conteneur des agents) ; recette humaine de compréhension par le porteur"
complexite: 3
fichiers_declares:
  - "serveur/src/sentinelle/api/routes/cas_fiche.py"
  - "serveur/tests/api_fiche/"
  - "interface/src/pages/cas/"
  - "e2e/tests/fiche-cas.spec.ts"
criteres:
  1: "`GET /api/cas/{id}` renvoie adresse officielle, adresse examinée, communes rattachées, signaux avec poids et source, et chronologie ; un lecteur hors des communes du cas reçoit 404 (test marqué `base`)"
  2: "La fiche montre les deux adresses côte à côte, différences surlignées et aussi décrites par un texte, pas seulement par la couleur (test)"
  3: "L'adresse examinée s'affiche neutralisée (`exemple[.]fr`), jamais en lien, avec un bouton de copie qui copie l'adresse réelle (test)"
  4: "Un cas D3 affiche l'adresse officielle déclarée, son état Afnic et sa date de retrait, sans vue côte à côte (Q13, test)"
  5: "Toute donnée absente s'affiche « inconnue » et chaque information porte sa source et sa date (I6, test)"
  6: "Une section ajoutée dans `interface/src/pages/cas/sections/` s'affiche dans la fiche à son rang, sans autre modification (test)"
  7: "Le parcours `e2e/tests/fiche-cas.spec.ts` ouvre une fiche depuis l'adresse `/cas/{id}` sans violation axe ; la recette décrit l'essai de lecture par un non-technicien (§ 12)"
  8: "CI verte sur la PR (job `verifications`), artefact `junit` publié ; rapport `rapports/15-fiche-d-un-cas.md` poussé"
recette: sessions/15-fiche-d-un-cas.recette.md
---

# Session 15 — Fiche d'un cas

## Objectif

Expliquer un cas à un non-technicien : ce qui ressemble, pourquoi il est proposé, d'où vient chaque information.

## Spécification de référence

§ 6.3, § 5.3 (signaux expliqués), § 7, § 12 (non-technicien), I2, I6 ; hypothèse Q13.

## Dépendances

Sessions fusionnées avant celle-ci : 06, 11.

## Périmètre

- Route de détail avec `verifier_acces_cas`.
- Page `cas/` : en-tête, comparaison, signaux, chronologie, communes rattachées.
- Point d'extension `cas/sections/` : observations, décision, retour, dossier et fiche de commune s'y ajoutent plus tard.

## Hors périmètre

- Observations (22), décisions (24), dossier (28).

## Points d'extension et fichiers partagés

- Crée le point d'extension `interface/src/pages/cas/sections/`. Chaque section lit sa propre route : la route de détail n'a pas à grossir.

## Tests et documentation à adapter (recherche faite par le planificateur)

Recherche dans les sessions 06 et 11 : aucun test sur `GET /api/cas/{id}`. Les phrases des signaux viennent de `score/signaux/` et ne sont pas réécrites ici.

Avant de modifier un nom, une route, un message ou un format existant, l'agent relance `git grep -n` sur tout le dépôt. S'il trouve un test ou un document qui le fige et qui n'est pas dans `fichiers_declares`, il s'arrête et le déclare dans son compte rendu au lieu de le modifier.

## Critères d'acceptation

Voir l'en-tête : ils sont numérotés et font foi. Le rapport `rapports/15-fiche-d-un-cas.md` les reprend un par un, avec la preuve de chacun.

## Environnement et vérifications

`CLOUD` (tests marqués `base` et parcours vérifiés en CI (pas de Docker dans le conteneur des agents) ; recette humaine de compréhension par le porteur). Tests unitaires lancés dans le conteneur des agents quand l'outil est présent ; le reste est vérifié par la CI, et le rapport dit ce qui n'a pas pu être lancé localement. Moins de 3 000 lignes modifiées, fichiers de verrouillage exclus (§ 10). Exemples et jeux d'essai : communes fictives et domaines `.example` ou `.test` uniquement.
