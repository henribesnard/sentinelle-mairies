# Recette — Session 26 : Suivi périodique et notifications

Le recetteur n'a pas développé la session et ne modifie pas son code. Il vérifie chaque critère de `sessions/26-suivi-et-notifications.md` sur la branche de la PR `[S-26]` et rend un verdict : `VALIDÉE`, `VALIDÉE AVEC RÉSERVES` ou `REFUSÉE`.

## Vérifications des critères

| N° | Critère | Vérification |
| --- | --- | --- |
| 1 | Des tâches planifiées observent de nouveau les cas préoccupants chaque jour et les cas surveillés chaque semaine (Q7, réglables), dans la limite d'une lecture par adresse et par jour (test marqué `base`) | journal CI |
| 2 | Un site mis en ligne, une messagerie activée ou un nom retiré crée une notification qui explique le changement (un test par changement) | `uv run pytest tests/suivi -k changements` |
| 3 | Les relecteurs et administrateurs sont notifiés, ainsi que les lecteurs des communes rattachées au cas ; le lecteur d'une autre commune ne reçoit rien (Q10, test marqué `base`) | journal CI |
| 4 | `GET /api/notifications` liste les notifications de l'utilisateur et `POST /api/notifications/{id}/lue` les marque lues pour lui seul (test) | `uv run pytest tests/suivi -k lecture` |
| 5 | Le nombre de notifications non lues s'affiche dans l'en-tête (composant de `interface/src/entete/`) et la page `notifications` les liste (tests) | `cd interface && npx vitest run notifications` |
| 6 | Aucun module du serveur n'importe `smtplib` ni n'envoie de message vers l'extérieur (I3, test) | `uv run pytest tests/suivi -k aucun_envoi` |
| 7 | CI verte sur la PR (job `verifications`), artefact `junit` publié ; rapport `rapports/26-suivi-et-notifications.md` poussé | Onglet Checks de la PR et artefact `junit` ; `git show --stat` du rapport |

## Commandes

```sh
cd serveur && uv run pytest tests/suivi -q
bash ci/parcours.sh
```

## Contrôles transverses

- [ ] Seuls les fichiers déclarés et `rapports/26-suivi-et-notifications.md` sont modifiés : `git diff --name-only origin/main...HEAD`
- [ ] Aucun test désactivé, ignoré ou supprimé : `git diff origin/main...HEAD | grep -nE '^-.*(def test_|it\(|test\()|skip|xfail|\.only\('` ne rend rien d'inquiétant
- [ ] Aucune valeur de secret ni domaine réel hors `.example` et `.test` dans les jeux d'essai : `git diff origin/main...HEAD | grep -nEi 'password=|secret=|\.fr\b'` relu ligne à ligne
- [ ] Aucun mot interdit par I2 dans les textes ajoutés : `git diff origin/main...HEAD | grep -niE 'fraudul|pirate|escroc|arnaque'` ne rend rien
- [ ] Versions des dépendances ajoutées figées dans le verrou et vérifiées à la source (rapport de session)
