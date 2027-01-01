# Recette — Session 25 : Adresses légitimes et retour des cas écartés

Le recetteur n'a pas développé la session et ne modifie pas son code. Il vérifie chaque critère de `sessions/25-adresses-legitimes-et-retours.md` sur la branche de la PR `[S-25]` et rend un verdict : `VALIDÉE`, `VALIDÉE AVEC RÉSERVES` ou `REFUSÉE`.

## Vérifications des critères

| N° | Critère | Vérification |
| --- | --- | --- |
| 1 | La page `adresses-legitimes` et son API (administrateur) ajoutent et retirent une adresse avec un motif obligatoire, journalisé (tests) | `uv run pytest tests/legitimes -k liste` |
| 2 | Une adresse de la liste ou jugée légitime ne crée plus de cas ni de notification aux détections suivantes (test marqué `base`) | journal CI |
| 3 | Elle revient seulement sur un changement important (Q5) : nouvelle date de création, MX ou site apparus depuis la décision, fin de la redirection vers le site officiel, hausse du score d'au moins 20 points (un test par changement) | `uv run pytest tests/legitimes -k retour` |
| 4 | Le cas revenu affiche le changement expliqué et la décision précédente dans la section `retour` de la fiche (test) | `cd interface && npx vitest run retour` |
| 5 | Le parcours `e2e/tests/adresses-legitimes.spec.ts` ajoute une adresse à la liste et vérifie qu'elle ne figure plus dans la file, sans violation axe | journal CI de Playwright |
| 6 | `serveur/tests/detection/test_moteur.py` vérifie toujours la fusion par adresse, le rattachement à toutes les communes et l'exclusion des adresses officielles | `uv run pytest tests/detection` |
| 7 | CI verte sur la PR (job `verifications`), artefact `junit` publié ; rapport `rapports/25-adresses-legitimes-et-retours.md` poussé | Onglet Checks de la PR et artefact `junit` ; `git show --stat` du rapport |

## Commandes

```sh
cd serveur && uv run pytest tests/legitimes tests/detection -q
bash ci/parcours.sh
```

## Contrôles transverses

- [ ] Seuls les fichiers déclarés et `rapports/25-adresses-legitimes-et-retours.md` sont modifiés : `git diff --name-only origin/main...HEAD`
- [ ] Aucun test désactivé, ignoré ou supprimé : `git diff origin/main...HEAD | grep -nE '^-.*(def test_|it\(|test\()|skip|xfail|\.only\('` ne rend rien d'inquiétant
- [ ] Aucune valeur de secret ni domaine réel hors `.example` et `.test` dans les jeux d'essai : `git diff origin/main...HEAD | grep -nEi 'password=|secret=|\.fr\b'` relu ligne à ligne
- [ ] Aucun mot interdit par I2 dans les textes ajoutés : `git diff origin/main...HEAD | grep -niE 'fraudul|pirate|escroc|arnaque'` ne rend rien
- [ ] Versions des dépendances ajoutées figées dans le verrou et vérifiées à la source (rapport de session)
