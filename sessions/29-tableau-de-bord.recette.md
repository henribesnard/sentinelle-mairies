# Recette — Session 29 : Tableau de bord

Le recetteur n'a pas développé la session et ne modifie pas son code. Il vérifie chaque critère de `sessions/29-tableau-de-bord.md` sur la branche de la PR `[S-29]` et rend un verdict : `VALIDÉE`, `VALIDÉE AVEC RÉSERVES` ou `REFUSÉE`.

## Vérifications des critères

| N° | Critère | Vérification |
| --- | --- | --- |
| 1 | `GET /api/tableau-de-bord` renvoie le nombre de cas par état, leur évolution hebdomadaire sur 12 semaines et la date de dernière mise à jour de chaque source ; un lecteur n'y compte que ses communes (test marqué `base`) | journal CI |
| 2 | La page `tableau-de-bord` présente chiffres et évolution, avec un tableau équivalent à chaque graphique (tests) | `cd interface && npx vitest run tableau-de-bord` |
| 3 | Une section ajoutée dans `interface/src/pages/tableau-de-bord/sections/` s'affiche sans autre modification (test avec une section factice) | `cd interface && npx vitest run sections` |
| 4 | Le parcours `e2e/tests/tableau-de-bord.spec.ts` vérifie l'affichage à 390 px et 1440 px, sans violation axe | journal CI de Playwright |
| 5 | CI verte sur la PR (job `verifications`), artefact `junit` publié ; rapport `rapports/29-tableau-de-bord.md` poussé | Onglet Checks de la PR et artefact `junit` ; `git show --stat` du rapport |

## Commandes

```sh
cd serveur && uv run pytest tests/tableau_de_bord -q
bash ci/parcours.sh
```

## Contrôles transverses

- [ ] Seuls les fichiers déclarés et `rapports/29-tableau-de-bord.md` sont modifiés : `git diff --name-only origin/main...HEAD`
- [ ] Aucun test désactivé, ignoré ou supprimé : `git diff origin/main...HEAD | grep -nE '^-.*(def test_|it\(|test\()|skip|xfail|\.only\('` ne rend rien d'inquiétant
- [ ] Aucune valeur de secret ni domaine réel hors `.example` et `.test` dans les jeux d'essai : `git diff origin/main...HEAD | grep -nEi 'password=|secret=|\.fr\b'` relu ligne à ligne
- [ ] Aucun mot interdit par I2 dans les textes ajoutés : `git diff origin/main...HEAD | grep -niE 'fraudul|pirate|escroc|arnaque'` ne rend rien
- [ ] Versions des dépendances ajoutées figées dans le verrou et vérifiées à la source (rapport de session)
