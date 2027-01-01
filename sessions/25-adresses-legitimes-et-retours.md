---
numero: "25"
titre: "Adresses légitimes et retour des cas écartés"
phase: "2"
depend_de: ["22", "24"]
environnement: CLOUD
precision_environnement: "tests marqués `base` et parcours vérifiés en CI (pas de Docker dans le conteneur des agents)"
complexite: 3
fichiers_declares:
  - "serveur/src/sentinelle/legitimes/"
  - "serveur/src/sentinelle/modeles/legitimes.py"
  - "serveur/src/sentinelle/api/routes/adresses_legitimes.py"
  - "serveur/src/sentinelle/detection/moteur.py"
  - "serveur/migrations/versions/*_legitimes.py"
  - "serveur/tests/legitimes/"
  - "serveur/tests/detection/test_moteur.py"
  - "interface/src/pages/adresses-legitimes/"
  - "interface/src/pages/cas/sections/retour.tsx"
  - "interface/src/pages/cas/sections/retour.test.tsx"
  - "e2e/tests/adresses-legitimes.spec.ts"
criteres:
  1: "La page `adresses-legitimes` et son API (administrateur) ajoutent et retirent une adresse avec un motif obligatoire, journalisé (tests)"
  2: "Une adresse de la liste ou jugée légitime ne crée plus de cas ni de notification aux détections suivantes (test marqué `base`)"
  3: "Elle revient seulement sur un changement important (Q5) : nouvelle date de création, MX ou site apparus depuis la décision, fin de la redirection vers le site officiel, hausse du score d'au moins 20 points (un test par changement)"
  4: "Le cas revenu affiche le changement expliqué et la décision précédente dans la section `retour` de la fiche (test)"
  5: "Le parcours `e2e/tests/adresses-legitimes.spec.ts` ajoute une adresse à la liste et vérifie qu'elle ne figure plus dans la file, sans violation axe"
  6: "`serveur/tests/detection/test_moteur.py` vérifie toujours la fusion par adresse, le rattachement à toutes les communes et l'exclusion des adresses officielles"
  7: "CI verte sur la PR (job `verifications`), artefact `junit` publié ; rapport `rapports/25-adresses-legitimes-et-retours.md` poussé"
recette: sessions/25-adresses-legitimes-et-retours.recette.md
---

# Session 25 — Adresses légitimes et retour des cas écartés

## Objectif

Empêcher qu'une adresse écartée revienne sans raison, et la faire revenir, expliquée, quand elle change vraiment.

## Spécification de référence

§ 3 (liste des adresses légitimes), § 5.2 (retour sur changement important), § 11 (livraison 2) ; hypothèse Q5.

## Dépendances

Sessions fusionnées avant celle-ci : 22, 24.

## Périmètre

- Liste des adresses légitimes, prise en compte par le moteur de détection (seule modification de `detection/moteur.py`).
- Comparaison de l'état à la décision et de l'état courant ; explication du changement.
- Page, section de fiche, parcours.

## Hors périmètre

- Notifications (session 26).

## Points d'extension et fichiers partagés

- Modifie `detection/moteur.py` (session 09) : aucune autre session ne le déclare après la 09.

## Tests et documentation à adapter (recherche faite par le planificateur)

Recherche dans les sessions 09, 22 et 24 : `serveur/tests/detection/test_moteur.py` (nom imposé à la session 09 par ce plan ; si la session 09 a nommé autrement son test du moteur, la session s'arrête et le signale) fige le comportement du moteur que celle-ci étend, il est déclaré. `tests/decisions/` ne fige pas le retour d'un cas.

Avant de modifier un nom, une route, un message ou un format existant, l'agent relance `git grep -n` sur tout le dépôt. S'il trouve un test ou un document qui le fige et qui n'est pas dans `fichiers_declares`, il s'arrête et le déclare dans son compte rendu au lieu de le modifier.

## Critères d'acceptation

Voir l'en-tête : ils sont numérotés et font foi. Le rapport `rapports/25-adresses-legitimes-et-retours.md` les reprend un par un, avec la preuve de chacun.

## Environnement et vérifications

`CLOUD` (tests marqués `base` et parcours vérifiés en CI (pas de Docker dans le conteneur des agents)). Tests unitaires lancés dans le conteneur des agents quand l'outil est présent ; le reste est vérifié par la CI, et le rapport dit ce qui n'a pas pu être lancé localement. Moins de 3 000 lignes modifiées, fichiers de verrouillage exclus (§ 10). Exemples et jeux d'essai : communes fictives et domaines `.example` ou `.test` uniquement.
