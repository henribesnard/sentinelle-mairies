# Recette — Session 17 : Écrans des réglages du score et du journal

Le recetteur n'a pas développé la session et ne modifie pas son code. Il vérifie chaque critère de `sessions/17-reglages-et-journal.md` sur la branche de la PR `[S-17]` et rend un verdict : `VALIDÉE`, `VALIDÉE AVEC RÉSERVES` ou `REFUSÉE`.

## Vérifications des critères

| N° | Critère | Vérification |
| --- | --- | --- |
| 1 | La page `reglages` montre le poids de chaque signal et son explication ; l'administrateur le modifie, le relecteur le lit sans pouvoir le changer (tests) | `cd interface && npx vitest run reglages` |
| 2 | `GET /api/journal` (administrateur seulement) filtre par action, acteur et période et pagine par 100 (tests) | `uv run pytest tests/api_journal` |
| 3 | Une tâche planifiée purge les entrées du journal plus anciennes que la durée de conservation, 365 jours par défaut et configurable (test marqué `base`) | journal CI |
| 4 | La page `journal` affiche chaque entrée en texte échappé, avec des filtres utilisables au clavier (tests) | `cd interface && npx vitest run journal` |
| 5 | Le parcours `e2e/tests/reglages-journal.spec.ts` change un poids puis retrouve l'entrée correspondante dans le journal, sans violation axe | journal CI de Playwright |
| 6 | CI verte sur la PR (job `verifications`), artefact `junit` publié ; rapport `rapports/17-reglages-et-journal.md` poussé | Onglet Checks de la PR et artefact `junit` ; `git show --stat` du rapport |

## Commandes

```sh
cd serveur && uv run pytest tests/api_journal -q
cd interface && npx vitest run reglages journal
bash ci/parcours.sh
```

## Contrôles transverses

- [ ] Seuls les fichiers déclarés et `rapports/17-reglages-et-journal.md` sont modifiés : `git diff --name-only origin/main...HEAD`
- [ ] Aucun test désactivé, ignoré ou supprimé : `git diff origin/main...HEAD | grep -nE '^-.*(def test_|it\(|test\()|skip|xfail|\.only\('` ne rend rien d'inquiétant
- [ ] Aucune valeur de secret ni domaine réel hors `.example` et `.test` dans les jeux d'essai : `git diff origin/main...HEAD | grep -nEi 'password=|secret=|\.fr\b'` relu ligne à ligne
- [ ] Aucun mot interdit par I2 dans les textes ajoutés : `git diff origin/main...HEAD | grep -niE 'fraudul|pirate|escroc|arnaque'` ne rend rien
- [ ] Versions des dépendances ajoutées figées dans le verrou et vérifiées à la source (rapport de session)
