# Recette — Session 21 : Lecture web sécurisée de la page d'accueil

Le recetteur n'a pas développé la session et ne modifie pas son code. Il vérifie chaque critère de `sessions/21-lecture-web-securisee.md` sur la branche de la PR `[S-21]` et rend un verdict : `VALIDÉE`, `VALIDÉE AVEC RÉSERVES` ou `REFUSÉE`.

## Vérifications des critères

| N° | Critère | Vérification |
| --- | --- | --- |
| 1 | Seules la page d'accueil et `/robots.txt` sont lues, en HTTP ou HTTPS sur les ports 80 et 443, par la méthode GET, sans JavaScript, formulaire ni autre ressource (I1, tests) | `uv run pytest tests/observations_web -k perimetre` |
| 2 | Une adresse privée, locale, de lien local ou de métadonnées (`169.254.169.254`, `127.0.0.1`, `::1`, `10.0.0.0/8`, `fd00::/8`…) est refusée à chaque redirection sur l'adresse IP réellement contactée ; un test simule un DNS rebinding et un autre une redirection vers une adresse interne (§ 12) | `uv run pytest tests/observations_web -k 'interne or rebinding'` |
| 3 | Plafonds de 1 Mo, 10 secondes au total et 5 redirections (Q11, configurables), chacun vérifié par un site simulé | `uv run pytest tests/observations_web -k plafonds` |
| 4 | Au plus une lecture par adresse et par jour ; un `robots.txt` qui interdit la page empêche la lecture ; l'agent utilisateur vaut `SentinelleDesMairies/<version> (+https://github.com/henribesnard/sentinelle-mairies)` (tests) | `uv run pytest tests/observations_web -k 'quota or robots or agent'` |
| 5 | Seuls le titre, le code de réponse, les redirections, le certificat (émetteur, dates, validité) et une empreinte SHA-256 sont conservés, jamais la page ; un certificat invalide est consigné comme signal (tests) | `uv run pytest tests/observations_web -k conservation` |
| 6 | CI verte sur la PR (job `verifications`), artefact `junit` publié ; rapport `rapports/21-lecture-web-securisee.md` poussé | Onglet Checks de la PR et artefact `junit` ; `git show --stat` du rapport |

## Commandes

```sh
cd serveur && uv run pytest tests/observations_web -q
```

## Contrôles transverses

- [ ] Seuls les fichiers déclarés et `rapports/21-lecture-web-securisee.md` sont modifiés : `git diff --name-only origin/main...HEAD`
- [ ] Aucun test désactivé, ignoré ou supprimé : `git diff origin/main...HEAD | grep -nE '^-.*(def test_|it\(|test\()|skip|xfail|\.only\('` ne rend rien d'inquiétant
- [ ] Aucune valeur de secret ni domaine réel hors `.example` et `.test` dans les jeux d'essai : `git diff origin/main...HEAD | grep -nEi 'password=|secret=|\.fr\b'` relu ligne à ligne
- [ ] Aucun mot interdit par I2 dans les textes ajoutés : `git diff origin/main...HEAD | grep -niE 'fraudul|pirate|escroc|arnaque'` ne rend rien
- [ ] Versions des dépendances ajoutées figées dans le verrou et vérifiées à la source (rapport de session)
