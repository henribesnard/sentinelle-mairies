# Recette — Session 34 : Contrôle final des invariants et de l'accessibilité

Le recetteur n'a pas développé la session et ne modifie pas son code. Il vérifie chaque critère de `sessions/34-controle-final-invariants.md` sur la branche de la PR `[S-34]` et rend un verdict : `VALIDÉE`, `VALIDÉE AVEC RÉSERVES` ou `REFUSÉE`.

## Vérifications des critères

| N° | Critère | Vérification |
| --- | --- | --- |
| 1 | `docs/INVARIANTS.md` associe chaque règle I1 à I7 à au moins un test automatisé nommé, ou explique pourquoi elle ne se vérifie pas par un test ; un test vérifie que chaque test cité existe | `uv run pytest tests/invariants` |
| 2 | Le parcours `e2e/tests/accessibilite.spec.ts` visite toutes les pages dans les thèmes clair et sombre, à 390 px et 1440 px, sans violation axe de niveau A ou AA, et les parcourt au clavier seul | journal CI de Playwright |
| 3 | Le parcours `e2e/tests/liens-neutralises.spec.ts` vérifie qu'aucune page n'affiche une adresse examinée sous forme de lien `<a href>` | journal CI de Playwright |
| 4 | Les trois scripts `ci/serveur.sh`, `ci/interface.sh` et `ci/parcours.sh` passent sur la PR et tiennent dans les 45 minutes du job ; leurs durées sont relevées dans le rapport | durées des étapes dans le journal CI |
| 5 | CI verte sur la PR (job `verifications`), artefact `junit` publié ; rapport `rapports/34-controle-final-invariants.md` poussé | Onglet Checks de la PR et artefact `junit` ; `git show --stat` du rapport |

## Commandes

```sh
cd serveur && uv run pytest tests/invariants -q
bash ci/parcours.sh
```

## Contrôles transverses

- [ ] Seuls les fichiers déclarés et `rapports/34-controle-final-invariants.md` sont modifiés : `git diff --name-only origin/main...HEAD`
- [ ] Aucun test désactivé, ignoré ou supprimé : `git diff origin/main...HEAD | grep -nE '^-.*(def test_|it\(|test\()|skip|xfail|\.only\('` ne rend rien d'inquiétant
- [ ] Aucune valeur de secret ni domaine réel hors `.example` et `.test` dans les jeux d'essai : `git diff origin/main...HEAD | grep -nEi 'password=|secret=|\.fr\b'` relu ligne à ligne
- [ ] Aucun mot interdit par I2 dans les textes ajoutés : `git diff origin/main...HEAD | grep -niE 'fraudul|pirate|escroc|arnaque'` ne rend rien
- [ ] Versions des dépendances ajoutées figées dans le verrou et vérifiées à la source (rapport de session)
