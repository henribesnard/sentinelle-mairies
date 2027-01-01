# Recette — Session 08 : Import des noms de domaine en .fr (Afnic) en flux

Le recetteur n'a pas développé la session et ne modifie pas son code. Il vérifie chaque critère de `sessions/08-import-afnic.md` sur la branche de la PR `[S-08]` et rend un verdict : `VALIDÉE`, `VALIDÉE AVEC RÉSERVES` ou `REFUSÉE`.

## Vérifications des critères

| N° | Critère | Vérification |
| --- | --- | --- |
| 1 | Le nom du fichier est calculé depuis l'année et le mois (`AAAAMM_OPENDATA_A-NomsDeDomaineEnPointFr.zip`), avec repli sur le mois précédent (tests avec réponses HTTP simulées) | `uv run pytest tests/imports_afnic -k nom_fichier` |
| 2 | Le ZIP est lu en flux sans extraction complète ; une taille décompressée au-delà de 2 Go ou un rapport de compression au-delà de 20 arrête et refuse l'import (Q11, valeurs configurables, test) | `uv run pytest tests/imports_afnic -k plafonds` |
| 3 | Un en-tête différent des 12 colonnes du § 4.2, un ZIP corrompu ou une date hors format JJ-MM-AAAA fait refuser le fichier sans toucher aux données visibles (test marqué `base`) | journal CI |
| 4 | Seuls le nom, le type du titulaire, le domaine IDN, les dates de création et de retrait et le bureau d'enregistrement sont conservés ; aucune colonne de localisation du titulaire n'est écrite en base (I5, test) | `uv run pytest tests/imports_afnic -k personnelles` |
| 5 | Sont conservés les adresses officielles et les noms acceptés par un filtre de `sentinelle/detection/filtres/` ; un filtre ajouté dans ce dossier est pris en compte sans modifier l'import (test) | `uv run pytest tests/imports_afnic -k filtres` |
| 6 | Chaque import enregistre l'état de chaque nom conservé (actif ou retiré, dates) dans l'historique, et deux imports identiques ne dupliquent rien (test marqué `base`) | journal CI |
| 7 | Un test génère 1 million de lignes synthétiques au format Afnic et vérifie un traitement en flux sous 300 Mo de mémoire maximale ; le débit mesuré et son extrapolation à 10 millions de lignes sont consignés dans `docs/IMPORTS.md` | `uv run pytest tests/imports_afnic -k performance` ; lecture de `docs/IMPORTS.md` |
| 8 | L'import est une tâche du groupe `import`, journalisée, lançable sur un fichier local par `sentinelle importer-afnic --fichier CHEMIN` | `uv run sentinelle importer-afnic --help` |
| 9 | CI verte sur la PR (job `verifications`), artefact `junit` publié ; rapport `rapports/08-import-afnic.md` poussé | Onglet Checks de la PR et artefact `junit` ; `git show --stat` du rapport |

## Commandes

```sh
cd serveur && uv run pytest tests/imports_afnic -q
uv run pytest tests/imports_afnic -k performance -s
```

## Contrôles transverses

- [ ] Seuls les fichiers déclarés et `rapports/08-import-afnic.md` sont modifiés : `git diff --name-only origin/main...HEAD`
- [ ] Aucun test désactivé, ignoré ou supprimé : `git diff origin/main...HEAD | grep -nE '^-.*(def test_|it\(|test\()|skip|xfail|\.only\('` ne rend rien d'inquiétant
- [ ] Aucune valeur de secret ni domaine réel hors `.example` et `.test` dans les jeux d'essai : `git diff origin/main...HEAD | grep -nEi 'password=|secret=|\.fr\b'` relu ligne à ligne
- [ ] Aucun mot interdit par I2 dans les textes ajoutés : `git diff origin/main...HEAD | grep -niE 'fraudul|pirate|escroc|arnaque'` ne rend rien
- [ ] Versions des dépendances ajoutées figées dans le verrou et vérifiées à la source (rapport de session)
