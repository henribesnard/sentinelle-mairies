# Recette — Session 04 : Modèle du domaine et contrôle d'accès par commune

Le recetteur n'a pas développé la session et ne modifie pas son code. Il vérifie chaque critère de `sessions/04-modele-du-domaine.md` sur la branche de la PR `[S-04]` et rend un verdict : `VALIDÉE`, `VALIDÉE AVEC RÉSERVES` ou `REFUSÉE`.

## Vérifications des critères

| N° | Critère | Vérification |
| --- | --- | --- |
| 1 | Une migration crée les tables des communes, des adresses officielles (avec source et date), des noms de domaine retenus, de l'historique des états, des cas, des rattachements cas-communes, des signaux et des attributions lecteur-commune (test marqué `base`) | journal CI de `tests/domaine` |
| 2 | Un cas est unique par adresse examinée et se rattache à plusieurs communes (Q2) : une contrainte d'unicité refuse un second cas pour la même adresse (test marqué `base`) | journal CI de `tests/domaine` |
| 3 | Les états d'un cas sont définis une seule fois : `nouveau`, `legitime`, `a_surveiller`, `preoccupant`, chacun avec son libellé français | `uv run pytest tests/domaine -k etats` |
| 4 | `filtrer_cas_visibles(requete, utilisateur)` ne rend à un lecteur que les cas rattachés à l'une de ses communes, et tout aux relecteurs et administrateurs (test marqué `base` avec deux communes et deux lecteurs) | journal CI de `tests/domaine` |
| 5 | `PUT /api/comptes/{id}/communes` attribue des communes à un lecteur (administrateur seulement, 403 pour les autres rôles) et journalise le changement | `uv run pytest tests/domaine -k attributions` |
| 6 | `domaine_enregistrable()` utilise une Public Suffix List embarquée et datée, sans réseau ; tests sur `www.ville-fictive.example`, `mairie-test.fr` et un sous-domaine de plateforme partagée | `uv run pytest tests/domaine -k enregistrable` |
| 7 | Les listes versionnées des plateformes d'hébergement partagées et des messageries grand public (`orange.fr`, `wanadoo.fr`…) sont lues chacune par une fonction testée | `uv run pytest tests/domaine -k listes` |
| 8 | Un test parcourt les messages et libellés du paquet `sentinelle` et refuse « frauduleux », « pirate », « escroc » et « arnaque » (I2) | `uv run pytest tests/domaine -k vocabulaire` |
| 9 | CI verte sur la PR (job `verifications`), artefact `junit` publié ; rapport `rapports/04-modele-du-domaine.md` poussé | Onglet Checks de la PR et artefact `junit` ; `git show --stat` du rapport |

## Commandes

```sh
cd serveur && uv run pytest tests/domaine -q
bash ci/serveur.sh
```

## Contrôles transverses

- [ ] Seuls les fichiers déclarés et `rapports/04-modele-du-domaine.md` sont modifiés : `git diff --name-only origin/main...HEAD`
- [ ] Aucun test désactivé, ignoré ou supprimé : `git diff origin/main...HEAD | grep -nE '^-.*(def test_|it\(|test\()|skip|xfail|\.only\('` ne rend rien d'inquiétant
- [ ] Aucune valeur de secret ni domaine réel hors `.example` et `.test` dans les jeux d'essai : `git diff origin/main...HEAD | grep -nEi 'password=|secret=|\.fr\b'` relu ligne à ligne
- [ ] Aucun mot interdit par I2 dans les textes ajoutés : `git diff origin/main...HEAD | grep -niE 'fraudul|pirate|escroc|arnaque'` ne rend rien
- [ ] Versions des dépendances ajoutées figées dans le verrou et vérifiées à la source (rapport de session)
