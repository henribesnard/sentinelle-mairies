---
numero: "14"
titre: "File d'examen"
phase: "1"
depend_de: ["06", "11"]
environnement: CLOUD
precision_environnement: "tests marqués `base` et parcours vérifiés en CI (pas de Docker dans le conteneur des agents)"
complexite: 2
fichiers_declares:
  - "serveur/src/sentinelle/api/routes/cas_liste.py"
  - "serveur/tests/api_file/"
  - "interface/src/pages/file-examen/"
  - "e2e/tests/file-examen.spec.ts"
criteres:
  1: "`GET /api/cas` trie par score décroissant, filtre par département, commune, type (D1 à D4), état et période de détection, et pagine par 50 (tests)"
  2: "Un lecteur ne reçoit que les cas de ses communes, même avec un filtre sur une autre commune, en appelant l'API directement (test marqué `base`, § 3 et § 12)"
  3: "La page affiche l'adresse neutralisée (`exemple[.]fr`), les communes, le score, le type et l'état ; aucune adresse examinée n'est un lien cliquable (test)"
  4: "Les filtres se manipulent au clavier, leur état est conservé dans l'adresse de la page, et une file vide est expliquée avec l'action suivante (tests)"
  5: "Les avis de `GET /api/detection/avis` et les limites du § 4.4 s'affichent au-dessus de la file (test avec un avis simulé)"
  6: "Un composant ajouté dans `interface/src/pages/file-examen/actions/` apparaît dans la barre d'actions de la file sans autre modification (test)"
  7: "Le parcours `e2e/tests/file-examen.spec.ts` vérifie l'affichage à 390 px et 1440 px de large, sans violation axe"
  8: "CI verte sur la PR (job `verifications`), artefact `junit` publié ; rapport `rapports/14-file-d-examen.md` poussé"
recette: sessions/14-file-d-examen.recette.md
---

# Session 14 — File d'examen

## Objectif

Donner au relecteur la liste des cas triés par score, filtrable, et au lecteur celle de ses communes seulement.

## Spécification de référence

§ 6.2, § 6.3 (adresse neutralisée), § 3 et § 12 (lecteur), § 4.4 (limites), § 7.

## Dépendances

Sessions fusionnées avant celle-ci : 06, 11.

## Périmètre

- Route de liste avec filtres, tri, pagination et politique `filtrer_cas_visibles`.
- Page `file-examen` : tableau accessible, filtres, pagination, avis, limites.
- Point d'extension `file-examen/actions/` (l'export CSV de la session 32 s'y ajoute).

## Hors périmètre

- Fiche d'un cas (session 15), décisions (session 24), export (session 32).

## Points d'extension et fichiers partagés

- Crée le point d'extension `interface/src/pages/file-examen/actions/`.

## Tests et documentation à adapter (recherche faite par le planificateur)

Recherche dans les sessions 06 et 11 : aucun test ne porte sur `GET /api/cas`. Le filtre « type » accepte déjà D1 et D4 sans exiger de cas de ces types.

Avant de modifier un nom, une route, un message ou un format existant, l'agent relance `git grep -n` sur tout le dépôt. S'il trouve un test ou un document qui le fige et qui n'est pas dans `fichiers_declares`, il s'arrête et le déclare dans son compte rendu au lieu de le modifier.

## Critères d'acceptation

Voir l'en-tête : ils sont numérotés et font foi. Le rapport `rapports/14-file-d-examen.md` les reprend un par un, avec la preuve de chacun.

## Environnement et vérifications

`CLOUD` (tests marqués `base` et parcours vérifiés en CI (pas de Docker dans le conteneur des agents)). Tests unitaires lancés dans le conteneur des agents quand l'outil est présent ; le reste est vérifié par la CI, et le rapport dit ce qui n'a pas pu être lancé localement. Moins de 3 000 lignes modifiées, fichiers de verrouillage exclus (§ 10). Exemples et jeux d'essai : communes fictives et domaines `.example` ou `.test` uniquement.
