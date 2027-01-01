---
numero: "02"
titre: "Travaux de fond : file PostgreSQL et planification"
phase: "0"
depend_de: ["01"]
environnement: CLOUD
precision_environnement: "tests marqués `base` et parcours vérifiés en CI (pas de Docker dans le conteneur des agents)"
complexite: 3
fichiers_declares:
  - "serveur/src/sentinelle/travaux/"
  - "serveur/src/sentinelle/modeles/travaux.py"
  - "serveur/src/sentinelle/commandes/travailleur.py"
  - "serveur/migrations/versions/*_travaux.py"
  - "serveur/tests/travaux/"
  - "docs/adr/0002-travaux-de-fond.md"
  - "docs/TRAVAUX.md"
criteres:
  1: "L'ADR `docs/adr/0002-travaux-de-fond.md` justifie la file portée par PostgreSQL (`FOR UPDATE SKIP LOCKED`) dans un processus séparé, sans Redis"
  2: "La commande `sentinelle travailleur` exécute les tâches, et un module ajouté dans `sentinelle/travaux/taches/` est enregistré sans autre modification (test)"
  3: "Deux travailleurs concurrents et 100 tâches : chaque tâche est exécutée exactement une fois (test marqué `base`)"
  4: "Une tâche dont le travailleur s'arrête en cours (bail expiré) est reprise par un autre travailleur (test marqué `base`)"
  5: "Une clé d'exclusion empêche deux tâches du groupe `import` de tourner en même temps : la seconde attend la fin de la première (test marqué `base`)"
  6: "Une planification (périodicité, heure, fuseau `Europe/Paris`) crée une seule tâche par échéance, même avec deux planificateurs actifs (test marqué `base`)"
  7: "Chaque tâche expose état, avancement de 0 à 100, message, résultat et erreurs, renvoyés par une fonction de lecture testée"
  8: "CI verte sur la PR (job `verifications`), artefact `junit` publié ; rapport `rapports/02-travaux-de-fond.md` poussé"
recette: sessions/02-travaux-de-fond.recette.md
---

# Session 02 — Travaux de fond : file PostgreSQL et planification

## Objectif

Exécuter les travaux longs (imports, détection, observations, suivi) hors des requêtes web, repris après un arrêt et sans doublon.

## Spécification de référence

§ 8 (travaux longs, un seul import à la fois), § 14 (mécanisme laissé à l'équipe), § 6.1 (import planifié), § 6.6 (suivi périodique).

## Dépendances

Sessions fusionnées avant celle-ci : 01.

## Périmètre

- Table des tâches et table des planifications, migration propre à la session.
- Prise de tâche par `SELECT … FOR UPDATE SKIP LOCKED`, bail renouvelé, reprise d'une tâche au bail expiré, nombre maximal de tentatives.
- Groupes d'exclusion (un seul import à la fois) ; clé d'unicité pour ne pas empiler deux fois la même tâche.
- Planificateur intégré au travailleur : périodicités quotidienne, hebdomadaire, mensuelle, à une heure donnée en `Europe/Paris`.
- Registre des types de tâches découvert dans `sentinelle/travaux/taches/` (point d'extension) ; une tâche d'exemple sert aux tests.
- API Python pour enfiler une tâche, lire son état et publier l'avancement ; `docs/TRAVAUX.md`.

## Hors périmètre

- Pas de route HTTP (l'écran des imports, session 13, lira l'état).
- Pas de tâche métier.

## Points d'extension et fichiers partagés

- Point d'extension `sentinelle/travaux/taches/` : chaque session ajoute son fichier de tâche.

## Tests et documentation à adapter (recherche faite par le planificateur)

Recherche dans la session 01 (`serveur/tests/socle/`, `docs/DEVELOPPEMENT.md`) : rien n'y fige la liste des commandes ; la commande `travailleur` est un ajout dans `commandes/`.

Avant de modifier un nom, une route, un message ou un format existant, l'agent relance `git grep -n` sur tout le dépôt. S'il trouve un test ou un document qui le fige et qui n'est pas dans `fichiers_declares`, il s'arrête et le déclare dans son compte rendu au lieu de le modifier.

## Critères d'acceptation

Voir l'en-tête : ils sont numérotés et font foi. Le rapport `rapports/02-travaux-de-fond.md` les reprend un par un, avec la preuve de chacun.

## Environnement et vérifications

`CLOUD` (tests marqués `base` et parcours vérifiés en CI (pas de Docker dans le conteneur des agents)). Tests unitaires lancés dans le conteneur des agents quand l'outil est présent ; le reste est vérifié par la CI, et le rapport dit ce qui n'a pas pu être lancé localement. Moins de 3 000 lignes modifiées, fichiers de verrouillage exclus (§ 10). Exemples et jeux d'essai : communes fictives et domaines `.example` ou `.test` uniquement.
