# Règles pour tout agent travaillant sur Sentinelle des mairies

Ce fichier est l'unique fichier de règles du dépôt. Tout agent, quel que soit l'outil ou le modèle, le lit en premier et le respecte. Le dépôt est piloté par un orchestrateur : chaque passe reçoit un ordre précis, et ce fichier en fixe le cadre commun.

## Avant de commencer

1. Synchronise la branche indiquée par l'ordre de passe.
2. Lis le fichier de session qu'on t'a confié (`sessions/NN-nom.md`, ou `sessions/NN-nom.recette.md` pour une recette). C'est ton seul périmètre. Les sections de la spécification (`spec/`) qu'il cite font foi pour le fond.
3. Lis les décisions du porteur de projet déjà prises (`decisions/`) qui concernent ta session.
4. S'il te manque une variable, un accès réseau ou une décision, arrête-toi et déclare-le dans ton compte rendu, sans rien inventer.

## Règles de travail

- **Périmètre** : ne fais que ce que décrit ta session. Le reste va dans « Suites proposées » de la pull request.
- **Langue** : documentation, messages de commit, pull requests et textes visibles en français. Identifiants de code en anglais, sauf les termes métier du projet.
- **Secrets** : jamais de valeur de secret dans le dépôt, les journaux, les pull requests ou les commentaires. Seuls les noms de variables apparaissent (`.env.example`).
- **Dépôt public** : aucun détail sensible d'infrastructure (nom d'hôte, adresse IP, configuration d'accès, faille constatée).
- **Ne rien inventer** : versions de bibliothèques, options de ligne de commande, champs d'API et conditions des fournisseurs se vérifient à la source. Ce qui n'a pas pu être vérifié est marqué `non vérifié` et listé dans la pull request et le compte rendu.
- **Tests** : tout code livré est couvert par des tests automatisés exécutés en intégration continue. On ne désactive, n'ignore ni ne supprime jamais un test pour obtenir une intégration continue verte.
- **Fichiers réservés** : le plan (`sessions/`, `ROADMAP.md`) et le journal sont tenus par l'orchestrateur. Une passe ne les modifie jamais, ni les fichiers d'une autre session.
- **Historique** : pas de réécriture d'historique ni de poussée forcée sur une branche partagée.
- **Intégration continue** : la CI du dépôt publie les rapports JUnit de tous ses tests dans un artefact nommé `junit` (par exemple `pytest --junitxml=junit/tests.xml`, puis l'action officielle `actions/upload-artifact` avec `name: junit`). L'orchestrateur compte les tests avant et après chaque passe à partir de cet artefact : sans lui, la passe est refusée (RG-08).
- **Fichiers de CI** : les identités des agents n'ont pas le droit d'écrire sous `.github/workflows/` (GitHub refuse la poussée sans la permission `workflows`). Si ta session exige de créer ou de modifier la CI, ne contourne pas le refus : déclare un besoin humain de catégorie `SECRET_OU_ACCES` qui dit quel fichier poser et pourquoi.

## Règles propres au projet

- **Règles I1 à I7** (`spec/SPECIFICATION.md`, § 2) : elles l'emportent sur tout le reste. En particulier : aucune intrusion (seulement DNS A, AAAA, NS, MX et lecture de la page d'accueil et de `robots.txt`), aucun mot « frauduleux », « pirate », « escroc » ou « arnaque » dans un texte visible, aucun envoi automatique vers l'extérieur, aucune adresse examinée visible sans connexion ni sous forme de lien cliquable, aucune donnée personnelle de titulaire, « inconnue » pour toute donnée absente, aucune Marianne ni aucun bloc-marque de l'État.
- **Données d'exemple** : communes fictives et domaines réservés (`.example`, `.test`) seulement. Jamais de cas réel, d'adresse suspecte réelle ni de liste issue d'une détection.
- **CI déjà posée** : `.github/workflows/ci.yml` exécute `ci/serveur.sh`, `ci/interface.sh` et `ci/parcours.sh` dès qu'ils existent. Chaque script écrit son propre rapport (`junit/serveur.xml`, `junit/interface.xml`, `junit/parcours.xml`) ; `junit/depot.xml` est réservé à la CI.
- **Conteneur des agents** : ni Docker, ni PostgreSQL, ni navigateur. Les tests qui demandent une base portent le marqueur pytest `base` : ils sont sautés dans le conteneur, jamais en CI. Le rapport dit ce qui n'a été vérifié qu'en CI.
- **Points d'extension** : routes (`serveur/src/sentinelle/api/routes/`), commandes (`commandes/`), modèles (`modeles/`), tâches (`travaux/taches/`), filtres, règles, étapes et avis de détection (`detection/filtres/`, `detection/regles/`, `detection/apres/`, `detection/avis/`), signaux du score (`score/signaux/`), pages (`interface/src/pages/<nom>/page.tsx`), en-tête (`interface/src/entete/`), sections de la fiche d'un cas, du tableau de bord et actions de la file, parcours (`e2e/tests/`). On ajoute un fichier ; on ne modifie pas le point d'entrée. Un test ne fige jamais la liste réelle de ces éléments.
- **Migrations** : une migration Alembic par session, appliquée par `alembic upgrade heads` (plusieurs têtes sont admises quand des sessions ont travaillé en parallèle).
- **Taille** : moins de 3 000 lignes modifiées par session, fichiers de verrouillage exclus.

## Fin de passe

- **Rapport** : écris le rapport de la passe d'après `rapports/MODELE.md` (`rapports/NN-nom.md` pour un développement ou une correction, `rapports/NN-nom.recette.md` pour une recette) et pousse-le, même si la passe est bloquée.
- **Développement et correction** : pull request préfixée par `[S-NN]`, critères d'acceptation vérifiés un par un. Ne fusionne jamais.
- **Recette** : tu n'as pas développé la session et tu ne modifies pas son code ; tu ne pousses que ton rapport. Tu rends un verdict : `VALIDÉE`, `VALIDÉE AVEC RÉSERVES` ou `REFUSÉE`.
- **Compte rendu structuré** : chaque passe se termine par un bloc JSON entre les marqueurs `<!-- orchestrateur:compte-rendu -->` et `<!-- /orchestrateur:compte-rendu -->`, dans ta réponse finale et en commentaire de la pull request. Son format exact est rappelé dans l'ordre de passe. Un bloc absent ou invalide fait échouer la passe.
