---
numero: "08"
titre: "Import des noms de domaine en .fr (Afnic) en flux"
phase: "1"
depend_de: ["02", "04"]
environnement: CLOUD
precision_environnement: "aucun accès à afnic.fr : réponses HTTP simulées ; tests marqués `base` et parcours vérifiés en CI (pas de Docker dans le conteneur des agents)"
complexite: 3
fichiers_declares:
  - "serveur/src/sentinelle/imports/afnic.py"
  - "serveur/src/sentinelle/imports/archives.py"
  - "serveur/src/sentinelle/detection/__init__.py"
  - "serveur/src/sentinelle/detection/filtres/__init__.py"
  - "serveur/src/sentinelle/travaux/taches/import_afnic.py"
  - "serveur/src/sentinelle/commandes/importer_afnic.py"
  - "serveur/migrations/versions/*_import_afnic.py"
  - "serveur/tests/imports_afnic/"
  - "serveur/tests/donnees/afnic/"
  - "docs/IMPORTS.md"
criteres:
  1: "Le nom du fichier est calculé depuis l'année et le mois (`AAAAMM_OPENDATA_A-NomsDeDomaineEnPointFr.zip`), avec repli sur le mois précédent (tests avec réponses HTTP simulées)"
  2: "Le ZIP est lu en flux sans extraction complète ; une taille décompressée au-delà de 2 Go ou un rapport de compression au-delà de 20 arrête et refuse l'import (Q11, valeurs configurables, test)"
  3: "Un en-tête différent des 12 colonnes du § 4.2, un ZIP corrompu ou une date hors format JJ-MM-AAAA fait refuser le fichier sans toucher aux données visibles (test marqué `base`)"
  4: "Seuls le nom, le type du titulaire, le domaine IDN, les dates de création et de retrait et le bureau d'enregistrement sont conservés ; aucune colonne de localisation du titulaire n'est écrite en base (I5, test)"
  5: "Sont conservés les adresses officielles et les noms acceptés par un filtre de `sentinelle/detection/filtres/` ; un filtre ajouté dans ce dossier est pris en compte sans modifier l'import (test)"
  6: "Chaque import enregistre l'état de chaque nom conservé (actif ou retiré, dates) dans l'historique, et deux imports identiques ne dupliquent rien (test marqué `base`)"
  7: "Un test génère 1 million de lignes synthétiques au format Afnic et vérifie un traitement en flux sous 300 Mo de mémoire maximale ; le débit mesuré et son extrapolation à 10 millions de lignes sont consignés dans `docs/IMPORTS.md`"
  8: "L'import est une tâche du groupe `import`, journalisée, lançable sur un fichier local par `sentinelle importer-afnic --fichier CHEMIN`"
  9: "CI verte sur la PR (job `verifications`), artefact `junit` publié ; rapport `rapports/08-import-afnic.md` poussé"
recette: sessions/08-import-afnic.recette.md
---

# Session 08 — Import des noms de domaine en .fr (Afnic) en flux

## Objectif

Lire le fichier mensuel de l'Afnic (plus de 10 millions de lignes) en flux et ne garder que les noms utiles à la détection, avec leur historique d'états.

## Spécification de référence

§ 4.2, § 4.5, § 5.1 (D3, D4, historique), § 8 (flux, 15 min, 1 Go, ne pas garder les 10 millions de lignes), § 9 (archives plafonnées), § 12, I5 ; hypothèses Q11, « I5 », « performance » de la critique.

## Dépendances

Sessions fusionnées avant celle-ci : 02, 04.

## Périmètre

- Lecture du ZIP membre par membre avec `zipfile` et décodage UTF-8 ligne à ligne ; comptage des octets décompressés ; refus au dépassement.
- Contrôle d'en-tête, des dates et de l'encodage ; tables de travail et bascule transactionnelle (outils de la session 07).
- Registre des filtres de noms (`detection/filtres/`, point d'extension) : chaque filtre reçoit un nom et dit s'il faut le garder. Les adresses officielles connues sont toujours gardées.
- Historique des états par nom conservé : présent, actif ou retiré, date de création, date de retrait, mois du fichier.
- Test de performance sur fichier synthétique généré à la volée (jamais versionné).
- Tâche, commande, journalisation ; section Afnic de `docs/IMPORTS.md`.

## Hors périmètre

- Filtres D2 et D1 (sessions 10 et 19).
- Mesure sur les vraies données (essai manuel, jalon H01).

## Points d'extension et fichiers partagés

- Crée les points d'extension `sentinelle/detection/` et `sentinelle/detection/filtres/`.
- `docs/IMPORTS.md` est partagé avec la session 07 : les deux sessions ne tournent pas ensemble ; celle-ci ajoute une section sans réécrire celle de l'ANCT.

## Tests et documentation à adapter (recherche faite par le planificateur)

Recherche dans les sessions 02, 04 et 07 : `serveur/tests/imports_anct/` ne teste que l'import ANCT ; `imports/commun.py` est réutilisé sans modification. Si un défaut de `commun.py` bloque, la session s'arrête et le signale plutôt que de modifier un fichier non déclaré.

Avant de modifier un nom, une route, un message ou un format existant, l'agent relance `git grep -n` sur tout le dépôt. S'il trouve un test ou un document qui le fige et qui n'est pas dans `fichiers_declares`, il s'arrête et le déclare dans son compte rendu au lieu de le modifier.

## Critères d'acceptation

Voir l'en-tête : ils sont numérotés et font foi. Le rapport `rapports/08-import-afnic.md` les reprend un par un, avec la preuve de chacun.

## Environnement et vérifications

`CLOUD` (aucun accès à afnic.fr : réponses HTTP simulées ; tests marqués `base` et parcours vérifiés en CI (pas de Docker dans le conteneur des agents)). Tests unitaires lancés dans le conteneur des agents quand l'outil est présent ; le reste est vérifié par la CI, et le rapport dit ce qui n'a pas pu être lancé localement. Moins de 3 000 lignes modifiées, fichiers de verrouillage exclus (§ 10). Exemples et jeux d'essai : communes fictives et domaines `.example` ou `.test` uniquement.
