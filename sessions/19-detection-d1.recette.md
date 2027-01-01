# Recette — Session 19 : Détection D1 : ressemblance et variantes

Le recetteur n'a pas développé la session et ne modifie pas son code. Il vérifie chaque critère de `sessions/19-detection-d1.md` sur la branche de la PR `[S-19]` et rend un verdict : `VALIDÉE`, `VALIDÉE AVEC RÉSERVES` ou `REFUSÉE`.

## Vérifications des critères

| N° | Critère | Vérification |
| --- | --- | --- |
| 1 | `generate_variants(domaine)` enveloppe `dnstwist` à une version figée (Q4) ; si cette version ne s'installe pas sous Python 3.12, la session s'arrête et le déclare avec une bibliothèque libre de remplacement | `uv run python -c 'import dnstwist'` ; `uv run pytest tests/detection_d1 -k interface` |
| 2 | Les variantes couvrent faute de frappe, lettre remplacée ou inversée, tiret ajouté ou retiré, homoglyphe IDN et autre extension (`.com`, `.net`, `.org`, `.eu`, `.info`), avec un test par famille | `uv run pytest tests/detection_d1 -k familles` |
| 3 | Les variantes `.fr` sont confrontées localement aux noms de l'Afnic par un filtre de `detection/filtres/`, sans aucune requête DNS (test) | `uv run pytest tests/detection_d1 -k local` |
| 4 | La règle D1 crée un cas avec son degré de ressemblance ; l'adresse officielle d'une autre commune ne devient jamais un cas (test) | `uv run pytest tests/detection_d1 -k regle` |
| 5 | La liste des variantes hors `.fr` à vérifier par DNS compte au plus 50 variantes par adresse officielle et par extension, les plus proches d'abord, nombre réglable (Q3, test) | `uv run pytest tests/detection_d1 -k budget` |
| 6 | Le jeu de référence gagne au moins 40 cas D1 fictifs ; `metriques.json` est mis à jour et la variation justifiée dans `docs/QUALITE.md` | `uv run pytest tests/reference` |
| 7 | CI verte sur la PR (job `verifications`), artefact `junit` publié ; rapport `rapports/19-detection-d1.md` poussé | Onglet Checks de la PR et artefact `junit` ; `git show --stat` du rapport |

## Commandes

```sh
cd serveur && uv run pytest tests/detection_d1 tests/reference -q
```

## Contrôles transverses

- [ ] Seuls les fichiers déclarés et `rapports/19-detection-d1.md` sont modifiés : `git diff --name-only origin/main...HEAD`
- [ ] Aucun test désactivé, ignoré ou supprimé : `git diff origin/main...HEAD | grep -nE '^-.*(def test_|it\(|test\()|skip|xfail|\.only\('` ne rend rien d'inquiétant
- [ ] Aucune valeur de secret ni domaine réel hors `.example` et `.test` dans les jeux d'essai : `git diff origin/main...HEAD | grep -nEi 'password=|secret=|\.fr\b'` relu ligne à ligne
- [ ] Aucun mot interdit par I2 dans les textes ajoutés : `git diff origin/main...HEAD | grep -niE 'fraudul|pirate|escroc|arnaque'` ne rend rien
- [ ] Versions des dépendances ajoutées figées dans le verrou et vérifiées à la source (rapport de session)
