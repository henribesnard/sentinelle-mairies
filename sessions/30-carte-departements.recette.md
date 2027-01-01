# Recette — Session 30 : Carte des cas par département

Le recetteur n'a pas développé la session et ne modifie pas son code. Il vérifie chaque critère de `sessions/30-carte-departements.md` sur la branche de la PR `[S-30]` et rend un verdict : `VALIDÉE`, `VALIDÉE AVEC RÉSERVES` ou `REFUSÉE`.

## Vérifications des critères

| N° | Critère | Vérification |
| --- | --- | --- |
| 1 | L'ADR `docs/adr/0005-carte.md` fixe la bibliothèque de carte et la source des contours des départements (licence ouverte, version figée, obtenue par npm ou GitHub) | lecture de l'ADR |
| 2 | Le fond de carte est embarqué : le parcours `e2e/tests/carte.spec.ts` bloque tout domaine externe et la carte s'affiche quand même, sans requête refusée | journal CI de Playwright |
| 3 | Les départements d'outre-mer sont en encarts ; chaque département porte son nombre de cas, écrit en chiffres et pas seulement par la couleur (test) | `cd interface && npx vitest run carte` |
| 4 | Un tableau équivalent, navigable au clavier, accompagne la carte, et l'attribution de la source des contours est affichée (tests) | `cd interface && npx vitest run carte` |
| 5 | CI verte sur la PR (job `verifications`), artefact `junit` publié ; rapport `rapports/30-carte-departements.md` poussé | Onglet Checks de la PR et artefact `junit` ; `git show --stat` du rapport |

## Commandes

```sh
cd interface && npx vitest run carte
bash ci/parcours.sh
```

## Contrôles transverses

- [ ] Seuls les fichiers déclarés et `rapports/30-carte-departements.md` sont modifiés : `git diff --name-only origin/main...HEAD`
- [ ] Aucun test désactivé, ignoré ou supprimé : `git diff origin/main...HEAD | grep -nE '^-.*(def test_|it\(|test\()|skip|xfail|\.only\('` ne rend rien d'inquiétant
- [ ] Aucune valeur de secret ni domaine réel hors `.example` et `.test` dans les jeux d'essai : `git diff origin/main...HEAD | grep -nEi 'password=|secret=|\.fr\b'` relu ligne à ligne
- [ ] Aucun mot interdit par I2 dans les textes ajoutés : `git diff origin/main...HEAD | grep -niE 'fraudul|pirate|escroc|arnaque'` ne rend rien
- [ ] Versions des dépendances ajoutées figées dans le verrou et vérifiées à la source (rapport de session)
