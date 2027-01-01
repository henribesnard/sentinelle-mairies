---
numero: "20"
titre: "Observations DNS"
phase: "2"
depend_de: ["19"]
environnement: CLOUD
precision_environnement: "DNS simulé, aucun accès réseau ; tests marqués `base` et parcours vérifiés en CI (pas de Docker dans le conteneur des agents)"
complexite: 2
fichiers_declares:
  - "serveur/pyproject.toml"
  - "serveur/uv.lock"
  - "serveur/src/sentinelle/observations/__init__.py"
  - "serveur/src/sentinelle/observations/dns.py"
  - "serveur/src/sentinelle/modeles/observations.py"
  - "serveur/src/sentinelle/travaux/taches/observation_dns.py"
  - "serveur/migrations/versions/*_observations.py"
  - "serveur/tests/observations_dns/"
  - "docs/OBSERVATIONS.md"
criteres:
  1: "Seules des requêtes A, AAAA, NS et MX partent, par le résolveur système ; un test refuse tout autre type et aucun code n'ouvre de connexion SMTP (I1)"
  2: "Le débit est plafonné à 20 requêtes par seconde et un budget mensuel réglable par l'administrateur borne le total (Q3, test avec horloge simulée)"
  3: "Chaque observation est datée, sourcée et conservée ; « messagerie active » veut dire qu'un enregistrement MX est présent (test)"
  4: "Une variante hors `.fr` qui résout devient un candidat D1 ; les variantes `.fr` absentes du dernier fichier Afnic sont aussi vérifiées (test)"
  5: "Tous les tests emploient un DNS simulé et passent sans accès réseau"
  6: "CI verte sur la PR (job `verifications`), artefact `junit` publié ; rapport `rapports/20-observations-dns.md` poussé"
recette: sessions/20-observations-dns.recette.md
---

# Session 20 — Observations DNS

## Objectif

Observer par DNS les candidats retenus et les variantes hors `.fr`, dans un budget borné.

## Spécification de référence

§ 4.3, § 4.4, § 5.1, I1 ; hypothèses Q3 et « observations DNS » de la critique.

## Dépendances

Sessions fusionnées avant celle-ci : 19.

## Périmètre

- Client DNS (bibliothèque libre, version vérifiée), avec limiteur de débit et budget.
- Modèle des observations (DNS et web), partagé avec la session 21.
- Tâche d'observation, planifiée une fois par mois pour le lot de variantes (Q3).
- `docs/OBSERVATIONS.md`.

## Hors périmètre

- Lecture web (session 21), signaux observés (session 22), suivi (session 26).

## Points d'extension et fichiers partagés

- `modeles/observations.py` et sa migration sont créés ici ; la session 21 ajoute sa propre table dans son fichier de modèle si besoin.
- `docs/OBSERVATIONS.md` est aussi complété par la session 21 (pas en même temps).

## Tests et documentation à adapter (recherche faite par le planificateur)

Recherche dans la session 19 : `tests/detection_d1/` teste la sélection des variantes sans DNS. Rien à adapter.

Avant de modifier un nom, une route, un message ou un format existant, l'agent relance `git grep -n` sur tout le dépôt. S'il trouve un test ou un document qui le fige et qui n'est pas dans `fichiers_declares`, il s'arrête et le déclare dans son compte rendu au lieu de le modifier.

## Critères d'acceptation

Voir l'en-tête : ils sont numérotés et font foi. Le rapport `rapports/20-observations-dns.md` les reprend un par un, avec la preuve de chacun.

## Environnement et vérifications

`CLOUD` (DNS simulé, aucun accès réseau ; tests marqués `base` et parcours vérifiés en CI (pas de Docker dans le conteneur des agents)). Tests unitaires lancés dans le conteneur des agents quand l'outil est présent ; le reste est vérifié par la CI, et le rapport dit ce qui n'a pas pu être lancé localement. Moins de 3 000 lignes modifiées, fichiers de verrouillage exclus (§ 10). Exemples et jeux d'essai : communes fictives et domaines `.example` ou `.test` uniquement.
