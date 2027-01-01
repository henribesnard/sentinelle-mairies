# Recette — Session 03 : Comptes, rôles, sessions et journal d'audit

Le recetteur n'a pas développé la session et ne modifie pas son code. Il vérifie chaque critère de `sessions/03-comptes-et-sessions.md` sur la branche de la PR `[S-03]` et rend un verdict : `VALIDÉE`, `VALIDÉE AVEC RÉSERVES` ou `REFUSÉE`.

## Vérifications des critères

| N° | Critère | Vérification |
| --- | --- | --- |
| 1 | Les mots de passe sont hachés en Argon2id : un test vérifie que la valeur stockée commence par `$argon2id$` | `uv run pytest tests/comptes -k hachage` |
| 2 | `POST /api/connexion` pose un cookie `HttpOnly` et `SameSite=Strict`, avec `Secure` quand `SENTINELLE_COOKIE_SECURE` vaut `true` (test dans `tests/comptes/test_cookies.py`) | `uv run pytest tests/comptes/test_cookies.py` |
| 3 | Une session expire après 8 heures d'inactivité (valeur configurable) ; test avec horloge simulée | `uv run pytest tests/comptes -k expiration` |
| 4 | Toute requête modifiante sans jeton CSRF valide renvoie 403 (test) | `uv run pytest tests/comptes -k csrf` |
| 5 | Après 5 échecs en 15 minutes pour un même identifiant ou une même adresse, la connexion renvoie 429 pendant 15 minutes (valeurs configurables, test dans `tests/comptes/test_limitation.py`) | `uv run pytest tests/comptes/test_limitation.py` |
| 6 | Rôles administrateur, relecteur et lecteur, un seul par compte, l'administrateur ayant aussi les droits du relecteur (Q12) ; un test paramétré vérifie chaque route de comptes pour chaque rôle | `uv run pytest tests/comptes -k roles` |
| 7 | `sentinelle creer-admin` crée le premier administrateur et refuse s'il en existe déjà un ; l'administrateur crée, désactive un compte et réinitialise son mot de passe par l'API, sans courriel | `uv run pytest tests/comptes -k 'admin or reinitialisation'` |
| 8 | Un test parcourt toutes les routes montées et vérifie que chacune exige une session, sauf `/api/sante` et `/api/connexion` (I4) | `uv run pytest tests/comptes -k routes_protegees` |
| 9 | Chaque réponse porte `Content-Security-Policy` avec `default-src 'self'` et sans `unsafe-inline` pour les scripts, ainsi que `X-Content-Type-Options: nosniff` (test) | `uv run pytest tests/comptes -k entetes` |
| 10 | La fonction `journaliser` enregistre acteur, action, objet et date ; création, désactivation et réinitialisation d'un compte sont journalisées (test marqué `base`) | journal CI de `tests/comptes` |
| 11 | CI verte sur la PR (job `verifications`), artefact `junit` publié ; rapport `rapports/03-comptes-et-sessions.md` poussé | Onglet Checks de la PR et artefact `junit` ; `git show --stat` du rapport |

## Commandes

```sh
cd serveur && uv run pytest tests/comptes -q
curl -si -X POST http://127.0.0.1:8000/api/connexion ...   # lecture des en-têtes Set-Cookie et Content-Security-Policy
```

## Contrôles transverses

- [ ] Seuls les fichiers déclarés et `rapports/03-comptes-et-sessions.md` sont modifiés : `git diff --name-only origin/main...HEAD`
- [ ] Aucun test désactivé, ignoré ou supprimé : `git diff origin/main...HEAD | grep -nE '^-.*(def test_|it\(|test\()|skip|xfail|\.only\('` ne rend rien d'inquiétant
- [ ] Aucune valeur de secret ni domaine réel hors `.example` et `.test` dans les jeux d'essai : `git diff origin/main...HEAD | grep -nEi 'password=|secret=|\.fr\b'` relu ligne à ligne
- [ ] Aucun mot interdit par I2 dans les textes ajoutés : `git diff origin/main...HEAD | grep -niE 'fraudul|pirate|escroc|arnaque'` ne rend rien
- [ ] Versions des dépendances ajoutées figées dans le verrou et vérifiées à la source (rapport de session)
