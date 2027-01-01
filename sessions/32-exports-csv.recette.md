# Recette — Session 32 : Exports CSV de la file d'examen

Le recetteur n'a pas développé la session et ne modifie pas son code. Il vérifie chaque critère de `sessions/32-exports-csv.md` sur la branche de la PR `[S-32]` et rend un verdict : `VALIDÉE`, `VALIDÉE AVEC RÉSERVES` ou `REFUSÉE`.

## Vérifications des critères

| N° | Critère | Vérification |
| --- | --- | --- |
| 1 | `GET /api/exports/cas.csv` reprend les filtres de la file d'examen et contient adresse neutralisée, communes, score, signaux, état, dates et sources (Q9, test) | `uv run pytest tests/exports -k contenu` |
| 2 | Toute cellule qui commence par `=`, `+`, `-`, `@`, une tabulation ou un retour chariot est neutralisée (test) | `uv run pytest tests/exports -k formules` |
| 3 | Relecteurs et administrateurs exportent tous les cas, un lecteur seulement ceux de ses communes, et chaque export est journalisé (test marqué `base`) | journal CI |
| 4 | Le bouton d'export apparaît dans la barre d'actions de la file, et le parcours `e2e/tests/export.spec.ts` télécharge un fichier CSV non vide | journal CI de Playwright |
| 5 | CI verte sur la PR (job `verifications`), artefact `junit` publié ; rapport `rapports/32-exports-csv.md` poussé | Onglet Checks de la PR et artefact `junit` ; `git show --stat` du rapport |

## Commandes

```sh
cd serveur && uv run pytest tests/exports -q
bash ci/parcours.sh
```

## Contrôles transverses

- [ ] Seuls les fichiers déclarés et `rapports/32-exports-csv.md` sont modifiés : `git diff --name-only origin/main...HEAD`
- [ ] Aucun test désactivé, ignoré ou supprimé : `git diff origin/main...HEAD | grep -nE '^-.*(def test_|it\(|test\()|skip|xfail|\.only\('` ne rend rien d'inquiétant
- [ ] Aucune valeur de secret ni domaine réel hors `.example` et `.test` dans les jeux d'essai : `git diff origin/main...HEAD | grep -nEi 'password=|secret=|\.fr\b'` relu ligne à ligne
- [ ] Aucun mot interdit par I2 dans les textes ajoutés : `git diff origin/main...HEAD | grep -niE 'fraudul|pirate|escroc|arnaque'` ne rend rien
- [ ] Versions des dépendances ajoutées figées dans le verrou et vérifiées à la source (rapport de session)
