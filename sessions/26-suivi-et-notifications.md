---
numero: "26"
titre: "Suivi périodique et notifications"
phase: "2"
depend_de: ["21", "24"]
environnement: CLOUD
precision_environnement: "tests marqués `base` et parcours vérifiés en CI (pas de Docker dans le conteneur des agents)"
complexite: 3
fichiers_declares:
  - "serveur/src/sentinelle/suivi/"
  - "serveur/src/sentinelle/notifications/"
  - "serveur/src/sentinelle/modeles/notifications.py"
  - "serveur/src/sentinelle/travaux/taches/suivi.py"
  - "serveur/src/sentinelle/api/routes/notifications.py"
  - "serveur/migrations/versions/*_notifications.py"
  - "serveur/tests/suivi/"
  - "interface/src/entete/notifications.tsx"
  - "interface/src/entete/notifications.test.tsx"
  - "interface/src/pages/notifications/"
  - "e2e/tests/notifications.spec.ts"
  - "docs/SUIVI.md"
criteres:
  1: "Des tâches planifiées observent de nouveau les cas préoccupants chaque jour et les cas surveillés chaque semaine (Q7, réglables), dans la limite d'une lecture par adresse et par jour (test marqué `base`)"
  2: "Un site mis en ligne, une messagerie activée ou un nom retiré crée une notification qui explique le changement (un test par changement)"
  3: "Les relecteurs et administrateurs sont notifiés, ainsi que les lecteurs des communes rattachées au cas ; le lecteur d'une autre commune ne reçoit rien (Q10, test marqué `base`)"
  4: "`GET /api/notifications` liste les notifications de l'utilisateur et `POST /api/notifications/{id}/lue` les marque lues pour lui seul (test)"
  5: "Le nombre de notifications non lues s'affiche dans l'en-tête (composant de `interface/src/entete/`) et la page `notifications` les liste (tests)"
  6: "Aucun module du serveur n'importe `smtplib` ni n'envoie de message vers l'extérieur (I3, test)"
  7: "CI verte sur la PR (job `verifications`), artefact `junit` publié ; rapport `rapports/26-suivi-et-notifications.md` poussé"
recette: sessions/26-suivi-et-notifications.recette.md
---

# Session 26 — Suivi périodique et notifications

## Objectif

Surveiller dans le temps les cas préoccupants ou surveillés et prévenir les bonnes personnes dans l'application.

## Spécification de référence

§ 6.6, I3, § 3 ; hypothèses Q7 et Q10.

## Dépendances

Sessions fusionnées avant celle-ci : 21, 24.

## Périmètre

- Planification du suivi, détection des changements entre deux observations, notifications par utilisateur, route, composant d'en-tête, page, parcours, `docs/SUIVI.md`.

## Hors périmètre

- Envoi de courriel (exclu, § 13).

## Points d'extension et fichiers partagés

- Ajoute `entete/notifications.tsx` dans le point d'extension de l'en-tête.

## Tests et documentation à adapter (recherche faite par le planificateur)

Recherche dans les sessions 05, 20, 21 et 24 : le test de l'en-tête (session 05) utilise des composants factices ; `tests/observations_*` ne figent pas la planification. Rien à adapter.

Avant de modifier un nom, une route, un message ou un format existant, l'agent relance `git grep -n` sur tout le dépôt. S'il trouve un test ou un document qui le fige et qui n'est pas dans `fichiers_declares`, il s'arrête et le déclare dans son compte rendu au lieu de le modifier.

## Critères d'acceptation

Voir l'en-tête : ils sont numérotés et font foi. Le rapport `rapports/26-suivi-et-notifications.md` les reprend un par un, avec la preuve de chacun.

## Environnement et vérifications

`CLOUD` (tests marqués `base` et parcours vérifiés en CI (pas de Docker dans le conteneur des agents)). Tests unitaires lancés dans le conteneur des agents quand l'outil est présent ; le reste est vérifié par la CI, et le rapport dit ce qui n'a pas pu être lancé localement. Moins de 3 000 lignes modifiées, fichiers de verrouillage exclus (§ 10). Exemples et jeux d'essai : communes fictives et domaines `.example` ou `.test` uniquement.
