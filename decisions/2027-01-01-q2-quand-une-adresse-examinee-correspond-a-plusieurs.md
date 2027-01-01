# Décision — Q2 — Quand une adresse examinée correspond à plusieurs communes (§ 5.2), un cas est-il une adresse ou un couple adresse et commune ? La réponse fixe le modèle de données, la portée d'une décision et le contrôle d'accès des lecteurs (§ 3). C'est difficile à défaire après la livraison 1.

| Champ | Valeur |
| --- | --- |
| Date | 01/01/2027 |
| Statut | Décidée par le porteur de projet |
| Catégorie | Décision produit |
| Projet | Sentinelle des mairies |
| Session | projet entier |
| Escalade | `01a2d192-9e50-7008-bc66-7109d080756c` |
| Décidé par | humain:henribesnard |

## Contexte

Question bloquante du planificateur sur la spécification.

## Question

Q2 — Quand une adresse examinée correspond à plusieurs communes (§ 5.2), un cas est-il une adresse ou un couple adresse et commune ? La réponse fixe le modèle de données, la portée d'une décision et le contrôle d'accès des lecteurs (§ 3). C'est difficile à défaire après la livraison 1.

## Options envisagées

- **A.** Un cas par adresse, rattaché à toutes les communes possibles, avec une seule décision. Chaque lecteur d'une de ces communes le voit, avec la liste des communes rattachées. Une adresse jugée légitime l'est pour toutes.
- **B.** Un cas par couple adresse et commune, avec une décision par commune. Un lecteur ne voit que le couple de sa commune et jamais le nom des autres. Il y a plus de cas à relire, et une adresse peut être légitime pour une commune et préoccupante pour une autre.
- **C.** Un cas par adresse, avec une seule décision. Le lecteur d'une commune le voit, mais la liste des autres communes rattachées lui est masquée.

Recommandation : Un cas par adresse, rattaché à toutes les communes possibles, avec une seule décision. Chaque lecteur d'une de ces communes le voit, avec la liste des communes rattachées. Une adresse jugée légitime l'est pour toutes.

## Décision

Option A : Un cas par adresse, rattaché à toutes les communes possibles, avec une seule décision. Chaque lecteur d'une de ces communes le voit, avec la liste des communes rattachées. Une adresse jugée légitime l'est pour toutes.

## Conséquences

Cette décision est consignée avant toute reprise (RG-11) et injectée dans le prompt des passes suivantes du projet.
