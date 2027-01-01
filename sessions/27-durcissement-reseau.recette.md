# Recette — Session 27 : Durcissement réseau et exposition derrière un proxy HTTPS

Le recetteur n'a pas développé la session et ne modifie pas son code. Il vérifie chaque critère de `sessions/27-durcissement-reseau.md` sur la branche de la PR `[S-27]` et rend un verdict : `VALIDÉE`, `VALIDÉE AVEC RÉSERVES` ou `REFUSÉE`.

## Vérifications des critères

| N° | Critère | Vérification |
| --- | --- | --- |
| 1 | Le port publié écoute sur `127.0.0.1` par défaut ; écouter sur une autre adresse exige de renseigner `SENTINELLE_ADRESSE_ECOUTE` (test de la configuration Compose) | `uv run pytest tests/reseau -k ecoute` |
| 2 | `X-Forwarded-For` et `X-Forwarded-Proto` ne sont pris en compte que s'ils viennent d'une adresse de `SENTINELLE_PROXYS_DE_CONFIANCE` (tests avec et sans proxy de confiance) | `uv run pytest tests/reseau -k proxy` |
| 3 | Derrière un proxy HTTPS de confiance, les cookies portent `Secure` et la réponse porte `Strict-Transport-Security` ; `tests/comptes/test_cookies.py` vérifie toujours `HttpOnly` et `SameSite=Strict` | `uv run pytest tests/comptes/test_cookies.py tests/reseau` |
| 4 | La limitation des tentatives compte l'adresse du client transmise par le proxy de confiance, pas celle du proxy ; `tests/comptes/test_limitation.py` vérifie toujours 5 échecs en 15 minutes | `uv run pytest tests/comptes/test_limitation.py` |
| 5 | `docs/EXPOSITION.md` décrit l'exposition sur un réseau local derrière un proxy HTTPS géré par le porteur, avec un exemple de configuration non fourni dans Compose | lecture de `docs/EXPOSITION.md` |
| 6 | CI verte sur la PR (job `verifications`), artefact `junit` publié ; rapport `rapports/27-durcissement-reseau.md` poussé | Onglet Checks de la PR et artefact `junit` ; `git show --stat` du rapport |

## Commandes

```sh
cd serveur && uv run pytest tests/reseau tests/comptes -q
grep -n 127.0.0.1 compose.yaml
```

## Contrôles transverses

- [ ] Seuls les fichiers déclarés et `rapports/27-durcissement-reseau.md` sont modifiés : `git diff --name-only origin/main...HEAD`
- [ ] Aucun test désactivé, ignoré ou supprimé : `git diff origin/main...HEAD | grep -nE '^-.*(def test_|it\(|test\()|skip|xfail|\.only\('` ne rend rien d'inquiétant
- [ ] Aucune valeur de secret ni domaine réel hors `.example` et `.test` dans les jeux d'essai : `git diff origin/main...HEAD | grep -nEi 'password=|secret=|\.fr\b'` relu ligne à ligne
- [ ] Aucun mot interdit par I2 dans les textes ajoutés : `git diff origin/main...HEAD | grep -niE 'fraudul|pirate|escroc|arnaque'` ne rend rien
- [ ] Versions des dépendances ajoutées figées dans le verrou et vérifiées à la source (rapport de session)
