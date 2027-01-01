# Recette — Session 05 : Socle de l'interface et écran de connexion

Le recetteur n'a pas développé la session et ne modifie pas son code. Il vérifie chaque critère de `sessions/05-socle-interface.md` sur la branche de la PR `[S-05]` et rend un verdict : `VALIDÉE`, `VALIDÉE AVEC RÉSERVES` ou `REFUSÉE`.

## Vérifications des critères

| N° | Critère | Vérification |
| --- | --- | --- |
| 1 | `bash ci/interface.sh` exécute `npm ci`, le lint, `tsc --noEmit`, les tests Vitest et `npm run build`, puis écrit `junit/interface.xml` | `bash ci/interface.sh && ls junit/interface.xml` |
| 2 | Une page ajoutée sous `interface/src/pages/<nom>/page.tsx` apparaît dans le routage et dans le menu selon les rôles qu'elle déclare, sans modifier d'autre fichier (test) | `cd interface && npx vitest run decouverte` |
| 3 | Un composant ajouté dans `interface/src/entete/` s'affiche dans l'en-tête sans modifier d'autre fichier (test) | `cd interface && npx vitest run entete` |
| 4 | L'écran de connexion envoie identifiant et mot de passe, transmet le jeton CSRF, affiche l'erreur en texte et renvoie vers la première page du menu (tests avec API simulée) | `cd interface && npx vitest run connexion` |
| 5 | Les thèmes clair et sombre se commutent au clavier et le choix est mémorisé ; un test vérifie un contraste d'au moins 4,5:1 pour chaque couple texte et fond des deux thèmes | `cd interface && npx vitest run theme` |
| 6 | Les composants partagés `EtatVide`, `Chargement` et `Erreur` affichent l'explication et l'action suivante (tests) | `cd interface && npx vitest run etats` |
| 7 | Le pied de page affiche « Application indépendante, sans lien avec l'État », sans Marianne ni bloc-marque (I7) ; un test refuse les mots interdits de I2 dans `interface/src/` | `cd interface && npx vitest run invariants` |
| 8 | Les versions sont figées dans `interface/package-lock.json`, vérifiées sur le registre npm et listées dans `interface/README.md` | `npm ci` sans modification du verrou |
| 9 | CI verte sur la PR (job `verifications`), artefact `junit` publié ; rapport `rapports/05-socle-interface.md` poussé | Onglet Checks de la PR et artefact `junit` ; `git show --stat` du rapport |

## Commandes

```sh
bash ci/interface.sh
cd interface && npm run dev   # vérifier la connexion contre l'API lancée localement
```

## Contrôles transverses

- [ ] Seuls les fichiers déclarés et `rapports/05-socle-interface.md` sont modifiés : `git diff --name-only origin/main...HEAD`
- [ ] Aucun test désactivé, ignoré ou supprimé : `git diff origin/main...HEAD | grep -nE '^-.*(def test_|it\(|test\()|skip|xfail|\.only\('` ne rend rien d'inquiétant
- [ ] Aucune valeur de secret ni domaine réel hors `.example` et `.test` dans les jeux d'essai : `git diff origin/main...HEAD | grep -nEi 'password=|secret=|\.fr\b'` relu ligne à ligne
- [ ] Aucun mot interdit par I2 dans les textes ajoutés : `git diff origin/main...HEAD | grep -niE 'fraudul|pirate|escroc|arnaque'` ne rend rien
- [ ] Versions des dépendances ajoutées figées dans le verrou et vérifiées à la source (rapport de session)

## Recette humaine du porteur

- [ ] Le porteur navigue au clavier seul sur l'écran de connexion, dans les deux thèmes, à 390 px de large.
