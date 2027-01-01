---
numero: "05"
titre: "Socle de l'interface et écran de connexion"
phase: "0"
depend_de: ["03"]
environnement: CLOUD
precision_environnement: "Node.js peut manquer dans le conteneur : dans ce cas, CI seule"
complexite: 2
fichiers_declares:
  - "interface/"
  - "ci/interface.sh"
criteres:
  1: "`bash ci/interface.sh` exécute `npm ci`, le lint, `tsc --noEmit`, les tests Vitest et `npm run build`, puis écrit `junit/interface.xml`"
  2: "Une page ajoutée sous `interface/src/pages/<nom>/page.tsx` apparaît dans le routage et dans le menu selon les rôles qu'elle déclare, sans modifier d'autre fichier (test)"
  3: "Un composant ajouté dans `interface/src/entete/` s'affiche dans l'en-tête sans modifier d'autre fichier (test)"
  4: "L'écran de connexion envoie identifiant et mot de passe, transmet le jeton CSRF, affiche l'erreur en texte et renvoie vers la première page du menu (tests avec API simulée)"
  5: "Les thèmes clair et sombre se commutent au clavier et le choix est mémorisé ; un test vérifie un contraste d'au moins 4,5:1 pour chaque couple texte et fond des deux thèmes"
  6: "Les composants partagés `EtatVide`, `Chargement` et `Erreur` affichent l'explication et l'action suivante (tests)"
  7: "Le pied de page affiche « Application indépendante, sans lien avec l'État », sans Marianne ni bloc-marque (I7) ; un test refuse les mots interdits de I2 dans `interface/src/`"
  8: "Les versions sont figées dans `interface/package-lock.json`, vérifiées sur le registre npm et listées dans `interface/README.md`"
  9: "CI verte sur la PR (job `verifications`), artefact `junit` publié ; rapport `rapports/05-socle-interface.md` poussé"
recette: sessions/05-socle-interface.recette.md
---

# Session 05 — Socle de l'interface et écran de connexion

## Objectif

Poser l'application React et TypeScript, son script de CI et l'écran de connexion, avec les points d'extension des pages et de l'en-tête.

## Spécification de référence

§ 7 (écrans, thèmes, 390 px, accessibilité, états vides), § 8 (React, TypeScript, npm, Node.js 24), § 10 (`ci/interface.sh`), I2, I7.

## Dépendances

Sessions fusionnées avant celle-ci : 03.

## Périmètre

- Projet Vite, React et TypeScript dans `interface/` ; ESLint, Vitest avec un rapporteur JUnit ; versions vérifiées sur npm et figées.
- Découverte des pages par `import.meta.glob('./pages/*/page.tsx')` : chaque page exporte chemin, titre, rôles et rang dans le menu.
- Cadre de l'application : en-tête (zone découverte dans `src/entete/`), menu, contenu, pied de page ; mise en page de 390 px au grand écran.
- Client d'API (cookies, jeton CSRF, erreurs 401, 403 et 429 traduites en français).
- Écran de connexion et déconnexion ; page d'accès refusé.
- Jetons de couleur des thèmes clair et sombre, sans information portée par la seule couleur.
- `ci/interface.sh` et `interface/README.md`.

## Hors périmètre

- Aucun écran métier (sessions 13 et suivantes).
- Pas de Docker ni de tests dans un navigateur (session 06).

## Points d'extension et fichiers partagés

- Points d'extension `interface/src/pages/<nom>/page.tsx` et `interface/src/entete/`. Les tests de découverte emploient des pages factices, jamais la liste réelle des pages.
- `interface/package.json` et son verrou sont aussi modifiés par la session 30 (carte), qui dépend indirectement de celle-ci.

## Tests et documentation à adapter (recherche faite par le planificateur)

Recherche dans la session 03 : les routes `POST /api/connexion` et `GET /api/session` et le nom de l'en-tête CSRF (`docs/SECURITE.md`) sont consommés, pas modifiés. Aucun test existant de l'interface.

Avant de modifier un nom, une route, un message ou un format existant, l'agent relance `git grep -n` sur tout le dépôt. S'il trouve un test ou un document qui le fige et qui n'est pas dans `fichiers_declares`, il s'arrête et le déclare dans son compte rendu au lieu de le modifier.

## Critères d'acceptation

Voir l'en-tête : ils sont numérotés et font foi. Le rapport `rapports/05-socle-interface.md` les reprend un par un, avec la preuve de chacun.

## Environnement et vérifications

`CLOUD` (Node.js peut manquer dans le conteneur : dans ce cas, CI seule). Tests unitaires lancés dans le conteneur des agents quand l'outil est présent ; le reste est vérifié par la CI, et le rapport dit ce qui n'a pas pu être lancé localement. Moins de 3 000 lignes modifiées, fichiers de verrouillage exclus (§ 10). Exemples et jeux d'essai : communes fictives et domaines `.example` ou `.test` uniquement.
