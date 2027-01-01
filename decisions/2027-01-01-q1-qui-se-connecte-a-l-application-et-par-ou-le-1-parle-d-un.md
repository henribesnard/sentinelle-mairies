# Décision — Q1 — Qui se connecte à l'application et par où ? Le § 1 parle d'un seul poste, le § 13 exclut l'hébergement public, mais le § 3 prévoit des lecteurs rattachés à des communes. La réponse fixe l'exposition réseau, donc HTTPS, l'attribut `Secure` des cookies, l'adresse d'écoute et la documentation d'exploitation.

| Champ | Valeur |
| --- | --- |
| Date | 01/01/2027 |
| Statut | Décidée par le porteur de projet |
| Catégorie | Décision produit |
| Projet | Sentinelle des mairies |
| Session | projet entier |
| Escalade | `01a2d192-9b3d-7007-9cc3-209b46fb611c` |
| Décidé par | humain:henribesnard |

## Contexte

Question bloquante du planificateur sur la spécification.

## Question

Q1 — Qui se connecte à l'application et par où ? Le § 1 parle d'un seul poste, le § 13 exclut l'hébergement public, mais le § 3 prévoit des lecteurs rattachés à des communes. La réponse fixe l'exposition réseau, donc HTTPS, l'attribut `Secure` des cookies, l'adresse d'écoute et la documentation d'exploitation.

## Options envisagées

- **A.** Poste local seulement : écoute sur 127.0.0.1, tous les utilisateurs passent par ce poste ; pas de HTTPS à fournir. Les rôles restent, mais les lecteurs des mairies n'ont pas d'accès à distance.
- **B.** Réseau local ou intranet : écoute sur 127.0.0.1 par défaut. L'exposition se fait derrière un proxy HTTPS géré par le porteur, documentée et testée (cookies `Secure`, en-têtes de proxy) mais non fournie. Une session de durcissement réseau est ajoutée.
- **C.** Accès à distance fourni : le Docker Compose inclut un proxy HTTPS avec certificat (Caddy ou équivalent). Cela ajoute une session et des risques d'exposition, et frôle le § 13 (« hébergement public » hors périmètre).

Recommandation : Réseau local ou intranet : écoute sur 127.0.0.1 par défaut. L'exposition se fait derrière un proxy HTTPS géré par le porteur, documentée et testée (cookies `Secure`, en-têtes de proxy) mais non fournie. Une session de durcissement réseau est ajoutée.

## Décision

Option B : Réseau local ou intranet : écoute sur 127.0.0.1 par défaut. L'exposition se fait derrière un proxy HTTPS géré par le porteur, documentée et testée (cookies `Secure`, en-têtes de proxy) mais non fournie. Une session de durcissement réseau est ajoutée.

## Conséquences

Cette décision est consignée avant toute reprise (RG-11) et injectée dans le prompt des passes suivantes du projet.
