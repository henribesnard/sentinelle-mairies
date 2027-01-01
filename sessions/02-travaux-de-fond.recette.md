# Recette — Session 02 : Travaux de fond : file PostgreSQL et planification

Le recetteur n'a pas développé la session et ne modifie pas son code. Il vérifie chaque critère de `sessions/02-travaux-de-fond.md` sur la branche de la PR `[S-02]` et rend un verdict : `VALIDÉE`, `VALIDÉE AVEC RÉSERVES` ou `REFUSÉE`.

## Vérifications des critères

| N° | Critère | Vérification |
| --- | --- | --- |
| 1 | L'ADR `docs/adr/0002-travaux-de-fond.md` justifie la file portée par PostgreSQL (`FOR UPDATE SKIP LOCKED`) dans un processus séparé, sans Redis | lecture de l'ADR |
| 2 | La commande `sentinelle travailleur` exécute les tâches, et un module ajouté dans `sentinelle/travaux/taches/` est enregistré sans autre modification (test) | `uv run pytest tests/travaux -k enregistrement` |
| 3 | Deux travailleurs concurrents et 100 tâches : chaque tâche est exécutée exactement une fois (test marqué `base`) | journal CI de `tests/travaux` |
| 4 | Une tâche dont le travailleur s'arrête en cours (bail expiré) est reprise par un autre travailleur (test marqué `base`) | journal CI de `tests/travaux` |
| 5 | Une clé d'exclusion empêche deux tâches du groupe `import` de tourner en même temps : la seconde attend la fin de la première (test marqué `base`) | journal CI de `tests/travaux` |
| 6 | Une planification (périodicité, heure, fuseau `Europe/Paris`) crée une seule tâche par échéance, même avec deux planificateurs actifs (test marqué `base`) | journal CI de `tests/travaux` |
| 7 | Chaque tâche expose état, avancement de 0 à 100, message, résultat et erreurs, renvoyés par une fonction de lecture testée | `uv run pytest tests/travaux -k etat` |
| 8 | CI verte sur la PR (job `verifications`), artefact `junit` publié ; rapport `rapports/02-travaux-de-fond.md` poussé | Onglet Checks de la PR et artefact `junit` ; `git show --stat` du rapport |

## Commandes

```sh
cd serveur && uv run pytest tests/travaux -q
bash ci/serveur.sh   # tests marqués base
```

## Contrôles transverses

- [ ] Seuls les fichiers déclarés et `rapports/02-travaux-de-fond.md` sont modifiés : `git diff --name-only origin/main...HEAD`
- [ ] Aucun test désactivé, ignoré ou supprimé : `git diff origin/main...HEAD | grep -nE '^-.*(def test_|it\(|test\()|skip|xfail|\.only\('` ne rend rien d'inquiétant
- [ ] Aucune valeur de secret ni domaine réel hors `.example` et `.test` dans les jeux d'essai : `git diff origin/main...HEAD | grep -nEi 'password=|secret=|\.fr\b'` relu ligne à ligne
- [ ] Aucun mot interdit par I2 dans les textes ajoutés : `git diff origin/main...HEAD | grep -niE 'fraudul|pirate|escroc|arnaque'` ne rend rien
- [ ] Versions des dépendances ajoutées figées dans le verrou et vérifiées à la source (rapport de session)
