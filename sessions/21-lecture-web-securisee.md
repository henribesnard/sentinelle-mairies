---
numero: "21"
titre: "Lecture web sécurisée de la page d'accueil"
phase: "2"
depend_de: ["20"]
environnement: CLOUD
precision_environnement: "sites simulés, aucun accès réseau ; tests marqués `base` et parcours vérifiés en CI (pas de Docker dans le conteneur des agents)"
complexite: 3
fichiers_declares:
  - "serveur/src/sentinelle/observations/web.py"
  - "serveur/src/sentinelle/observations/adresses_interdites.py"
  - "serveur/src/sentinelle/modeles/observations_web.py"
  - "serveur/src/sentinelle/travaux/taches/observation_web.py"
  - "serveur/migrations/versions/*_observations_web.py"
  - "serveur/tests/observations_web/"
  - "docs/OBSERVATIONS.md"
  - "docs/SECURITE-LECTURE-WEB.md"
criteres:
  1: "Seules la page d'accueil et `/robots.txt` sont lues, en HTTP ou HTTPS sur les ports 80 et 443, par la méthode GET, sans JavaScript, formulaire ni autre ressource (I1, tests)"
  2: "Une adresse privée, locale, de lien local ou de métadonnées (`169.254.169.254`, `127.0.0.1`, `::1`, `10.0.0.0/8`, `fd00::/8`…) est refusée à chaque redirection sur l'adresse IP réellement contactée ; un test simule un DNS rebinding et un autre une redirection vers une adresse interne (§ 12)"
  3: "Plafonds de 1 Mo, 10 secondes au total et 5 redirections (Q11, configurables), chacun vérifié par un site simulé"
  4: "Au plus une lecture par adresse et par jour ; un `robots.txt` qui interdit la page empêche la lecture ; l'agent utilisateur vaut `SentinelleDesMairies/<version> (+https://github.com/henribesnard/sentinelle-mairies)` (tests)"
  5: "Seuls le titre, le code de réponse, les redirections, le certificat (émetteur, dates, validité) et une empreinte SHA-256 sont conservés, jamais la page ; un certificat invalide est consigné comme signal (tests)"
  6: "CI verte sur la PR (job `verifications`), artefact `junit` publié ; rapport `rapports/21-lecture-web-securisee.md` poussé"
recette: sessions/21-lecture-web-securisee.recette.md
---

# Session 21 — Lecture web sécurisée de la page d'accueil

## Objectif

Lire la page d'accueil de sites potentiellement hostiles sans jamais exposer le poste ni le réseau interne.

## Spécification de référence

§ 9 (risque central), § 4.3, I1, § 12 (redirection interne refusée) ; hypothèses Q11 et « lecture web » de la critique.

## Dépendances

Sessions fusionnées avant celle-ci : 20.

## Périmètre

- Client HTTP avec résolution maîtrisée : l'adresse IP résolue est vérifiée puis la connexion se fait vers cette IP (SNI et en-tête Host conservés), à chaque saut de redirection.
- Liste des plages interdites (IPv4 et IPv6, dont IPv4 mappée en IPv6).
- Plafonds, quota journalier, `robots.txt`, agent utilisateur.
- Extraction du titre (texte brut, longueur bornée), empreinte, certificat.
- Tâche d'observation web ; `docs/SECURITE-LECTURE-WEB.md`.

## Hors périmètre

- Affichage des observations et signaux (session 22).

## Points d'extension et fichiers partagés

- `docs/OBSERVATIONS.md` est partagé avec la session 20 dont celle-ci dépend : ajout d'une section.

## Tests et documentation à adapter (recherche faite par le planificateur)

Recherche dans la session 20 : `tests/observations_dns/` ne touche pas à la lecture web ; `modeles/observations.py` est réutilisé sans modification (la table propre au web vit dans `observations_web.py`).

Avant de modifier un nom, une route, un message ou un format existant, l'agent relance `git grep -n` sur tout le dépôt. S'il trouve un test ou un document qui le fige et qui n'est pas dans `fichiers_declares`, il s'arrête et le déclare dans son compte rendu au lieu de le modifier.

## Critères d'acceptation

Voir l'en-tête : ils sont numérotés et font foi. Le rapport `rapports/21-lecture-web-securisee.md` les reprend un par un, avec la preuve de chacun.

## Environnement et vérifications

`CLOUD` (sites simulés, aucun accès réseau ; tests marqués `base` et parcours vérifiés en CI (pas de Docker dans le conteneur des agents)). Tests unitaires lancés dans le conteneur des agents quand l'outil est présent ; le reste est vérifié par la CI, et le rapport dit ce qui n'a pas pu être lancé localement. Moins de 3 000 lignes modifiées, fichiers de verrouillage exclus (§ 10). Exemples et jeux d'essai : communes fictives et domaines `.example` ou `.test` uniquement.
