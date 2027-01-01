# Recette — Session 12 : Jeu de référence et contrôle de non-régression de la détection

Le recetteur n'a pas développé la session et ne modifie pas son code. Il vérifie chaque critère de `sessions/12-jeu-de-reference.md` sur la branche de la PR `[S-12]` et rend un verdict : `VALIDÉE`, `VALIDÉE AVEC RÉSERVES` ou `REFUSÉE`.

## Vérifications des critères

| N° | Critère | Vérification |
| --- | --- | --- |
| 1 | `serveur/tests/reference/cas.csv` contient au moins 200 cas fictifs étiquetés (homonymes, offices de tourisme, écoles, clubs, commerces, imitations, adresses disparues) | `python3 -c "import csv;print(sum(1 for _ in csv.DictReader(open('serveur/tests/reference/cas.csv'))))"` |
| 2 | Un test calcule faux positifs et oublis et les compare à `serveur/tests/reference/metriques.json` ; il échoue si l'une des deux valeurs se dégrade | `uv run pytest tests/reference` |
| 3 | Un test refuse tout domaine du jeu hors des extensions réservées `.example` et `.test` (§ 10, dépôt public) | `uv run pytest tests/reference -k domaines` |
| 4 | `docs/QUALITE.md` publie les métriques et explique comment justifier, dans la même PR, une dégradation acceptée | lecture de `docs/QUALITE.md` |
| 5 | CI verte sur la PR (job `verifications`), artefact `junit` publié ; rapport `rapports/12-jeu-de-reference.md` poussé | Onglet Checks de la PR et artefact `junit` ; `git show --stat` du rapport |

## Commandes

```sh
cd serveur && uv run pytest tests/reference -q
cat serveur/tests/reference/metriques.json
```

## Contrôles transverses

- [ ] Seuls les fichiers déclarés et `rapports/12-jeu-de-reference.md` sont modifiés : `git diff --name-only origin/main...HEAD`
- [ ] Aucun test désactivé, ignoré ou supprimé : `git diff origin/main...HEAD | grep -nE '^-.*(def test_|it\(|test\()|skip|xfail|\.only\('` ne rend rien d'inquiétant
- [ ] Aucune valeur de secret ni domaine réel hors `.example` et `.test` dans les jeux d'essai : `git diff origin/main...HEAD | grep -nEi 'password=|secret=|\.fr\b'` relu ligne à ligne
- [ ] Aucun mot interdit par I2 dans les textes ajoutés : `git diff origin/main...HEAD | grep -niE 'fraudul|pirate|escroc|arnaque'` ne rend rien
- [ ] Versions des dépendances ajoutées figées dans le verrou et vérifiées à la source (rapport de session)
