---
numero: "18"
titre: "Mode démonstration"
phase: "1"
depend_de: ["06", "10", "11"]
environnement: CLOUD
precision_environnement: "tests marqués `base` et parcours vérifiés en CI (pas de Docker dans le conteneur des agents)"
complexite: 2
fichiers_declares:
  - "serveur/src/sentinelle/demonstration/"
  - "serveur/src/sentinelle/commandes/demonstration.py"
  - "serveur/src/sentinelle/api/routes/instance.py"
  - "serveur/tests/demonstration/"
  - "interface/src/entete/demonstration.tsx"
  - "interface/src/entete/demonstration.test.tsx"
  - "e2e/tests/demonstration.spec.ts"
  - "docs/DEMONSTRATION.md"
criteres:
  1: "`docker compose run --rm api sentinelle demonstration` remplit la base de communes, domaines et cas fictifs (`.example`, `.test`) couvrant D2, D3, tous les états et au moins trois départements"
  2: "Relancée, la commande ne duplique rien ; sur une base qui contient des données importées réelles, elle refuse de s'exécuter sans l'option `--forcer` (tests marqués `base`)"
  3: "Une instance en démonstration affiche sur chaque page le bandeau « Données fictives de démonstration », composant de `interface/src/entete/` (test)"
  4: "Le parcours `e2e/tests/demonstration.spec.ts` lance la commande, vérifie le bandeau et une file d'examen non vide"
  5: "CI verte sur la PR (job `verifications`), artefact `junit` publié ; rapport `rapports/18-mode-demonstration.md` poussé"
recette: sessions/18-mode-demonstration.recette.md
---

# Session 18 — Mode démonstration

## Objectif

Remplir l'application de données fictives, clairement signalées, en une commande.

## Spécification de référence

§ 10 (mode démonstration), § 11 (livraison 1), I4 ; dépôt public (domaines réservés).

## Dépendances

Sessions fusionnées avant celle-ci : 06, 10, 11.

## Périmètre

- Générateur de données fictives et comptes de démonstration (mots de passe affichés à la création, jamais versionnés).
- Drapeau d'instance en démonstration lu par `GET /api/instance`.
- Bandeau dans l'en-tête ; `docs/DEMONSTRATION.md`.

## Hors périmètre

- Données D1, D4, observations et décisions : suites à ajouter par les sessions concernées si le porteur le souhaite.

## Points d'extension et fichiers partagés

- Ajoute `entete/demonstration.tsx` dans le point d'extension de l'en-tête.

## Tests et documentation à adapter (recherche faite par le planificateur)

Recherche dans les sessions 05, 06, 10 et 11 : le test de l'en-tête (session 05) utilise des composants factices et ne fige pas la liste des composants. Rien à adapter.

Avant de modifier un nom, une route, un message ou un format existant, l'agent relance `git grep -n` sur tout le dépôt. S'il trouve un test ou un document qui le fige et qui n'est pas dans `fichiers_declares`, il s'arrête et le déclare dans son compte rendu au lieu de le modifier.

## Critères d'acceptation

Voir l'en-tête : ils sont numérotés et font foi. Le rapport `rapports/18-mode-demonstration.md` les reprend un par un, avec la preuve de chacun.

## Environnement et vérifications

`CLOUD` (tests marqués `base` et parcours vérifiés en CI (pas de Docker dans le conteneur des agents)). Tests unitaires lancés dans le conteneur des agents quand l'outil est présent ; le reste est vérifié par la CI, et le rapport dit ce qui n'a pas pu être lancé localement. Moins de 3 000 lignes modifiées, fichiers de verrouillage exclus (§ 10). Exemples et jeux d'essai : communes fictives et domaines `.example` ou `.test` uniquement.
