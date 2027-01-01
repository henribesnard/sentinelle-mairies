# Recette — Session 14 : File d'examen

Le recetteur n'a pas développé la session et ne modifie pas son code. Il vérifie chaque critère de `sessions/14-file-d-examen.md` sur la branche de la PR `[S-14]` et rend un verdict : `VALIDÉE`, `VALIDÉE AVEC RÉSERVES` ou `REFUSÉE`.

## Vérifications des critères

| N° | Critère | Vérification |
| --- | --- | --- |
| 1 | `GET /api/cas` trie par score décroissant, filtre par département, commune, type (D1 à D4), état et période de détection, et pagine par 50 (tests) | `uv run pytest tests/api_file -k filtres` |
| 2 | Un lecteur ne reçoit que les cas de ses communes, même avec un filtre sur une autre commune, en appelant l'API directement (test marqué `base`, § 3 et § 12) | journal CI |
| 3 | La page affiche l'adresse neutralisée (`exemple[.]fr`), les communes, le score, le type et l'état ; aucune adresse examinée n'est un lien cliquable (test) | `cd interface && npx vitest run file-examen` |
| 4 | Les filtres se manipulent au clavier, leur état est conservé dans l'adresse de la page, et une file vide est expliquée avec l'action suivante (tests) | `cd interface && npx vitest run file-examen` |
| 5 | Les avis de `GET /api/detection/avis` et les limites du § 4.4 s'affichent au-dessus de la file (test avec un avis simulé) | `cd interface && npx vitest run avis` |
| 6 | Un composant ajouté dans `interface/src/pages/file-examen/actions/` apparaît dans la barre d'actions de la file sans autre modification (test) | `cd interface && npx vitest run actions` |
| 7 | Le parcours `e2e/tests/file-examen.spec.ts` vérifie l'affichage à 390 px et 1440 px de large, sans violation axe | journal CI de Playwright |
| 8 | CI verte sur la PR (job `verifications`), artefact `junit` publié ; rapport `rapports/14-file-d-examen.md` poussé | Onglet Checks de la PR et artefact `junit` ; `git show --stat` du rapport |

## Commandes

```sh
cd serveur && uv run pytest tests/api_file -q
cd interface && npx vitest run file-examen
bash ci/parcours.sh
```

## Contrôles transverses

- [ ] Seuls les fichiers déclarés et `rapports/14-file-d-examen.md` sont modifiés : `git diff --name-only origin/main...HEAD`
- [ ] Aucun test désactivé, ignoré ou supprimé : `git diff origin/main...HEAD | grep -nE '^-.*(def test_|it\(|test\()|skip|xfail|\.only\('` ne rend rien d'inquiétant
- [ ] Aucune valeur de secret ni domaine réel hors `.example` et `.test` dans les jeux d'essai : `git diff origin/main...HEAD | grep -nEi 'password=|secret=|\.fr\b'` relu ligne à ligne
- [ ] Aucun mot interdit par I2 dans les textes ajoutés : `git diff origin/main...HEAD | grep -niE 'fraudul|pirate|escroc|arnaque'` ne rend rien
- [ ] Versions des dépendances ajoutées figées dans le verrou et vérifiées à la source (rapport de session)
