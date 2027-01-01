# Recette — Session 06 : Lancement par Docker Compose et parcours de bout en bout

Le recetteur n'a pas développé la session et ne modifie pas son code. Il vérifie chaque critère de `sessions/06-lancement-docker-et-parcours.md` sur la branche de la PR `[S-06]` et rend un verdict : `VALIDÉE`, `VALIDÉE AVEC RÉSERVES` ou `REFUSÉE`.

## Vérifications des critères

| N° | Critère | Vérification |
| --- | --- | --- |
| 1 | `docker compose up -d` lance la base, l'API, le travailleur et l'interface ; le port publié écoute sur `127.0.0.1` par défaut (Q1) ; la commande est documentée dans `README.md` | `docker compose up -d && docker compose ps` ; `grep 127.0.0.1 compose.yaml` |
| 2 | `scripts/initialiser-env.sh` génère un `.env` avec un mot de passe de base et une clé de session aléatoires, sans écraser un `.env` existant ; `.env.example` ne contient que des noms de variables | `bash scripts/initialiser-env.sh && git status --short` (aucun `.env` suivi) |
| 3 | `bash ci/parcours.sh` construit et lance l'application par Docker Compose, exécute Playwright avec les contrôles axe-core, écrit `junit/parcours.xml` et arrête les conteneurs même en cas d'échec | journal CI ; `parcours.xml` présent dans l'artefact `junit` |
| 4 | Le parcours `e2e/tests/connexion.spec.ts` crée un administrateur par `docker compose run`, se connecte puis se déconnecte, sans aucune violation axe de niveau A ou AA | journal CI de Playwright |
| 5 | Un fichier ajouté dans `e2e/tests/` est exécuté par `ci/parcours.sh` sans autre modification, et l'outil commun `e2e/outils/accessibilite.ts` est réutilisable | lecture de la configuration Playwright ; journal CI |
| 6 | La durée de `ci/parcours.sh` en CI est relevée dans le rapport et les trois scripts tiennent dans les 45 minutes du job | durée des étapes dans le journal CI |
| 7 | CI verte sur la PR (job `verifications`), artefact `junit` publié ; rapport `rapports/06-lancement-docker-et-parcours.md` poussé | Onglet Checks de la PR et artefact `junit` ; `git show --stat` du rapport |

## Commandes

```sh
bash scripts/initialiser-env.sh && docker compose up -d --build
docker compose run --rm api sentinelle creer-admin
bash ci/parcours.sh
```

## Contrôles transverses

- [ ] Seuls les fichiers déclarés et `rapports/06-lancement-docker-et-parcours.md` sont modifiés : `git diff --name-only origin/main...HEAD`
- [ ] Aucun test désactivé, ignoré ou supprimé : `git diff origin/main...HEAD | grep -nE '^-.*(def test_|it\(|test\()|skip|xfail|\.only\('` ne rend rien d'inquiétant
- [ ] Aucune valeur de secret ni domaine réel hors `.example` et `.test` dans les jeux d'essai : `git diff origin/main...HEAD | grep -nEi 'password=|secret=|\.fr\b'` relu ligne à ligne
- [ ] Aucun mot interdit par I2 dans les textes ajoutés : `git diff origin/main...HEAD | grep -niE 'fraudul|pirate|escroc|arnaque'` ne rend rien
- [ ] Versions des dépendances ajoutées figées dans le verrou et vérifiées à la source (rapport de session)
