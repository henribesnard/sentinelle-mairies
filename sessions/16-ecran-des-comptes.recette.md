# Recette — Session 16 : Écran des comptes et attribution des communes

Le recetteur n'a pas développé la session et ne modifie pas son code. Il vérifie chaque critère de `sessions/16-ecran-des-comptes.md` sur la branche de la PR `[S-16]` et rend un verdict : `VALIDÉE`, `VALIDÉE AVEC RÉSERVES` ou `REFUSÉE`.

## Vérifications des critères

| N° | Critère | Vérification |
| --- | --- | --- |
| 1 | La page `comptes` (administrateur) liste les comptes, en crée un avec son rôle, le désactive et réinitialise son mot de passe, affiché une seule fois (tests) | `cd interface && npx vitest run comptes` |
| 2 | L'administrateur attribue des communes à un lecteur par une recherche sur le nom ou le code INSEE (`GET /api/communes/recherche`, test) | `uv run pytest tests/api_communes_recherche` |
| 3 | Un relecteur ou un lecteur qui ouvre `/comptes` voit un message d'accès refusé, et l'API lui renvoie 403 (tests) | `cd interface && npx vitest run comptes` |
| 4 | Le parcours `e2e/tests/comptes.spec.ts` crée un lecteur, lui attribue une commune et le connecte, sans violation axe | journal CI de Playwright |
| 5 | CI verte sur la PR (job `verifications`), artefact `junit` publié ; rapport `rapports/16-ecran-des-comptes.md` poussé | Onglet Checks de la PR et artefact `junit` ; `git show --stat` du rapport |

## Commandes

```sh
cd interface && npx vitest run comptes
bash ci/parcours.sh
```

## Contrôles transverses

- [ ] Seuls les fichiers déclarés et `rapports/16-ecran-des-comptes.md` sont modifiés : `git diff --name-only origin/main...HEAD`
- [ ] Aucun test désactivé, ignoré ou supprimé : `git diff origin/main...HEAD | grep -nE '^-.*(def test_|it\(|test\()|skip|xfail|\.only\('` ne rend rien d'inquiétant
- [ ] Aucune valeur de secret ni domaine réel hors `.example` et `.test` dans les jeux d'essai : `git diff origin/main...HEAD | grep -nEi 'password=|secret=|\.fr\b'` relu ligne à ligne
- [ ] Aucun mot interdit par I2 dans les textes ajoutés : `git diff origin/main...HEAD | grep -niE 'fraudul|pirate|escroc|arnaque'` ne rend rien
- [ ] Versions des dépendances ajoutées figées dans le verrou et vérifiées à la source (rapport de session)
