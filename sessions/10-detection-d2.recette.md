# Recette — Session 10 : Détection D2 : vocabulaire communal

Le recetteur n'a pas développé la session et ne modifie pas son code. Il vérifie chaque critère de `sessions/10-detection-d2.md` sur la branche de la PR `[S-10]` et rend un verdict : `VALIDÉE`, `VALIDÉE AVEC RÉSERVES` ou `REFUSÉE`.

## Vérifications des critères

| N° | Critère | Vérification |
| --- | --- | --- |
| 1 | Le filtre D2 de `detection/filtres/` retient les noms qui associent un nom de commune normalisé (accents, tirets, articles) à un mot de la liste versionnée (`mairie`, `ville`, `commune`, `services`, `urbanisme`, `etat-civil`, `amende`, `paiement`) | `uv run pytest tests/detection_d2 -k filtre` |
| 2 | La règle D2 crée un cas rattaché à toutes les communes dont le nom correspond : `mairie-saint-fictif.fr` est rattaché aux trois communes homonymes fictives du jeu d'essai (test) | `uv run pytest tests/detection_d2 -k homonymes` |
| 3 | Un nom de commune de moins de 4 lettres ou présent dans la liste versionnée des mots courants (Y, Eu, Bois, Le Port) n'est retenu que sur un segment exact délimité par un tiret ou un point (test) | `uv run pytest tests/detection_d2 -k courts` |
| 4 | Un nom qui est l'adresse officielle d'une commune ne crée jamais de cas D2 (test) | `uv run pytest tests/detection_d2 -k officielle` |
| 5 | Sur le jeu d'essai synthétique de la session, le nombre de cas D2 obtenu est égal à la valeur attendue écrite dans le test | `uv run pytest tests/detection_d2 -k decompte` |
| 6 | CI verte sur la PR (job `verifications`), artefact `junit` publié ; rapport `rapports/10-detection-d2.md` poussé | Onglet Checks de la PR et artefact `junit` ; `git show --stat` du rapport |

## Commandes

```sh
cd serveur && uv run pytest tests/detection_d2 -q
```

## Contrôles transverses

- [ ] Seuls les fichiers déclarés et `rapports/10-detection-d2.md` sont modifiés : `git diff --name-only origin/main...HEAD`
- [ ] Aucun test désactivé, ignoré ou supprimé : `git diff origin/main...HEAD | grep -nE '^-.*(def test_|it\(|test\()|skip|xfail|\.only\('` ne rend rien d'inquiétant
- [ ] Aucune valeur de secret ni domaine réel hors `.example` et `.test` dans les jeux d'essai : `git diff origin/main...HEAD | grep -nEi 'password=|secret=|\.fr\b'` relu ligne à ligne
- [ ] Aucun mot interdit par I2 dans les textes ajoutés : `git diff origin/main...HEAD | grep -niE 'fraudul|pirate|escroc|arnaque'` ne rend rien
- [ ] Versions des dépendances ajoutées figées dans le verrou et vérifiées à la source (rapport de session)
