# Recette — Session 28 : Dossier PDF d'un cas préoccupant

Le recetteur n'a pas développé la session et ne modifie pas son code. Il vérifie chaque critère de `sessions/28-dossier-pdf.md` sur la branche de la PR `[S-28]` et rend un verdict : `VALIDÉE`, `VALIDÉE AVEC RÉSERVES` ou `REFUSÉE`.

## Vérifications des critères

| N° | Critère | Vérification |
| --- | --- | --- |
| 1 | L'ADR `docs/adr/0004-bibliotheque-pdf.md` compare au moins deux bibliothèques libres de PDF (licence, dépendances système, version vérifiée sur PyPI) et justifie le choix | lecture de l'ADR |
| 2 | `GET /api/cas/{id}/dossier.pdf` produit le dossier d'un cas préoccupant pour un relecteur ou un administrateur, renvoie 409 pour un autre état, et journalise chaque production (tests) | `uv run pytest tests/dossier -k route` |
| 3 | Le texte extrait du PDF contient les faits avec dates et sources, les démarches avec renvois à l'Afnic et à Cybermalveillance.gouv.fr, un modèle de message pour la mairie et la mention « ne constitue pas un avis juridique » (test) | `uv run pytest tests/dossier -k contenu` |
| 4 | Le dossier d'un cas D3 recommande de mettre à jour la déclaration sur Service-Public ou de réenregistrer le nom, avec renvoi aux pages de l'Afnic (Q13, test) | `uv run pytest tests/dossier -k d3` |
| 5 | Le PDF affiche l'adresse neutralisée, aucun mot interdit (I2) ni emblème officiel (I7), et rien n'est envoyé automatiquement (I3) (tests) | `uv run pytest tests/dossier -k invariants` |
| 6 | La section `dossier` de la fiche propose le téléchargement ; le parcours `e2e/tests/dossier.spec.ts` télécharge un PDF non vide, sans violation axe | journal CI de Playwright |
| 7 | CI verte sur la PR (job `verifications`), artefact `junit` publié ; rapport `rapports/28-dossier-pdf.md` poussé | Onglet Checks de la PR et artefact `junit` ; `git show --stat` du rapport |

## Commandes

```sh
cd serveur && uv run pytest tests/dossier -q
bash ci/parcours.sh
```

## Contrôles transverses

- [ ] Seuls les fichiers déclarés et `rapports/28-dossier-pdf.md` sont modifiés : `git diff --name-only origin/main...HEAD`
- [ ] Aucun test désactivé, ignoré ou supprimé : `git diff origin/main...HEAD | grep -nE '^-.*(def test_|it\(|test\()|skip|xfail|\.only\('` ne rend rien d'inquiétant
- [ ] Aucune valeur de secret ni domaine réel hors `.example` et `.test` dans les jeux d'essai : `git diff origin/main...HEAD | grep -nEi 'password=|secret=|\.fr\b'` relu ligne à ligne
- [ ] Aucun mot interdit par I2 dans les textes ajoutés : `git diff origin/main...HEAD | grep -niE 'fraudul|pirate|escroc|arnaque'` ne rend rien
- [ ] Versions des dépendances ajoutées figées dans le verrou et vérifiées à la source (rapport de session)

## Recette humaine du porteur

- [ ] Le porteur relit un dossier produit en mode démonstration et le juge prêt à être relu par une mairie (§ 11, livraison 3).
