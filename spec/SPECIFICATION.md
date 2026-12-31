# Sentinelle des mairies — Spécification

Version 1.1, 31 décembre 2026.

## 1. But

Une adresse internet proche de celle d'une mairie peut servir à tromper les habitants, les agents ou les fournisseurs. Une ancienne adresse de mairie, une fois expirée, peut être reprise par n'importe qui, alors que des liens et des courriels y mènent encore.

Sentinelle des mairies repère ces adresses à partir de données publiques, explique pourquoi elles méritent un examen, les fait vérifier par une personne, puis aide la mairie à agir.

L'application est gratuite, sans API payante, et fonctionne sur un seul poste avec Docker.

## 2. Ce que l'application ne fait jamais

Ces règles l'emportent sur toutes les autres.

- **I1. Pas d'intrusion.** Aucun balayage de ports, aucune recherche de faille, aucun formulaire envoyé, aucune tentative de connexion. Seulement des données publiées, des requêtes DNS ordinaires et la lecture de la page d'accueil.
- **I2. Pas d'accusation.** L'application dit « à vérifier » ou « ressemblance », jamais « frauduleux », « pirate » ou « escroc ». Même confirmé, un cas est « jugé préoccupant par un relecteur ».
- **I3. Une personne décide.** Aucun signalement, aucun courriel vers l'extérieur ne part automatiquement. L'application prépare, une personne vérifie et envoie elle-même.
- **I4. Rien de public.** Les adresses à vérifier ne sont visibles qu'après connexion. Les statistiques publiques éventuelles ne citent aucune adresse.
- **I5. Pas de donnée personnelle inutile.** Aucun nom, courriel ou téléphone de titulaire n'est collecté, même si une source le donne.
- **I6. Rien d'inventé.** Une donnée absente s'affiche « inconnue ». Chaque information porte sa source et sa date.
- **I7. Pas d'affichage officiel.** L'application n'emploie ni la Marianne, ni le bloc-marque de l'État, et se présente comme indépendante.

## 3. Utilisateurs

| Rôle | Peut faire |
| --- | --- |
| Administrateur | Gérer les comptes, les imports, les réglages du score et la liste des adresses légitimes |
| Relecteur | Examiner les cas, décider, préparer un dossier |
| Lecteur | Consulter les cas des communes qui lui sont attribuées |

Les comptes sont créés par l'administrateur. Il n'y a pas d'inscription libre. Un lecteur ne doit jamais pouvoir lire un cas d'une autre commune, y compris en appelant l'API directement.

## 4. Données

### 4.1 Communes et présence numérique (ANCT)

- Page : <https://www.data.gouv.fr/datasets/donnees-de-la-presence-numerique-des-territoires>
- Adresse stable de description : <https://www.data.gouv.fr/api/1/datasets/donnees-de-la-presence-numerique-des-territoires/>. L'adresse du fichier change chaque jour : la lire dans cette description, ne pas l'écrire en dur.
- Licence Ouverte 2.0, mise à jour quotidienne, CSV compressé (gzip) séparé par des points-virgules, environ 2,5 Mo.
- Colonnes constatées : `type`, `siret`, `siren`, `libelle`, `population`, `code_insee`, `code_postal`, `epci_libelle`, `epci_siren`, `epci_siret`, `epci_population`, `departement_code_insee`, `departement_siret`, `region_code_insee`, `region_siret`, `adresse_messagerie`, `site_internet`, `telephone`, `rpnt`, `service_public_url`.
- Constaté le 29 décembre 2026 : 34 901 communes, dont 20 583 avec un site déclaré.

### 4.2 Noms de domaine en .fr (Afnic)

- Page : <https://www.afnic.fr/produits-services/services-associes/donnees-partagees/>
- Licence Ouverte, mise à jour mensuelle.
- Fichier A, exemple : <https://www.afnic.fr/wp-media/ftp/documentsOpenData/202611_OPENDATA_A-NomsDeDomaineEnPointFr.zip>. Le nom commence par l'année et le mois.
- CSV en UTF-8, séparé par des points-virgules. Colonnes constatées : `Nom de domaine`, `Pays BE`, `Departement BE`, `Ville BE`, `Nom BE`, `Sous domaine`, `Type du titulaire`, `Pays titulaire`, `Departement titulaire`, `Domaine IDN`, `Date de création`, `Date de retrait du WHOIS`. « BE » désigne le bureau d'enregistrement. Dates au format JJ-MM-AAAA ; la date de retrait est vide pour un nom actif.
- Constaté sur le fichier de novembre 2026 : 10 457 322 lignes, 128 Mo compressé, 726 Mo décompressé, dont 5 659 799 noms retirés.

### 4.3 Observations directes

Pour les seuls candidats retenus (§ 5) : DNS public (adresses, serveurs de noms, serveurs de messagerie) et page d'accueil (§ 9).

### 4.4 Limites à afficher à l'utilisateur

- Le fichier de l'Afnic est mensuel : une adresse créée hier n'y est pas encore. Les variantes vérifiées par DNS (§ 5.1) réduisent ce délai sans le supprimer.
- Seul le `.fr` est couvert de façon exhaustive. Pour les autres extensions, seules les variantes générées sont vérifiées.
- L'absence d'alerte n'est pas une preuve de sécurité.

### 4.5 Relevé des constats

Les chiffres et formats ci-dessus ont été relevés le 29 décembre 2026. La première session les revérifie si elle a accès au réseau, et consigne tout écart. Les conditions de réutilisation (mention de la source et de la date) sont respectées dans l'interface et la documentation.

## 5. Détection

### 5.1 Trouver les candidats

- **D1. Ressemblance.** Noms proches de l'adresse officielle : faute de frappe, lettre remplacée ou inversée, tiret ajouté ou retiré, caractère accentué ou trompeur (IDN), autre extension.
- **D2. Vocabulaire communal.** Noms composés d'un nom de commune et d'un mot tel que `mairie`, `ville`, `commune`, `services`, `urbanisme`, `etat-civil`, `amende`, `paiement`. À titre d'ordre de grandeur, 15 109 noms du fichier commencent par `mairie`, `ville` ou `commune`, dont 822 créés en 2026.
- **D3. Adresse officielle disparue.** Site déclaré par la mairie dont le nom est marqué retiré par l'Afnic. Constaté : 90 cas dans le fichier de novembre 2026.
- **D4. Ancienne adresse reprise.** Nom autrefois officiel, retiré puis enregistré de nouveau. L'application conserve l'historique des adresses officielles et des états successifs, car le fichier ne contenait qu'une ligne pour chacune des 18 212 adresses officielles retrouvées : l'historique d'un nom réenregistré n'y figure donc sans doute pas.

Pour générer les variantes, réutiliser une bibliothèque libre et maintenue comme `dnstwist` si sa licence convient ; ne pas réécrire ce qui existe.

### 5.2 Écarter les faux cas

C'est la principale difficulté du projet.

- Beaucoup de communes ont des noms identiques ou très proches. L'adresse officielle d'une commune n'est jamais une imitation d'une autre.
- Un candidat peut correspondre à plusieurs communes : toutes sont proposées, aucune n'est choisie au hasard.
- Une adresse voisine peut appartenir à la mairie elle-même, à un office de tourisme, une école, un club, un commerce. Une adresse qui redirige vers le site officiel est classée « probablement légitime ».
- Une adresse jugée légitime par un relecteur ne revient pas, sauf changement important, qui est alors expliqué.
- Les noms de commune très courts ou qui sont des mots courants (exemples : Y, Eu, Bois, Le Port) demandent des règles plus strictes.

### 5.3 Score expliqué

- Score de 0 à 100, calculé par des règles lisibles, sans modèle de langage ni boîte noire.
- Signaux possibles : degré de ressemblance, mots sensibles, création récente, messagerie active, site actif, titre de page citant la mairie, adresse autrefois officielle, redirection vers le site officiel (baisse le score), ancienneté (baisse le score).
- Chaque cas affiche les signaux qui ont compté, leur poids et leur source, en français simple.
- Les poids sont réglables par l'administrateur. Un changement est journalisé et n'efface aucune décision humaine.

## 6. Parcours

1. **Import.** L'administrateur lance ou planifie l'import. Il voit l'avancement, le résultat et les erreurs.
2. **File d'examen.** Le relecteur voit les cas triés par score, filtrables par département, commune, type, état et date.
3. **Fiche d'un cas.** Adresse officielle et adresse examinée côte à côte, différences surlignées, signaux expliqués, chronologie, observations datées. L'adresse examinée n'est jamais un lien cliquable direct ; elle s'affiche sous une forme neutralisée (`exemple[.]fr`) avec un bouton de copie.
4. **Décision.** « Légitime », « À surveiller » ou « Préoccupant », avec un motif obligatoire. Une décision se corrige ; l'historique reste.
5. **Dossier.** Pour un cas préoccupant : document PDF avec les faits, leurs dates et leurs sources, les démarches possibles et un modèle de message pour la mairie. Les démarches renvoient aux pages officielles de l'Afnic et de Cybermalveillance.gouv.fr. Le texte rappelle qu'il ne s'agit pas d'un avis juridique.
6. **Suivi.** Un cas préoccupant ou surveillé est observé de nouveau périodiquement. Un changement (site mis en ligne, messagerie activée, nom retiré) crée une notification dans l'application.
7. **Tableau de bord.** Nombre de cas par état, évolution, carte par département, dernières mises à jour des sources.

## 7. Écrans

Connexion, tableau de bord, file d'examen, fiche d'un cas, fiche d'une commune, imports, réglages, comptes, journal.

- Interface professionnelle, sobre et intuitive, en français, thèmes clair et sombre, de 390 px à grand écran.
- Accessibilité : niveau AA des WCAG, clavier complet, contrastes vérifiés, information jamais portée par la seule couleur. La carte a un équivalent en tableau.
- États vides, chargements et erreurs expliqués, avec l'action suivante.

## 8. Architecture attendue

- Serveur : Python 3.12, FastAPI, PostgreSQL. Interface : React et TypeScript. Tout se lance par Docker Compose avec une seule commande.
- Travaux longs exécutés hors des requêtes web, repris après un arrêt, sans doublon.
- Import en flux : jamais le fichier entier en mémoire. Cible sur un poste courant : import complet du fichier de l'Afnic en moins de 15 minutes et moins de 1 Go de mémoire. Un seul import à la fois ; un import interrompu ne laisse pas de données partielles visibles.
- Ne conserver que les noms utiles à la détection et leur historique, pas les 10 millions de lignes, sauf nécessité justifiée.
- Le fond de carte est embarqué, sans service externe.
- Versions des bibliothèques vérifiées à la source et figées. Dépendances Python gérées par `uv`, dépendances de l'interface par `npm`, fichiers de verrouillage versionnés. Node.js 24.
- Dossiers : `serveur/` pour l'API et les travaux de fond, `interface/` pour l'interface web, `docs/` pour la documentation.

## 9. Sécurité

L'application lit des sites potentiellement hostiles : c'est un risque central.

- Lecture limitée à la page d'accueil, en HTTP ou HTTPS sur les ports standard, sans exécuter de JavaScript ni télécharger d'autres ressources. Taille, durée et nombre de redirections plafonnés.
- Toute adresse privée, locale, de lien local ou de métadonnées est refusée, à chaque redirection, sur l'adresse réellement contactée (protection contre le DNS rebinding).
- Au plus une lecture par adresse et par jour, avec un agent utilisateur générique qui nomme l'application, et respect de `robots.txt`.
- Le contenu lu est une donnée non fiable : affiché en texte échappé, jamais en HTML. Les exports CSV neutralisent les formules.
- Seuls le titre, le code de réponse, les redirections, le certificat et une empreinte sont conservés, pas la page entière.
- Mots de passe hachés avec un algorithme reconnu, sessions sûres, protection CSRF, limitation des tentatives, politique de sécurité du contenu stricte.
- Actions importantes journalisées : import, décision, export, gestion des comptes, réglage du score.
- Archives décompressées avec une taille plafonnée. Aucun secret dans le dépôt.

## 10. Développement et essais

- **La CI et les agents doivent pouvoir travailler sans accès à Internet.** Prévoir de petits jeux d'essai synthétiques reprenant les formats réels, un DNS simulé et des sites simulés.
- **Intégration continue déjà en place.** Le porteur a posé `.github/workflows/ci.yml` avant le début ; les agents ne peuvent pas le modifier. Il fournit Python 3.12, `uv`, Node.js 24 et Docker, puis exécute ces trois scripts, chacun dès qu'il existe :

  | Script | Contenu |
  | --- | --- |
  | `ci/serveur.sh` | Format, lint, typage, tests unitaires et tests d'intégration du serveur, avec une base PostgreSQL lancée par Docker |
  | `ci/interface.sh` | Lint, typage, tests et construction de l'interface |
  | `ci/parcours.sh` | Application complète lancée par Docker Compose, parcours de bout en bout et contrôles d'accessibilité dans un navigateur |

  Les scripts se lancent avec `bash` depuis la racine du dépôt. Chacun s'arrête en erreur au premier échec et écrit ses rapports JUnit dans `junit/`, sous un nom propre à lui (`junit/serveur-….xml`). La CI les publie dans l'artefact `junit`. Un test ne s'ignore pas pour obtenir une CI verte. La première session écrit `ci/serveur.sh` ; les autres scripts arrivent avec le code qu'ils vérifient. Aucun jalon du porteur n'est à prévoir pour la CI.
- **Conteneur des agents.** Il n'a ni Docker, ni PostgreSQL, ni navigateur, et dispose de 4 Go de mémoire, fichiers installés compris. Selon l'agent, Node.js ou `uv` peuvent y manquer. Les tests unitaires s'y lancent donc sans service extérieur ; les tests qui demandent une base, un navigateur ou un outil absent sont vérifiés par la CI, et le rapport le dit. Seuls GitHub, PyPI et le registre npm sont joignables.
- **Sessions courtes.** Moins de 3 000 lignes modifiées par session, fichiers de verrouillage exclus.
- **Dépôt public :** aucun cas réel, aucune adresse suspecte réelle ni liste issue d'une détection. Les exemples emploient des communes fictives et des domaines réservés (`.example`, `.test`).
- Tests unitaires des règles de détection, tests d'intégration avec une vraie base, tests de bout en bout des parcours, contrôles d'accessibilité et de sécurité.
- Un jeu de référence d'au moins 200 cas fictifs étiquetés (homonymes, offices de tourisme, redirections, imitations) mesure les faux positifs et les oublis. Les résultats sont publiés dans la documentation, et une règle qui les dégrade est refusée.
- Un mode démonstration remplit l'application avec des données fictives, clairement signalées, en une commande.
- Un essai manuel documenté permet au porteur d'importer les vraies données sur son poste.

## 11. Livraisons

Chaque livraison doit être utilisable et testable par le porteur.

| Livraison | Contenu | Le porteur vérifie |
| --- | --- | --- |
| 1. Voir | Comptes et rôles, import des deux sources, D2 et D3, score expliqué, file d'examen, fiche d'un cas, mode démonstration | Il importe les vraies données et comprend pourquoi un cas est proposé |
| 2. Décider | D1 et D4, observations DNS et web, décisions, liste des adresses légitimes, suivi périodique, notifications | Il traite dix cas, et les cas écartés ne reviennent pas |
| 3. Agir | Dossier PDF, tableau de bord, carte, fiche de commune, exports, documentation d'exploitation | Il produit un dossier clair, prêt à être relu |

## 12. Critères d'acceptation

- Un poste avec Docker lance l'application en une commande documentée.
- Les trois scripts de `ci/` existent, sont verts et publient leurs tests.
- Les règles I1 à I7 ont chacune au moins un test automatisé, quand elles sont vérifiables par un test.
- Un import relancé deux fois donne le même résultat ; un fichier corrompu ou dont les colonnes ont changé est refusé sans abîmer les données en place.
- Deux communes homonymes avec chacune leur site officiel ne créent aucun cas l'une contre l'autre.
- Un site simulé qui redirige vers une adresse interne est refusé.
- Un lecteur d'une commune ne peut lire aucun cas d'une autre commune.
- Un non-technicien comprend une fiche de cas sans aide.

## 13. Hors périmètre

Envoi automatique de courriels ou de signalements, captures d'écran des sites, vérification officielle de l'identité d'une mairie, inscription en ligne, hébergement public, surveillance des réseaux sociaux, analyse par modèle de langage, autres collectivités que les communes.

## 14. Décisions laissées à l'équipe

L'équipe choisit et justifie : le mécanisme de travaux de fond, le format du score, la bibliothèque de carte et de PDF. Les autres points ambigus font l'objet d'une question au porteur, avec une proposition par défaut.
