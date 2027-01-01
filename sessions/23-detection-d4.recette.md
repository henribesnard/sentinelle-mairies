# Recette — Session 23 : Détection D4 : ancienne adresse reprise

Le recetteur n'a pas développé la session et ne modifie pas son code. Il vérifie chaque critère de `sessions/23-detection-d4.md` sur la branche de la PR `[S-23]` et rend un verdict : `VALIDÉE`, `VALIDÉE AVEC RÉSERVES` ou `REFUSÉE`.

## Vérifications des critères

| N° | Critère | Vérification |
| --- | --- | --- |
| 1 | Un nom autrefois officiel dont la date de création est postérieure à la dernière date où il a été vu officiel, ou qui réapparaît après avoir été vu retiré, crée un cas D4 (un test par situation) | `uv run pytest tests/detection_d4 -k reprise` |
| 2 | Tant que l'historique ne compte qu'un seul import Afnic, D4 ne remonte rien et un avis de `detection/avis/` l'explique (test) | `uv run pytest tests/detection_d4 -k avis` |
| 3 | Le cas D4 porte le signal « adresse autrefois officielle » avec les dates vues et leurs sources (test) | `uv run pytest tests/detection_d4 -k signal` |
| 4 | Le jeu de référence gagne au moins 20 cas D4 fictifs ; `metriques.json` est mis à jour et la variation justifiée dans `docs/QUALITE.md` | `uv run pytest tests/reference` |
| 5 | CI verte sur la PR (job `verifications`), artefact `junit` publié ; rapport `rapports/23-detection-d4.md` poussé | Onglet Checks de la PR et artefact `junit` ; `git show --stat` du rapport |

## Commandes

```sh
cd serveur && uv run pytest tests/detection_d4 tests/reference -q
```

## Contrôles transverses

- [ ] Seuls les fichiers déclarés et `rapports/23-detection-d4.md` sont modifiés : `git diff --name-only origin/main...HEAD`
- [ ] Aucun test désactivé, ignoré ou supprimé : `git diff origin/main...HEAD | grep -nE '^-.*(def test_|it\(|test\()|skip|xfail|\.only\('` ne rend rien d'inquiétant
- [ ] Aucune valeur de secret ni domaine réel hors `.example` et `.test` dans les jeux d'essai : `git diff origin/main...HEAD | grep -nEi 'password=|secret=|\.fr\b'` relu ligne à ligne
- [ ] Aucun mot interdit par I2 dans les textes ajoutés : `git diff origin/main...HEAD | grep -niE 'fraudul|pirate|escroc|arnaque'` ne rend rien
- [ ] Versions des dépendances ajoutées figées dans le verrou et vérifiées à la source (rapport de session)
