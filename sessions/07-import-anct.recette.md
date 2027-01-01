# Recette — Session 07 : Import des communes et de leur présence numérique (ANCT)

Le recetteur n'a pas développé la session et ne modifie pas son code. Il vérifie chaque critère de `sessions/07-import-anct.md` sur la branche de la PR `[S-07]` et rend un verdict : `VALIDÉE`, `VALIDÉE AVEC RÉSERVES` ou `REFUSÉE`.

## Vérifications des critères

| N° | Critère | Vérification |
| --- | --- | --- |
| 1 | L'adresse du fichier est lue dans la description `https://www.data.gouv.fr/api/1/datasets/donnees-de-la-presence-numerique-des-territoires/`, jamais écrite en dur (tests avec réponses HTTP simulées) | `uv run pytest tests/imports_anct -k description` |
| 2 | Le fichier gzip est lu en flux ; un en-tête différent des 20 colonnes du § 4.1 ou un gzip corrompu est refusé sans modifier les données visibles (test marqué `base`) | journal CI de `tests/imports_anct` |
| 3 | Seules les lignes de type commune sont retenues ; `telephone` n'est jamais conservé et de `adresse_messagerie` seul le domaine non générique est gardé (I5, Q6, test) | `uv run pytest tests/imports_anct -k 'commune or personnelles'` |
| 4 | Deux imports du même fichier donnent des tables au contenu identique (test marqué `base`) | journal CI |
| 5 | Un import interrompu par une exception au milieu du fichier ne laisse aucune donnée partielle visible (test marqué `base`) | journal CI |
| 6 | Chaque adresse officielle porte sa source, la date de l'import et ses dates de première et dernière observation ; une adresse disparue du fichier reste dans l'historique (test marqué `base`) | journal CI |
| 7 | L'import est une tâche du groupe `import`, journalisée, aussi lançable sur un fichier local par `sentinelle importer-anct --fichier CHEMIN` | `uv run sentinelle importer-anct --help` |
| 8 | Le jeu d'essai `serveur/tests/donnees/anct/` reprend le format réel avec des communes fictives et des domaines `.example` ou `.test` uniquement (test) | `uv run pytest tests/imports_anct -k jeu_essai` |
| 9 | CI verte sur la PR (job `verifications`), artefact `junit` publié ; rapport `rapports/07-import-anct.md` poussé | Onglet Checks de la PR et artefact `junit` ; `git show --stat` du rapport |

## Commandes

```sh
cd serveur && uv run pytest tests/imports_anct -q
uv run sentinelle importer-anct --fichier tests/donnees/anct/<fichier>.csv.gz   # sur une base locale
```

## Contrôles transverses

- [ ] Seuls les fichiers déclarés et `rapports/07-import-anct.md` sont modifiés : `git diff --name-only origin/main...HEAD`
- [ ] Aucun test désactivé, ignoré ou supprimé : `git diff origin/main...HEAD | grep -nE '^-.*(def test_|it\(|test\()|skip|xfail|\.only\('` ne rend rien d'inquiétant
- [ ] Aucune valeur de secret ni domaine réel hors `.example` et `.test` dans les jeux d'essai : `git diff origin/main...HEAD | grep -nEi 'password=|secret=|\.fr\b'` relu ligne à ligne
- [ ] Aucun mot interdit par I2 dans les textes ajoutés : `git diff origin/main...HEAD | grep -niE 'fraudul|pirate|escroc|arnaque'` ne rend rien
- [ ] Versions des dépendances ajoutées figées dans le verrou et vérifiées à la source (rapport de session)
