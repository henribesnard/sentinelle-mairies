# Recette — Session 24 : Décisions des relecteurs

Le recetteur n'a pas développé la session et ne modifie pas son code. Il vérifie chaque critère de `sessions/24-decisions.md` sur la branche de la PR `[S-24]` et rend un verdict : `VALIDÉE`, `VALIDÉE AVEC RÉSERVES` ou `REFUSÉE`.

## Vérifications des critères

| N° | Critère | Vérification |
| --- | --- | --- |
| 1 | `POST /api/cas/{id}/decisions` (relecteur, administrateur) enregistre « Légitime », « À surveiller » ou « Préoccupant » avec un motif obligatoire ; un motif vide renvoie 422 (tests) | `uv run pytest tests/decisions -k enregistrement` |
| 2 | Une décision se corrige par une nouvelle décision et `GET /api/cas/{id}/decisions` rend tout l'historique (test marqué `base`) | journal CI |
| 3 | Un lecteur reçoit 403 en écriture et ne lit les décisions que des cas de ses communes (test marqué `base`) | journal CI |
| 4 | Chaque décision est journalisée et l'état du cas suit la dernière décision (test) | `uv run pytest tests/decisions -k journal` |
| 5 | L'état préoccupant s'affiche « jugé préoccupant par un relecteur » (I2, test) | `cd interface && npx vitest run decision` |
| 6 | La section `decision` de la fiche et le parcours `e2e/tests/decision.spec.ts` décident puis corrigent un cas, sans violation axe | journal CI de Playwright |
| 7 | CI verte sur la PR (job `verifications`), artefact `junit` publié ; rapport `rapports/24-decisions.md` poussé | Onglet Checks de la PR et artefact `junit` ; `git show --stat` du rapport |

## Commandes

```sh
cd serveur && uv run pytest tests/decisions -q
bash ci/parcours.sh
```

## Contrôles transverses

- [ ] Seuls les fichiers déclarés et `rapports/24-decisions.md` sont modifiés : `git diff --name-only origin/main...HEAD`
- [ ] Aucun test désactivé, ignoré ou supprimé : `git diff origin/main...HEAD | grep -nE '^-.*(def test_|it\(|test\()|skip|xfail|\.only\('` ne rend rien d'inquiétant
- [ ] Aucune valeur de secret ni domaine réel hors `.example` et `.test` dans les jeux d'essai : `git diff origin/main...HEAD | grep -nEi 'password=|secret=|\.fr\b'` relu ligne à ligne
- [ ] Aucun mot interdit par I2 dans les textes ajoutés : `git diff origin/main...HEAD | grep -niE 'fraudul|pirate|escroc|arnaque'` ne rend rien
- [ ] Versions des dépendances ajoutées figées dans le verrou et vérifiées à la source (rapport de session)
