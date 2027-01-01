# Recette — Session 09 : Moteur de détection et adresses officielles disparues (D3)

Le recetteur n'a pas développé la session et ne modifie pas son code. Il vérifie chaque critère de `sessions/09-moteur-de-detection-d3.md` sur la branche de la PR `[S-09]` et rend un verdict : `VALIDÉE`, `VALIDÉE AVEC RÉSERVES` ou `REFUSÉE`.

## Vérifications des critères

| N° | Critère | Vérification |
| --- | --- | --- |
| 1 | Une règle ajoutée dans `sentinelle/detection/regles/` est exécutée par la tâche `detection` sans autre modification (test) | `uv run pytest tests/detection -k registre` |
| 2 | La tâche crée ou met à jour un cas par adresse, rattaché à toutes les communes candidates ; relancée sur les mêmes données, elle ne crée aucun cas de plus (test marqué `base`) | journal CI |
| 3 | Deux communes homonymes ayant chacune leur site officiel ne créent aucun cas l'une contre l'autre (test marqué `base`, § 12) | journal CI |
| 4 | D3 : un site déclaré dont le nom est retiré selon l'Afnic crée un cas de type D3 avec la date de retrait et ses sources ; un site actif n'en crée aucun (test) | `uv run pytest tests/detection -k d3` |
| 5 | Un site officiel hébergé sur une plateforme partagée est signalé « adresse officielle sur plateforme partagée » et exclu de la comparaison (test) | `uv run pytest tests/detection -k plateforme` |
| 6 | La tâche `detection` s'enchaîne après chaque import réussi, puis exécute chaque étape ajoutée dans `sentinelle/detection/apres/` (test avec une étape factice) | `uv run pytest tests/detection -k enchainement` |
| 7 | `GET /api/detection/avis` renvoie les avis fournis par les modules de `sentinelle/detection/avis/` (test avec un avis factice) | `uv run pytest tests/detection -k avis` |
| 8 | CI verte sur la PR (job `verifications`), artefact `junit` publié ; rapport `rapports/09-moteur-de-detection-d3.md` poussé | Onglet Checks de la PR et artefact `junit` ; `git show --stat` du rapport |

## Commandes

```sh
cd serveur && uv run pytest tests/detection -q
bash ci/serveur.sh
```

## Contrôles transverses

- [ ] Seuls les fichiers déclarés et `rapports/09-moteur-de-detection-d3.md` sont modifiés : `git diff --name-only origin/main...HEAD`
- [ ] Aucun test désactivé, ignoré ou supprimé : `git diff origin/main...HEAD | grep -nE '^-.*(def test_|it\(|test\()|skip|xfail|\.only\('` ne rend rien d'inquiétant
- [ ] Aucune valeur de secret ni domaine réel hors `.example` et `.test` dans les jeux d'essai : `git diff origin/main...HEAD | grep -nEi 'password=|secret=|\.fr\b'` relu ligne à ligne
- [ ] Aucun mot interdit par I2 dans les textes ajoutés : `git diff origin/main...HEAD | grep -niE 'fraudul|pirate|escroc|arnaque'` ne rend rien
- [ ] Versions des dépendances ajoutées figées dans le verrou et vérifiées à la source (rapport de session)
