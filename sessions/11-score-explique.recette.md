# Recette — Session 11 : Score expliqué et réglages des poids

Le recetteur n'a pas développé la session et ne modifie pas son code. Il vérifie chaque critère de `sessions/11-score-explique.md` sur la branche de la PR `[S-11]` et rend un verdict : `VALIDÉE`, `VALIDÉE AVEC RÉSERVES` ou `REFUSÉE`.

## Vérifications des critères

| N° | Critère | Vérification |
| --- | --- | --- |
| 1 | L'ADR `docs/adr/0003-format-du-score.md` décrit le format : somme bornée de 0 à 100 de signaux pondérés, chacun avec son poids, sa source et son explication | lecture de l'ADR |
| 2 | Un signal ajouté dans `sentinelle/score/signaux/` entre dans le calcul sans autre modification (test avec un signal factice) | `uv run pytest tests/score -k registre` |
| 3 | Signaux livrés et testés un par un : degré de ressemblance, mots sensibles, création récente (moins de 90 jours, réglable), ancienneté (baisse le score), adresse autrefois officielle | `uv run pytest tests/score -k signaux` |
| 4 | Chaque cas conserve les signaux qui ont compté, leur poids, leur source et une phrase d'explication en français, sans vocabulaire interdit (I2, test) | `uv run pytest tests/score -k explication` |
| 5 | `GET /api/reglages/score` est lisible par relecteur et administrateur ; `PUT` est réservé à l'administrateur et journalise l'ancienne et la nouvelle valeur (test) | `uv run pytest tests/score -k reglages` |
| 6 | Un changement de poids recalcule les scores par une tâche et ne modifie aucune décision humaine (test marqué `base`) | journal CI |
| 7 | Le calcul est déterministe et n'appelle aucun service externe : une même entrée donne le même score (test) | `uv run pytest tests/score -k determinisme` |
| 8 | CI verte sur la PR (job `verifications`), artefact `junit` publié ; rapport `rapports/11-score-explique.md` poussé | Onglet Checks de la PR et artefact `junit` ; `git show --stat` du rapport |

## Commandes

```sh
cd serveur && uv run pytest tests/score -q
```

## Contrôles transverses

- [ ] Seuls les fichiers déclarés et `rapports/11-score-explique.md` sont modifiés : `git diff --name-only origin/main...HEAD`
- [ ] Aucun test désactivé, ignoré ou supprimé : `git diff origin/main...HEAD | grep -nE '^-.*(def test_|it\(|test\()|skip|xfail|\.only\('` ne rend rien d'inquiétant
- [ ] Aucune valeur de secret ni domaine réel hors `.example` et `.test` dans les jeux d'essai : `git diff origin/main...HEAD | grep -nEi 'password=|secret=|\.fr\b'` relu ligne à ligne
- [ ] Aucun mot interdit par I2 dans les textes ajoutés : `git diff origin/main...HEAD | grep -niE 'fraudul|pirate|escroc|arnaque'` ne rend rien
- [ ] Versions des dépendances ajoutées figées dans le verrou et vérifiées à la source (rapport de session)
