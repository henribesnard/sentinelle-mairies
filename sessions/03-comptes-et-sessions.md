---
numero: "03"
titre: "Comptes, rôles, sessions et journal d'audit"
phase: "0"
depend_de: ["01"]
environnement: CLOUD
precision_environnement: "tests marqués `base` et parcours vérifiés en CI (pas de Docker dans le conteneur des agents)"
complexite: 3
fichiers_declares:
  - "serveur/pyproject.toml"
  - "serveur/uv.lock"
  - "serveur/src/sentinelle/comptes/"
  - "serveur/src/sentinelle/journal/"
  - "serveur/src/sentinelle/modeles/comptes.py"
  - "serveur/src/sentinelle/modeles/journal.py"
  - "serveur/src/sentinelle/api/application.py"
  - "serveur/src/sentinelle/api/securite.py"
  - "serveur/src/sentinelle/api/routes/connexion.py"
  - "serveur/src/sentinelle/api/routes/comptes.py"
  - "serveur/src/sentinelle/commandes/creer_admin.py"
  - "serveur/migrations/versions/*_comptes.py"
  - "serveur/tests/comptes/"
  - "docs/SECURITE.md"
criteres:
  1: "Les mots de passe sont hachés en Argon2id : un test vérifie que la valeur stockée commence par `$argon2id$`"
  2: "`POST /api/connexion` pose un cookie `HttpOnly` et `SameSite=Strict`, avec `Secure` quand `SENTINELLE_COOKIE_SECURE` vaut `true` (test dans `tests/comptes/test_cookies.py`)"
  3: "Une session expire après 8 heures d'inactivité (valeur configurable) ; test avec horloge simulée"
  4: "Toute requête modifiante sans jeton CSRF valide renvoie 403 (test)"
  5: "Après 5 échecs en 15 minutes pour un même identifiant ou une même adresse, la connexion renvoie 429 pendant 15 minutes (valeurs configurables, test dans `tests/comptes/test_limitation.py`)"
  6: "Rôles administrateur, relecteur et lecteur, un seul par compte, l'administrateur ayant aussi les droits du relecteur (Q12) ; un test paramétré vérifie chaque route de comptes pour chaque rôle"
  7: "`sentinelle creer-admin` crée le premier administrateur et refuse s'il en existe déjà un ; l'administrateur crée, désactive un compte et réinitialise son mot de passe par l'API, sans courriel"
  8: "Un test parcourt toutes les routes montées et vérifie que chacune exige une session, sauf `/api/sante` et `/api/connexion` (I4)"
  9: "Chaque réponse porte `Content-Security-Policy` avec `default-src 'self'` et sans `unsafe-inline` pour les scripts, ainsi que `X-Content-Type-Options: nosniff` (test)"
  10: "La fonction `journaliser` enregistre acteur, action, objet et date ; création, désactivation et réinitialisation d'un compte sont journalisées (test marqué `base`)"
  11: "CI verte sur la PR (job `verifications`), artefact `junit` publié ; rapport `rapports/03-comptes-et-sessions.md` poussé"
recette: sessions/03-comptes-et-sessions.recette.md
---

# Session 03 — Comptes, rôles, sessions et journal d'audit

## Objectif

Fournir l'authentification, les trois rôles, les protections de session et le journal des actions importantes.

## Spécification de référence

§ 3 (rôles, pas d'inscription libre), § 9 (mots de passe, sessions, CSRF, limitation, CSP, journal), I3, I4 ; réponse Q1 (cookies `Secure` derrière proxy), hypothèse Q12.

## Dépendances

Sessions fusionnées avant celle-ci : 01.

## Périmètre

- Modèle utilisateur (identifiant, hachage Argon2id, rôle, actif, dates), sessions côté serveur en base, cookie de session signé par `SENTINELLE_CLE_SESSION`.
- Connexion, déconnexion, session courante (`GET /api/session` avec rôle et jeton CSRF).
- Dépendances FastAPI `exiger_session` et `exiger_role` réutilisables par toutes les routes (`api/securite.py`).
- Protection CSRF par jeton synchronisé dans un en-tête, limitation des tentatives, en-têtes de sécurité (intergiciel dans `application.py`).
- Routes d'administration des comptes : lister, créer, désactiver, réinitialiser un mot de passe (mot de passe provisoire affiché une seule fois). Règle de mot de passe : au moins 12 caractères.
- Commande `sentinelle creer-admin` (identifiant et mot de passe lus sur l'entrée standard).
- Journal d'audit (`sentinelle/journal/`) : table et fonction `journaliser(acteur, action, objet, details)` utilisées par toutes les sessions.
- `docs/SECURITE.md` : choix et valeurs par défaut.

## Hors périmètre

- Attribution des communes aux lecteurs (session 04).
- Écran des comptes (session 16) et lecture du journal (session 17).
- Proxy de confiance et en-tête HSTS (session 27).

## Points d'extension et fichiers partagés

- Modules imposés : `sentinelle/comptes/cookies.py` (pose des cookies) et `sentinelle/comptes/limitation.py` (comptage des tentatives), que la session 27 modifiera.
- Noms de fichiers de test imposés : `serveur/tests/comptes/test_cookies.py` (cookies) et `serveur/tests/comptes/test_limitation.py` (tentatives), que la session 27 adaptera.
- Le test des routes protégées parcourt les routes réellement montées : toute route ajoutée plus tard y est soumise automatiquement, sans modifier ce test.
- `application.py` est aussi modifié par la session 27, qui dépend de celle-ci.

## Tests et documentation à adapter (recherche faite par le planificateur)

Recherche dans la session 01 : `serveur/tests/socle/` vérifie `GET /api/sante` sans session ; la liste blanche du test des routes protégées doit garder `/api/sante`. Aucun autre test ne fige les intergiciels.

Avant de modifier un nom, une route, un message ou un format existant, l'agent relance `git grep -n` sur tout le dépôt. S'il trouve un test ou un document qui le fige et qui n'est pas dans `fichiers_declares`, il s'arrête et le déclare dans son compte rendu au lieu de le modifier.

## Critères d'acceptation

Voir l'en-tête : ils sont numérotés et font foi. Le rapport `rapports/03-comptes-et-sessions.md` les reprend un par un, avec la preuve de chacun.

## Environnement et vérifications

`CLOUD` (tests marqués `base` et parcours vérifiés en CI (pas de Docker dans le conteneur des agents)). Tests unitaires lancés dans le conteneur des agents quand l'outil est présent ; le reste est vérifié par la CI, et le rapport dit ce qui n'a pas pu être lancé localement. Moins de 3 000 lignes modifiées, fichiers de verrouillage exclus (§ 10). Exemples et jeux d'essai : communes fictives et domaines `.example` ou `.test` uniquement.
