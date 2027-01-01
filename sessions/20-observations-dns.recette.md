# Recette — Session 20 : Observations DNS

Le recetteur n'a pas développé la session et ne modifie pas son code. Il vérifie chaque critère de `sessions/20-observations-dns.md` sur la branche de la PR `[S-20]` et rend un verdict : `VALIDÉE`, `VALIDÉE AVEC RÉSERVES` ou `REFUSÉE`.

## Vérifications des critères

| N° | Critère | Vérification |
| --- | --- | --- |
| 1 | Seules des requêtes A, AAAA, NS et MX partent, par le résolveur système ; un test refuse tout autre type et aucun code n'ouvre de connexion SMTP (I1) | `uv run pytest tests/observations_dns -k types` |
| 2 | Le débit est plafonné à 20 requêtes par seconde et un budget mensuel réglable par l'administrateur borne le total (Q3, test avec horloge simulée) | `uv run pytest tests/observations_dns -k debit` |
| 3 | Chaque observation est datée, sourcée et conservée ; « messagerie active » veut dire qu'un enregistrement MX est présent (test) | `uv run pytest tests/observations_dns -k stockage` |
| 4 | Une variante hors `.fr` qui résout devient un candidat D1 ; les variantes `.fr` absentes du dernier fichier Afnic sont aussi vérifiées (test) | `uv run pytest tests/observations_dns -k candidats` |
| 5 | Tous les tests emploient un DNS simulé et passent sans accès réseau | `uv run pytest tests/observations_dns` dans le conteneur des agents |
| 6 | CI verte sur la PR (job `verifications`), artefact `junit` publié ; rapport `rapports/20-observations-dns.md` poussé | Onglet Checks de la PR et artefact `junit` ; `git show --stat` du rapport |

## Commandes

```sh
cd serveur && uv run pytest tests/observations_dns -q
```

## Contrôles transverses

- [ ] Seuls les fichiers déclarés et `rapports/20-observations-dns.md` sont modifiés : `git diff --name-only origin/main...HEAD`
- [ ] Aucun test désactivé, ignoré ou supprimé : `git diff origin/main...HEAD | grep -nE '^-.*(def test_|it\(|test\()|skip|xfail|\.only\('` ne rend rien d'inquiétant
- [ ] Aucune valeur de secret ni domaine réel hors `.example` et `.test` dans les jeux d'essai : `git diff origin/main...HEAD | grep -nEi 'password=|secret=|\.fr\b'` relu ligne à ligne
- [ ] Aucun mot interdit par I2 dans les textes ajoutés : `git diff origin/main...HEAD | grep -niE 'fraudul|pirate|escroc|arnaque'` ne rend rien
- [ ] Versions des dépendances ajoutées figées dans le verrou et vérifiées à la source (rapport de session)
