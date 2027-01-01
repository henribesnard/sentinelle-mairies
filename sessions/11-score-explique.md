---
numero: "11"
titre: "Score expliqué et réglages des poids"
phase: "1"
depend_de: ["09"]
environnement: CLOUD
precision_environnement: "tests marqués `base` et parcours vérifiés en CI (pas de Docker dans le conteneur des agents)"
complexite: 3
fichiers_declares:
  - "serveur/src/sentinelle/score/"
  - "serveur/src/sentinelle/detection/apres/score.py"
  - "serveur/src/sentinelle/travaux/taches/recalcul_score.py"
  - "serveur/src/sentinelle/api/routes/reglages_score.py"
  - "serveur/src/sentinelle/modeles/reglages.py"
  - "serveur/migrations/versions/*_score.py"
  - "serveur/tests/score/"
  - "docs/adr/0003-format-du-score.md"
  - "docs/SCORE.md"
criteres:
  1: "L'ADR `docs/adr/0003-format-du-score.md` décrit le format : somme bornée de 0 à 100 de signaux pondérés, chacun avec son poids, sa source et son explication"
  2: "Un signal ajouté dans `sentinelle/score/signaux/` entre dans le calcul sans autre modification (test avec un signal factice)"
  3: "Signaux livrés et testés un par un : degré de ressemblance, mots sensibles, création récente (moins de 90 jours, réglable), ancienneté (baisse le score), adresse autrefois officielle"
  4: "Chaque cas conserve les signaux qui ont compté, leur poids, leur source et une phrase d'explication en français, sans vocabulaire interdit (I2, test)"
  5: "`GET /api/reglages/score` est lisible par relecteur et administrateur ; `PUT` est réservé à l'administrateur et journalise l'ancienne et la nouvelle valeur (test)"
  6: "Un changement de poids recalcule les scores par une tâche et ne modifie aucune décision humaine (test marqué `base`)"
  7: "Le calcul est déterministe et n'appelle aucun service externe : une même entrée donne le même score (test)"
  8: "CI verte sur la PR (job `verifications`), artefact `junit` publié ; rapport `rapports/11-score-explique.md` poussé"
recette: sessions/11-score-explique.recette.md
---

# Session 11 — Score expliqué et réglages des poids

## Objectif

Calculer pour chaque cas un score de 0 à 100 par des règles lisibles, expliquer chaque signal et permettre à l'administrateur d'en régler les poids.

## Spécification de référence

§ 5.3, § 9 (réglage du score journalisé), § 14 (format du score), I2, I6 ; hypothèses Q7 et « livraison 1 » de la critique.

## Dépendances

Sessions fusionnées avant celle-ci : 09.

## Périmètre

- Registre des signaux (`score/signaux/`, point d'extension) : chaque signal déclare son code, son poids par défaut, sa source et sa phrase d'explication.
- Les cinq signaux tirés des fichiers ; les signaux observés arrivent en session 22.
- Étape après détection `detection/apres/score.py`.
- Poids modifiables stockés en base, valeurs par défaut dans chaque signal ; route de réglage ; tâche de recalcul.
- Aucun seuil d'entrée dans la file : tous les candidats deviennent des cas, triés par score (hypothèse, réglable plus tard si le porteur le demande).
- `docs/SCORE.md` en français simple.

## Hors périmètre

- Écran des réglages (session 17).
- Signaux observés (session 22).

## Points d'extension et fichiers partagés

- Crée le point d'extension `score/signaux/`. Les poids par défaut vivent dans chaque fichier de signal : une session qui ajoute un signal ne modifie aucun fichier commun.

## Tests et documentation à adapter (recherche faite par le planificateur)

Recherche dans la session 09 : `serveur/tests/detection/` teste les étapes après détection avec une étape factice ; l'ajout de `apres/score.py` n'y change rien. Le test des routes protégées (session 03) couvre la nouvelle route sans modification.

Avant de modifier un nom, une route, un message ou un format existant, l'agent relance `git grep -n` sur tout le dépôt. S'il trouve un test ou un document qui le fige et qui n'est pas dans `fichiers_declares`, il s'arrête et le déclare dans son compte rendu au lieu de le modifier.

## Critères d'acceptation

Voir l'en-tête : ils sont numérotés et font foi. Le rapport `rapports/11-score-explique.md` les reprend un par un, avec la preuve de chacun.

## Environnement et vérifications

`CLOUD` (tests marqués `base` et parcours vérifiés en CI (pas de Docker dans le conteneur des agents)). Tests unitaires lancés dans le conteneur des agents quand l'outil est présent ; le reste est vérifié par la CI, et le rapport dit ce qui n'a pas pu être lancé localement. Moins de 3 000 lignes modifiées, fichiers de verrouillage exclus (§ 10). Exemples et jeux d'essai : communes fictives et domaines `.example` ou `.test` uniquement.
