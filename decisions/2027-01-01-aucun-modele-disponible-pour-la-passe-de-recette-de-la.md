# Décision — Aucun modèle disponible pour la passe de recette de la session 01 : que faire ?

| Champ | Valeur |
| --- | --- |
| Date | 01/01/2027 |
| Statut | Décidée par le porteur de projet |
| Catégorie | Incident technique |
| Projet | Sentinelle des mairies |
| Session | 01 — Socle du serveur et script de CI du serveur |
| Escalade | `01a2d273-f22e-7008-936d-bebbd42b629a` |
| Décidé par | humain:henribesnard |

## Contexte

Session 01 « Socle du serveur et script de CI du serveur », 1 passe(s) lancée(s), état EN_RECETTE.
Raison : aucun modèle de niveau suffisant (complexité 2) : niveau 1 par défaut, jamais évalué, pour claude-sonnet-5-5, deepseek-flash, deepseek-v4-pro, mistral-5-flash, mistral-5-nano, mistral-large-4, mistral-small-2603 ; aucun modèle distinct de ceux qui ont développé la session pour la recette (RG-02) ; des modèles du catalogue ne sont rattachés à aucun accès déclaré.
Complexité retenue : 2.
Modèles écartés :
- claude-opus-5-5 : a développé ou corrigé la session (RG-02)
- claude-sonnet-5-5 : niveau 1 < complexité 2
- deepseek-flash : niveau 1 < complexité 2
- deepseek-v4-pro : niveau 1 < complexité 2
- mistral-5-0-flash : rattaché à aucun accès déclaré du projet : budget et quota invérifiables
- mistral-5-0-nano : rattaché à aucun accès déclaré du projet : budget et quota invérifiables
- mistral-5-flash : niveau 1 < complexité 2
- mistral-5-nano : niveau 1 < complexité 2
- mistral-large-4 : niveau 1 < complexité 2
- mistral-large-4-0 par moteur_neutre : rattaché à aucun accès déclaré du projet : budget et quota invérifiables
- mistral-large-4-0 par vibe : exclu par le porteur
- mistral-small-2603 : niveau 1 < complexité 2
Une option « …, puis reprendre » se fait d'abord (écran Réglages) ; répondre relance la session aussitôt. Une session laissée bloquée se reprend depuis sa fiche.

## Question

Aucun modèle disponible pour la passe de recette de la session 01 : que faire ?

## Options envisagées

- **A.** Ajouter une clé d'API ou un abonnement (autre fournisseur de préférence) ; ou réintégrer un modèle exclu ; ou rattacher les modèles du catalogue à un accès déclaré, puis reprendre
- **B.** Accepter un modèle de niveau inférieur pour cette session : claude-sonnet-5-5, deepseek-flash, deepseek-v4-pro, mistral-5-flash, mistral-5-nano, mistral-large-4, mistral-small-2603
- **C.** Accepter un modèle de niveau inférieur pour tout le projet : révocable dans Réglages
- **D.** Laisser la session bloquée

Recommandation : Ajouter une clé d'API ou un abonnement (autre fournisseur de préférence) ; ou réintégrer un modèle exclu ; ou rattacher les modèles du catalogue à un accès déclaré, puis reprendre

## Décision

Option B : Accepter un modèle de niveau inférieur pour cette session : claude-sonnet-5-5, deepseek-flash, deepseek-v4-pro, mistral-5-flash, mistral-5-nano, mistral-large-4, mistral-small-2603

## Conséquences

Cette décision est consignée avant toute reprise (RG-11) et injectée dans le prompt des passes suivantes de la session 01 — Socle du serveur et script de CI du serveur.
