# Recette — Session 18 : Mode démonstration

Le recetteur n'a pas développé la session et ne modifie pas son code. Il vérifie chaque critère de `sessions/18-mode-demonstration.md` sur la branche de la PR `[S-18]` et rend un verdict : `VALIDÉE`, `VALIDÉE AVEC RÉSERVES` ou `REFUSÉE`.

## Vérifications des critères

| N° | Critère | Vérification |
| --- | --- | --- |
| 1 | `docker compose run --rm api sentinelle demonstration` remplit la base de communes, domaines et cas fictifs (`.example`, `.test`) couvrant D2, D3, tous les états et au moins trois départements | `uv run pytest tests/demonstration -k contenu` |
| 2 | Relancée, la commande ne duplique rien ; sur une base qui contient des données importées réelles, elle refuse de s'exécuter sans l'option `--forcer` (tests marqués `base`) | journal CI |
| 3 | Une instance en démonstration affiche sur chaque page le bandeau « Données fictives de démonstration », composant de `interface/src/entete/` (test) | `cd interface && npx vitest run demonstration` |
| 4 | Le parcours `e2e/tests/demonstration.spec.ts` lance la commande, vérifie le bandeau et une file d'examen non vide | journal CI de Playwright |
| 5 | CI verte sur la PR (job `verifications`), artefact `junit` publié ; rapport `rapports/18-mode-demonstration.md` poussé | Onglet Checks de la PR et artefact `junit` ; `git show --stat` du rapport |

## Commandes

```sh
docker compose run --rm api sentinelle demonstration
bash ci/parcours.sh
```

## Contrôles transverses

- [ ] Seuls les fichiers déclarés et `rapports/18-mode-demonstration.md` sont modifiés : `git diff --name-only origin/main...HEAD`
- [ ] Aucun test désactivé, ignoré ou supprimé : `git diff origin/main...HEAD | grep -nE '^-.*(def test_|it\(|test\()|skip|xfail|\.only\('` ne rend rien d'inquiétant
- [ ] Aucune valeur de secret ni domaine réel hors `.example` et `.test` dans les jeux d'essai : `git diff origin/main...HEAD | grep -nEi 'password=|secret=|\.fr\b'` relu ligne à ligne
- [ ] Aucun mot interdit par I2 dans les textes ajoutés : `git diff origin/main...HEAD | grep -niE 'fraudul|pirate|escroc|arnaque'` ne rend rien
- [ ] Versions des dépendances ajoutées figées dans le verrou et vérifiées à la source (rapport de session)
