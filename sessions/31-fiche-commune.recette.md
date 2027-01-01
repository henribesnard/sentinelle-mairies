# Recette — Session 31 : Fiche d'une commune

Le recetteur n'a pas développé la session et ne modifie pas son code. Il vérifie chaque critère de `sessions/31-fiche-commune.md` sur la branche de la PR `[S-31]` et rend un verdict : `VALIDÉE`, `VALIDÉE AVEC RÉSERVES` ou `REFUSÉE`.

## Vérifications des critères

| N° | Critère | Vérification |
| --- | --- | --- |
| 1 | `GET /api/communes/{code_insee}` renvoie les informations ANCT conservées, les adresses officielles avec leur historique et les cas rattachés ; un lecteur hors de cette commune reçoit 404 (test marqué `base`) | journal CI |
| 2 | La page `commune` affiche chaque information avec sa source et sa date, « inconnue » quand elle manque (I6, tests) | `cd interface && npx vitest run commune` |
| 3 | La section `communes` de la fiche d'un cas mène à la fiche de chaque commune rattachée (test) | `cd interface && npx vitest run communes` |
| 4 | Le parcours `e2e/tests/fiche-commune.spec.ts` ouvre une fiche de commune depuis une fiche de cas, sans violation axe | journal CI de Playwright |
| 5 | CI verte sur la PR (job `verifications`), artefact `junit` publié ; rapport `rapports/31-fiche-commune.md` poussé | Onglet Checks de la PR et artefact `junit` ; `git show --stat` du rapport |

## Commandes

```sh
cd serveur && uv run pytest tests/api_commune -q
bash ci/parcours.sh
```

## Contrôles transverses

- [ ] Seuls les fichiers déclarés et `rapports/31-fiche-commune.md` sont modifiés : `git diff --name-only origin/main...HEAD`
- [ ] Aucun test désactivé, ignoré ou supprimé : `git diff origin/main...HEAD | grep -nE '^-.*(def test_|it\(|test\()|skip|xfail|\.only\('` ne rend rien d'inquiétant
- [ ] Aucune valeur de secret ni domaine réel hors `.example` et `.test` dans les jeux d'essai : `git diff origin/main...HEAD | grep -nEi 'password=|secret=|\.fr\b'` relu ligne à ligne
- [ ] Aucun mot interdit par I2 dans les textes ajoutés : `git diff origin/main...HEAD | grep -niE 'fraudul|pirate|escroc|arnaque'` ne rend rien
- [ ] Versions des dépendances ajoutées figées dans le verrou et vérifiées à la source (rapport de session)
