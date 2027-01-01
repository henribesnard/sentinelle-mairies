# Recette — Session 15 : Fiche d'un cas

Le recetteur n'a pas développé la session et ne modifie pas son code. Il vérifie chaque critère de `sessions/15-fiche-d-un-cas.md` sur la branche de la PR `[S-15]` et rend un verdict : `VALIDÉE`, `VALIDÉE AVEC RÉSERVES` ou `REFUSÉE`.

## Vérifications des critères

| N° | Critère | Vérification |
| --- | --- | --- |
| 1 | `GET /api/cas/{id}` renvoie adresse officielle, adresse examinée, communes rattachées, signaux avec poids et source, et chronologie ; un lecteur hors des communes du cas reçoit 404 (test marqué `base`) | journal CI |
| 2 | La fiche montre les deux adresses côte à côte, différences surlignées et aussi décrites par un texte, pas seulement par la couleur (test) | `cd interface && npx vitest run comparaison` |
| 3 | L'adresse examinée s'affiche neutralisée (`exemple[.]fr`), jamais en lien, avec un bouton de copie qui copie l'adresse réelle (test) | `cd interface && npx vitest run copie` |
| 4 | Un cas D3 affiche l'adresse officielle déclarée, son état Afnic et sa date de retrait, sans vue côte à côte (Q13, test) | `cd interface && npx vitest run d3` |
| 5 | Toute donnée absente s'affiche « inconnue » et chaque information porte sa source et sa date (I6, test) | `cd interface && npx vitest run inconnue` |
| 6 | Une section ajoutée dans `interface/src/pages/cas/sections/` s'affiche dans la fiche à son rang, sans autre modification (test) | `cd interface && npx vitest run sections` |
| 7 | Le parcours `e2e/tests/fiche-cas.spec.ts` ouvre une fiche depuis l'adresse `/cas/{id}` sans violation axe ; la recette décrit l'essai de lecture par un non-technicien (§ 12) | journal CI ; recette humaine |
| 8 | CI verte sur la PR (job `verifications`), artefact `junit` publié ; rapport `rapports/15-fiche-d-un-cas.md` poussé | Onglet Checks de la PR et artefact `junit` ; `git show --stat` du rapport |

## Commandes

```sh
cd serveur && uv run pytest tests/api_fiche -q
cd interface && npx vitest run cas
bash ci/parcours.sh
```

## Contrôles transverses

- [ ] Seuls les fichiers déclarés et `rapports/15-fiche-d-un-cas.md` sont modifiés : `git diff --name-only origin/main...HEAD`
- [ ] Aucun test désactivé, ignoré ou supprimé : `git diff origin/main...HEAD | grep -nE '^-.*(def test_|it\(|test\()|skip|xfail|\.only\('` ne rend rien d'inquiétant
- [ ] Aucune valeur de secret ni domaine réel hors `.example` et `.test` dans les jeux d'essai : `git diff origin/main...HEAD | grep -nEi 'password=|secret=|\.fr\b'` relu ligne à ligne
- [ ] Aucun mot interdit par I2 dans les textes ajoutés : `git diff origin/main...HEAD | grep -niE 'fraudul|pirate|escroc|arnaque'` ne rend rien
- [ ] Versions des dépendances ajoutées figées dans le verrou et vérifiées à la source (rapport de session)

## Recette humaine du porteur

- [ ] Le porteur fait lire une fiche de démonstration à une personne non technicienne, qui explique sans aide pourquoi le cas est proposé (§ 12).
