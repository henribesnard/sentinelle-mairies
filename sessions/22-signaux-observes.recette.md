# Recette — Session 22 : Signaux observés et affichage des observations

Le recetteur n'a pas développé la session et ne modifie pas son code. Il vérifie chaque critère de `sessions/22-signaux-observes.md` sur la branche de la PR `[S-22]` et rend un verdict : `VALIDÉE`, `VALIDÉE AVEC RÉSERVES` ou `REFUSÉE`.

## Vérifications des critères

| N° | Critère | Vérification |
| --- | --- | --- |
| 1 | Quatre signaux s'ajoutent dans `score/signaux/` : messagerie active, site actif, titre de page citant la mairie, redirection vers le site officiel (qui baisse le score et classe le cas « probablement légitime »), chacun testé | `uv run pytest tests/signaux_observes -k signaux` |
| 2 | `GET /api/cas/{id}/observations` renvoie les observations DNS et web datées, avec les mêmes règles d'accès que la fiche (test marqué `base`) | journal CI |
| 3 | La section `observations` de la fiche affiche le titre de page en texte échappé, jamais en HTML (test avec un titre contenant `<script>`) | `cd interface && npx vitest run observations` |
| 4 | Le jeu de référence gagne au moins 20 cas de redirection vers le site officiel ; `metriques.json` est mis à jour et la variation justifiée dans `docs/QUALITE.md` | `uv run pytest tests/reference` |
| 5 | CI verte sur la PR (job `verifications`), artefact `junit` publié ; rapport `rapports/22-signaux-observes.md` poussé | Onglet Checks de la PR et artefact `junit` ; `git show --stat` du rapport |

## Commandes

```sh
cd serveur && uv run pytest tests/signaux_observes tests/reference -q
cd interface && npx vitest run observations
```

## Contrôles transverses

- [ ] Seuls les fichiers déclarés et `rapports/22-signaux-observes.md` sont modifiés : `git diff --name-only origin/main...HEAD`
- [ ] Aucun test désactivé, ignoré ou supprimé : `git diff origin/main...HEAD | grep -nE '^-.*(def test_|it\(|test\()|skip|xfail|\.only\('` ne rend rien d'inquiétant
- [ ] Aucune valeur de secret ni domaine réel hors `.example` et `.test` dans les jeux d'essai : `git diff origin/main...HEAD | grep -nEi 'password=|secret=|\.fr\b'` relu ligne à ligne
- [ ] Aucun mot interdit par I2 dans les textes ajoutés : `git diff origin/main...HEAD | grep -niE 'fraudul|pirate|escroc|arnaque'` ne rend rien
- [ ] Versions des dépendances ajoutées figées dans le verrou et vérifiées à la source (rapport de session)
