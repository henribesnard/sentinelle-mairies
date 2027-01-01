# Recette — Session 13 : API et écran des imports

Le recetteur n'a pas développé la session et ne modifie pas son code. Il vérifie chaque critère de `sessions/13-imports-ecran.md` sur la branche de la PR `[S-13]` et rend un verdict : `VALIDÉE`, `VALIDÉE AVEC RÉSERVES` ou `REFUSÉE`.

## Vérifications des critères

| N° | Critère | Vérification |
| --- | --- | --- |
| 1 | `POST /api/imports` (administrateur) lance un import ANCT ou Afnic depuis la source ou un fichier déposé ; un second import lancé pendant le premier est mis en attente (test) | `uv run pytest tests/api_imports -k lancement` |
| 2 | `GET /api/imports` et `GET /api/imports/{id}` renvoient état, avancement, résultat et erreurs, pour l'administrateur seulement (403 sinon, test) | `uv run pytest tests/api_imports -k lecture` |
| 3 | Les planifications valent par défaut ANCT chaque nuit et Afnic chaque semaine (Q7) ; l'administrateur les modifie et chaque modification est journalisée (test) | `uv run pytest tests/api_imports -k planification` |
| 4 | Un fichier déposé au-delà de la taille maximale configurée est refusé avec un message explicite (test) | `uv run pytest tests/api_imports -k taille` |
| 5 | La page `imports` affiche avancement, résultat, erreurs avec l'action suivante, date de chaque source et mention de la source et de la licence (tests Vitest) | `cd interface && npx vitest run imports` |
| 6 | Le parcours `e2e/tests/imports.spec.ts` dépose un fichier ANCT synthétique, suit l'import jusqu'à la fin et ne relève aucune violation axe | journal CI de Playwright |
| 7 | CI verte sur la PR (job `verifications`), artefact `junit` publié ; rapport `rapports/13-imports-ecran.md` poussé | Onglet Checks de la PR et artefact `junit` ; `git show --stat` du rapport |

## Commandes

```sh
cd serveur && uv run pytest tests/api_imports -q
cd interface && npx vitest run imports
bash ci/parcours.sh
```

## Contrôles transverses

- [ ] Seuls les fichiers déclarés et `rapports/13-imports-ecran.md` sont modifiés : `git diff --name-only origin/main...HEAD`
- [ ] Aucun test désactivé, ignoré ou supprimé : `git diff origin/main...HEAD | grep -nE '^-.*(def test_|it\(|test\()|skip|xfail|\.only\('` ne rend rien d'inquiétant
- [ ] Aucune valeur de secret ni domaine réel hors `.example` et `.test` dans les jeux d'essai : `git diff origin/main...HEAD | grep -nEi 'password=|secret=|\.fr\b'` relu ligne à ligne
- [ ] Aucun mot interdit par I2 dans les textes ajoutés : `git diff origin/main...HEAD | grep -niE 'fraudul|pirate|escroc|arnaque'` ne rend rien
- [ ] Versions des dépendances ajoutées figées dans le verrou et vérifiées à la source (rapport de session)
