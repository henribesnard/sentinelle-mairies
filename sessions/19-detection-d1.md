---
numero: "19"
titre: "Détection D1 : ressemblance et variantes"
phase: "2"
depend_de: ["12"]
environnement: CLOUD
precision_environnement: "tests marqués `base` et parcours vérifiés en CI (pas de Docker dans le conteneur des agents)"
complexite: 3
fichiers_declares:
  - "serveur/pyproject.toml"
  - "serveur/uv.lock"
  - "serveur/src/sentinelle/variantes/"
  - "serveur/src/sentinelle/detection/regles/d1_ressemblance.py"
  - "serveur/src/sentinelle/detection/filtres/d1_variantes.py"
  - "serveur/tests/detection_d1/"
  - "docs/DETECTION-D1.md"
  - "serveur/tests/reference/cas.csv"
  - "serveur/tests/reference/metriques.json"
  - "docs/QUALITE.md"
criteres:
  1: "`generate_variants(domaine)` enveloppe `dnstwist` à une version figée (Q4) ; si cette version ne s'installe pas sous Python 3.12, la session s'arrête et le déclare avec une bibliothèque libre de remplacement"
  2: "Les variantes couvrent faute de frappe, lettre remplacée ou inversée, tiret ajouté ou retiré, homoglyphe IDN et autre extension (`.com`, `.net`, `.org`, `.eu`, `.info`), avec un test par famille"
  3: "Les variantes `.fr` sont confrontées localement aux noms de l'Afnic par un filtre de `detection/filtres/`, sans aucune requête DNS (test)"
  4: "La règle D1 crée un cas avec son degré de ressemblance ; l'adresse officielle d'une autre commune ne devient jamais un cas (test)"
  5: "La liste des variantes hors `.fr` à vérifier par DNS compte au plus 50 variantes par adresse officielle et par extension, les plus proches d'abord, nombre réglable (Q3, test)"
  6: "Le jeu de référence gagne au moins 40 cas D1 fictifs ; `metriques.json` est mis à jour et la variation justifiée dans `docs/QUALITE.md`"
  7: "CI verte sur la PR (job `verifications`), artefact `junit` publié ; rapport `rapports/19-detection-d1.md` poussé"
recette: sessions/19-detection-d1.recette.md
---

# Session 19 — Détection D1 : ressemblance et variantes

## Objectif

Repérer les noms qui imitent une adresse officielle par faute de frappe, caractère trompeur ou autre extension, en réutilisant une bibliothèque existante.

## Spécification de référence

§ 5.1 D1 (et phrase sur `dnstwist`), § 5.2, § 4.4 ; hypothèses Q3 et Q4.

## Dépendances

Sessions fusionnées avant celle-ci : 12.

## Périmètre

- Interface interne `generate_variants` dans `sentinelle/variantes/`, seule à importer `dnstwist` (remplaçable sans toucher au reste) ; licence Apache-2.0 notée dans `docs/DETECTION-D1.md`.
- Filtre d'import D1 : ensemble des variantes `.fr` de toutes les adresses officielles, calculé avant l'import et tenu en mémoire de façon compacte (mesure de mémoire consignée).
- Règle D1 : degré de ressemblance (distance d'édition, homoglyphes), rattachement à la commune imitée.
- Sélection bornée des variantes hors `.fr` pour la session 20.
- Mise à jour du jeu de référence.

## Hors périmètre

- Aucune requête DNS (session 20).

## Points d'extension et fichiers partagés

- Ajoute des fichiers dans `regles/` et `filtres/`.
- Partage voulu avec les sessions 22 et 23 : `cas.csv`, `metriques.json`, `docs/QUALITE.md` (une seule base de mesure) ; ces sessions ne tournent pas en même temps.

## Tests et documentation à adapter (recherche faite par le planificateur)

Recherche dans la session 12 : `serveur/tests/reference/test_*.py` lit `metriques.json`, qui fige les métriques ; ce fichier et `cas.csv` sont déclarés. Dans la session 10, `tests/detection_d2/` compte les cas D2 seulement : l'ajout de cas D1 n'y change rien. Si le filtre D1 change le test de performance de la session 08 (`tests/imports_afnic/`), la session le signale au lieu de le modifier.

Avant de modifier un nom, une route, un message ou un format existant, l'agent relance `git grep -n` sur tout le dépôt. S'il trouve un test ou un document qui le fige et qui n'est pas dans `fichiers_declares`, il s'arrête et le déclare dans son compte rendu au lieu de le modifier.

## Critères d'acceptation

Voir l'en-tête : ils sont numérotés et font foi. Le rapport `rapports/19-detection-d1.md` les reprend un par un, avec la preuve de chacun.

## Environnement et vérifications

`CLOUD` (tests marqués `base` et parcours vérifiés en CI (pas de Docker dans le conteneur des agents)). Tests unitaires lancés dans le conteneur des agents quand l'outil est présent ; le reste est vérifié par la CI, et le rapport dit ce qui n'a pas pu être lancé localement. Moins de 3 000 lignes modifiées, fichiers de verrouillage exclus (§ 10). Exemples et jeux d'essai : communes fictives et domaines `.example` ou `.test` uniquement.
