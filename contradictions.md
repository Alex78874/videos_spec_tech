# Contradictions et manques relevés dans la spécification

## L1

- **UC-CPT-02** : la règle métier annonce « le nombre d'essais restants est indiqué » et les exceptions prévoient des messages distincts (compte bloqué, désactivé, administrateur·ice) ; le tableau API impose un 401 identique pour tout refus, « sans que la réponse l'annonce ». Le clip montre seulement le blocage de 15 minutes après cinq erreurs.
- **UC-CPT-17** : même désaccord pour le back-office : messages « Accès réservé à l'équipe », compte bloqué et essais restants d'un côté, « réponses indiscernables » de l'autre. Le clip montre le refus d'une bénévole, sans message d'écran.
- **UC-CPT-14** : l'étape 5 dit « Aucun e-mail n'est envoyé après suppression », mais sa colonne technique dit « e-mail de confirmation (ADR 0020) ». Le clip n'envoie aucun e-mail.
- **UC-CPT-14** : le tableau API pose `deleted_at` sur le compte ; la table `users` du MLD n'a pas cette colonne, seulement `anonymized_at` et `status`. Le clip suit le MLD : il vide les données personnelles et date `anonymized_at`.
- **UC-CPT-14** : le refus « compte super administrateur·ice » n'est pas atteignable, ces comptes n'ayant pas accès à l'application (même fiche, règles métier). Le clip montre le refus pour mot de passe faux.
- **UC-CPT-06** : la postcondition « L'accès à l'application n'est jamais bloqué » contredit la règle métier « charte non acceptée à l'inscription : accès limité à la vitrine ». Le clip suit la règle métier.
- **UC-CPT-11** : le refus doit être journalisé, mais `audit_logs` n'est cité dans aucune opération API de la fiche (contrôle transversal). Le clip affiche « toutes les opérations ».
- **UC-CPT-20** : l'étape 4 inscrit le changement au journal du back-office ; les conséquences de l'opération `POST /me/password-changes` ne le mentionnent pas. Le clip montre l'inscription au journal.

## L2

- **UC-BRI-06** : la spec dit la suppression « définitive » (RG-BRI-25) et même « complète » pour une brigade sans historique ; l'API pose seulement `deleted_at`, rien ne quitte la base (ADR 0013). Le clip passe la brigade au statut « supprimée », badge « modifié ».
- **UC-BRI-06** : RG-BRI-24 range les sorties passées sous « Brigade supprimée » ; le MLD n'a pas de colonne pour ce libellé (il se calcule à la lecture). Le clip l'affiche dans la ligne de la sortie.
- **UC-BRI-03** : le retrait d'un membre par l'admin est décrit (exceptions, postconditions), mais aucune opération API ne le fait dans ce cas. Le clip montre le retrait et affiche `POST /brigades/{id}/members`.
- **UC-BRI-08** : la consultation hors ligne (dernière version datée) est prévue par la spec ; c'est une lecture, sans file d'attente. Le clip ne la montre pas.

## L3

- **UC-RAM-07** : le tableau d'API donne les droits de référent·e éphémère via `users_brigades_lead_brigade`, qui lie une personne à toute la brigade ; RG-RAM-27 les limite à ce seul ramassage. Le clip suit la RG et ne montre pas cette table.
- **UC-RAM-09** : RG-RAM-34 ouvre l'inscription aux non-membres ; l'API répond 403 à un·e non-membre. Le clip suit la RG.
- **UC-RAM-09, UC-RAM-10** : RG-RAM-37 dit que le matériel ne bloque jamais ; l'API renvoie 409 « équipement bloquant épuisé ». Le clip suit la RG.
- **UC-RAM-11** : RG-RAM-13 rend le matériel prévu modifiable jusqu'au bilan ; l'API refuse (409) dès que le ramassage est terminé, ou sous la quantité « déjà réservée ». Le clip ne montre pas ces refus.
- **UC-RAM-11** : RG-RAM-13 s'oppose aussi à l'exception de UC-RAM-03, « ramassage déjà commencé : modification impossible ». Le clip UC-RAM-03 ne montre le refus que pour la date.
- **UC-RAM-12** : RG-RAM-47 permet d'ajouter un·e membre de l'application non inscrit·e ; l'API refuse (409) une personne hors de la brigade, et la recherche `GET /users` est réservée au back-office. Le clip ne montre pas cet ajout.
- **UC-RAM-13** : le tableau d'API range le signalement dans `users_cleanups_register` ; le MLD a une table dédiée, `users_cleanups_report_absence`. Le clip montre la table dédiée.
- **UC-RAM-14** : l'étape fonctionnelle met le bilan envoyé au statut « Soumis » ; l'API et le lot 8 (UC-BKO-34) disent « À vérifier ». RG-RAM-58 ne tranche pas ; le clip montre « à vérifier », comme le lot 8.
- **UC-RAM-15** : RG-RAM-59 ne demande aucune inscription préalable ; le tableau d'API appelle `POST /cleanups/{id}/registration`, qui refuse les grands événements (409). Le clip suit la RG.
- **UC-RAM-02, UC-RAM-15** : RG-RAM-11 et RG-RAM-59 rendent les grands événements visibles sans compte ; `GET /cleanups` exige un compte. Le clip UC-RAM-02 suit la RG.
- **UC-RAM-15** : RG-RAM-60 prévoit un QR code et un code court ; le MLD n'a qu'une colonne (`qr_code_token`). Le clip montre les deux.

## L4

- **UC-MSG-06** : la règle métier (RG-MSG-14) et l'étape 2 limitent le message à 500 caractères, l'exception dit 2 000. Le clip montre 500 (RG).
- **UC-MSG-12** : la limite du texte modifié est de 2 000 caractères, alors qu'un message de brigade est limité à 500 à l'envoi (UC-MSG-06) ; modifier permettrait de dépasser la limite. Le clip ne montre pas cette limite.
- **UC-MSG-12** : la règle RG-MSG-16 autorise la suppression « à tout moment », l'exception n'autorise aucune action si la conversation est en lecture seule. Le clip suit la RG.
- **UC-MSG-10** : sans accord, la règle bloque seulement l'écriture, l'exception rend toute la Messagerie inaccessible. L'API ne refuse que l'envoi de messages. Le clip montre la messagerie fermée (étapes, exception et postcondition).
- **UC-MSG-07** : seul·e l'auteur·rice clôt le sondage selon la règle RG-MSG-25, l'API l'autorise aussi aux admins. Le clip ne montre que la clôture à la date de fin.
- **UC-MSG-07** : le nombre de réponses possibles est paramétrable, mais la table `polls` n'a pas de colonne pour le stocker. Le clip montre un choix unique.
- **UC-MSG-04** : « Conserver » un message signalé, la suspension à durée libre et l'exclusion de la messagerie n'ont pas d'opération dans le tableau API (`removal` ne fait que supprimer, avec 24 h de suspension au plus). Le clip montre la suppression et la suspension de 24 h.
- **UC-MSG-04** : un message signalé et jugé acceptable est « rétabli » ; or avant trois signalements il n'est masqué que pour la personne qui l'a signalé (UC-MSG-05). La spec ne dit pas s'il réapparaît chez elle. Non montré.
- **UC-MSG-03 / UC-MSG-05** : le chat est supprimé 48 h après le ramassage, mais le message signalé et son contexte doivent rester dans la file de modération ; `users_messages` ne garde que la copie du message, pas les 5 messages avant et après. Non montré.

## L5

- **UC-GAM-01** : les étapes font « enregistrer » le niveau et l'origine « Système » ; l'annexe dit que le niveau est déduit du compteur, jamais enregistré, et `users_badges` n'a pas de colonne d'origine (elle est dans `badges`). Le clip montre le compteur d'XP et la ligne de badge, sans niveau en base.
- **UC-GAM-01** : le barème se contredit avec l'exemple : 500 XP pour le niveau 5, puis « 0 / 200 XP ». Rien ne donne les 50 seuils. Le clip reprend l'exemple tel quel.
- **UC-GAM-01** : le déclencheur dit que l'admin attribue le badge d'événement ; les étapes ne décrivent pas cette attribution et aucune opération d'API n'est citée (renvoi à UC-BKO-26). Le clip montre l'admin qui attribue, puis le refus sans présence validée.
- **UC-GAM-01** : notification « Nouveau badge » dans les étapes, « Nouveau niveau » dans l'annexe. Le clip montre une cloche sans texte.
- **UC-GAM-02** : « par défaut, le dernier badge de niveau obtenu est équipé » ne dit pas si un nouveau badge de niveau remplace un badge choisi à la main. Le clip n'en montre rien.
- **UC-GAM-03** : la règle réserve la correction à l'admin ; l'API retire d'elle-même les 10 points quand une présence est retirée par l'organisateur·rice. Le clip ne montre pas de retrait.
- **UC-GAM-03** : l'API refuse (409) une personne non membre de la brigade, alors que toute personne bénévole peut s'inscrire (RG-RAM-34). Le clip suit la règle et ne montre pas ce refus.
- **UC-GAM-05** : la règle rend le tirage modifiable tant qu'aucun ticket n'est pris, mais ni étape ni opération d'API ne le modifie. Non montré.
- **UC-GAM-07** : le résultat doit garder le numéro du ticket gagnant ; `draws` n'a que la personne gagnante et une empreinte, pas de lien vers `draw_tickets`. Le clip montre la personne gagnante dans `draws`.

## L6

- **UC-COM-01** : le commerce doit être « rattaché à son quartier », mais le MLD autorise un commerce sans quartier et rien ne dit que faire d'une adresse hors de tous les quartiers. Le clip montre une adresse dans un quartier.
- **UC-COM-11** : l'annexe API traite le changement d'e-mail comme un « transfert de compte » ; la spec ne dit pas ce que devient l'accès de l'ancien compte. Le clip montre seulement la nouvelle invitation.
- **UC-COM-12** : les règles et postconditions exigent une trace dans l'historique du commerce, mais les étapes ne citent pas `audit_logs`, et l'API n'annonce pas de trace à la réactivation. Le clip montre la trace à la suspension.
- **UC-COM-03** : « seuls les commerces publiés » et les « règles de publication » ne sont définis nulle part ; un commerce est seulement actif ou suspendu. Le clip montre des commerces sans parler de publication.
- **UC-COM-05, UC-COM-06** : `GET /perks/{id}` répond 404 pour une offre en pause « pour un compte de l'application », sans exception pour le commerce qui la possède ; pourtant la commerçante doit l'ouvrir pour la modifier ou la réactiver. Le clip montre la réactivation.
- **UC-COM-07, UC-COM-08** : l'étape 2 dit que le système vérifie le QR code au scan, l'annexe technique dit que tout reste côté client et que le contrôle n'a lieu qu'à la validation. Le clip montre le refus au scan.
- **UC-COM-08** : le reste à payer se calcule sur le prix du produit, mais `perks` ne porte aucun prix (seul `contains` a `unit_price`) ; personne ne le saisit. Le clip invente un prix.
- **UC-COM-10** : coût unitaire manquant : la demande est bloquée (409), mais à la préparation les lots au coût « À justifier » sont exclus et le reçu est préparé sans eux. Le clip ne montre pas ce cas.
- **UC-COM-10** : l'annexe API bloque la préparation si l'éligibilité au mécénat n'est pas activée ; la spec du lot 6 n'en parle pas. Le clip ne le montre pas.
- **UC-COM-10** : après la vérification, le reçu est « À signer » dans l'annexe API et `verified` dans le contrat. Le clip écrit « vérifié ».

## L7

- **UC-CAR-00** : la carte s'ouvre « toujours » à l'échelle 1:1000, soit quelques rues, alors qu'elle doit montrer tous les quartiers. Le clip montre plusieurs quartiers, sans échelle chiffrée.
- **UC-CAR-00, UC-CAR-10** : renvois à UC-CAR-12-2 et UC-CAR-13-2, qui n'existent pas (UC-CAR-12 et UC-CAR-13).
- **UC-CAR-10** : les étapes comptent les personnes dont c'est le quartier de référence (`users`) ; l'annexe lit `users_brigades_join` (membres d'une brigade). Le clip montre `users`.
- **UC-CAR-11** : le quartier repasse au vert quand la fin du ramassage est validée (étapes), ou quand le bilan est validé (annexe, UC-RAM-14). Le clip suit les étapes : fin du ramassage.
- **UC-CAR-11** : le délai moyen D n'a pas de valeur tant qu'il n'y a pas deux ramassages. Le clip prend D = 20 jours.
- **UC-CAR-13** : le solde baisse à la sélection des produits, puis de nouveau « au scan ». L'API ne débite qu'au scan. Le clip montre le solde affiché qui baisse à la sélection, et le débit en base au scan.
- **UC-CAR-13** : les étapes du scan et du mode confiance n'ont ni table ni opération dans l'annexe. Le clip montre le scan, pas le mode confiance.
- **UC-CAR-20** : « échelle maximale 1:2000, minimale 1:≈5 » : 1:5 est pourtant le plus grossi. Le clip montre une butée, sans chiffre.
- **UC-CAR-20** : une ligne « Cas d'utilisation : Se déplacer sur la carte » s'est glissée dans la fiche du zoom.

## L8a

- **UC-BKO-02** : toute consultation de fiche doit être tracée, mais `GET /users/{id}` est annoncé « lecture seule » sans trace. Le clip montre la trace dans `audit_logs`.
- **UC-BKO-03** : le motif de désactivation reste invisible pour la personne ; pourtant, si c'est un·e commerçant·e, son commerce est suspendu et UC-COM-12 lui envoie un motif obligatoire. Le clip montre le cas d'une bénévole.
- **UC-BKO-03, UC-BKO-04** : les étapes ne citent pas toutes les tables touchées : `users_cleanups_register` manque pour UC-BKO-03, `audit_logs` pour UC-BKO-04, dont la suppression n'est donc pas journalisée. Les clips montrent les inscriptions annulées, et aucune trace pour UC-BKO-04.
- **UC-BKO-04** : l'annexe API pose `deleted_at` sur le compte, mais `users` n'a que `anonymized_at`. Le clip montre des données effacées.
- **UC-BKO-07** : les règles interdisent d'attribuer ici le rôle Commerçant·e (invitation), mais l'étape 2 propose le champ « fiche du commerce » pour ce rôle. Le clip montre seulement le rôle de référente.
- **UC-BKO-07** : « un seul rôle actif par compte », et l'annexe API de `PATCH /users/{id}` ne mentionne ni brigade, ni journal, ni notification. Le clip suit les étapes.
- **UC-BKO-08** : les quartiers limitrophes serviraient aux notifications d'UC-BKO-23, qui dit qu'aucune notification n'est envoyée. Le clip ne montre pas leur usage.
- **UC-BKO-08** : l'étape 1 affiche une carte de polygones, alors que le périmètre n'est pas dessiné en V1. Le clip montre des quartiers reliés, sans polygones.
- **UC-BKO-08, UC-BKO-18** : l'archivage d'un quartier et la désactivation d'une catégorie n'ont pas d'opération dans le cas. Les clips les montrent.
- **UC-BKO-11** : le retrait d'un·e référent·e n'a pas d'opération dans le cas. Le clip le montre.
- **UC-BKO-13** : l'étape 4 envoie l'invitation par `POST /shops/{id}/invitation` (renvoi), alors que `POST /shops` l'envoie déjà à la création. Le clip montre un envoi à la création, puis un renvoi possible.
- **UC-BKO-17** : l'annexe API cite `blocksRegistration`, absent de la spec et de `equipment`. Le clip l'ignore.
- **UC-BKO-21** : l'admin ouvre la liste par `GET /cleanups/{id}/registrations`, dont l'accès est donné à l'organisateur·rice et aux référent·es seulement. Le clip suit les étapes.
- **UC-BKO-21** : l'annexe API refuse une présence hors brigade (409), alors que tout·e bénévole peut s'inscrire (RG-RAM-34). Le clip ne montre pas ce refus.
- **UC-BKO-23** : la liste du matériel à préparer n'a ni règle de calcul ni source : un grand événement n'a pas d'inscription. Le clip invente des quantités.

## L8b

- **UC-BKO-26** : les règles permettent de modifier un badge (nom, illustration) et de l'attribuer à la main (A2), mais aucune opération ne fait l'un ni l'autre. La catégorie et la condition du formulaire n'ont pas de colonne dédiée dans `badges`. Le clip montre la création et le renommage, pas l'attribution.
- **UC-BKO-27** : les règles disent qu'une nouvelle version ne bloque pas l'accès, charte de bonne conduite comprise ; le contrat dit que celle-ci bloque la messagerie. Le clip montre « Plus tard » pour la charte générale.
- **UC-BKO-31** : rien ne dit si le nouvel e-mail vaut dès l'enregistrement ou seulement après confirmation, et `PATCH /users/{id}` ne mentionne aucune confirmation. Le clip suit les étapes : enregistrement, puis mail.
- **UC-BKO-33** : l'export CSV ou PDF n'a pas d'opération dans le cas. Le clip le montre.
- **UC-BKO-34, 35, 36, 68, 69** : l'administrateur·ice ouvre le bilan par `GET /cleanups/{id}/report`, dont l'accès est donné comme « Membre de la brigade ». Les clips suivent les étapes.
- **UC-BKO-36, UC-BKO-37** : l'admin saisit ou corrige le nombre de participant·es, mais `reports` n'a pas cette colonne et le contrat (`PUT /cleanups/{id}/report`) dit ce nombre calculé par le serveur. Les clips montrent seulement les kilos.
- **UC-BKO-38** : les retards sont dits visibles dans « Bilans à vérifier », or UC-BKO-34 n'y liste que les bilans au statut « À vérifier » ; une sortie sans bilan n'en a pas. Le clip montre une liste « Bilans en retard ».
- **UC-BKO-42, UC-BKO-43, UC-BKO-44** : le sujet et le #numéro sont demandés, mais `faq_questions` n'a ni l'un ni l'autre.
- **UC-BKO-43** : publication immédiate sans brouillon selon les règles ; le contrat crée un brouillon invisible. Le clip publie tout de suite.
- **UC-BKO-44** : une FAQ publiée ne se modifie pas selon les règles ; le contrat l'autorise, avec effet immédiat. Le clip montre le refus.
- **UC-BKO-68, UC-BKO-69** : ni règles métier, ni exceptions, ni postconditions dans la spec. Les clips suivent les étapes.

## L8c

- **UC-BKO-45** : le scénario nomme les statuts d'une FAQ « Publié » / « Dépublié », le tableau API dit « Masquée ». Le clip montre « dépublié ».
- **UC-BKO-50** : dans le scénario, le ou la commerçant·e valide et le débit a lieu à ce moment ; l'opération citée (`POST /shops/{id}/redemption`) est lancée par le ou la bénévole, crée une commande en attente et « ne débite rien ». L'opération de validation après scan manque dans le tableau API. Le clip suit le scénario.
- **UC-BKO-50 / UC-BKO-52** : l'archive est dite « en ajout seul, jamais modifiée » et une annulation « crée un nouvel état tracé », mais UC-BKO-52 passe la transaction existante au statut « Annulée ». UC-BKO-52 montre le changement de statut.
- **UC-BKO-54** : l'exception A2 garde la demande « À envoyer », statut absent des étapes (« Demandée » puis « Envoyée »). Le clip montre « à envoyer » en cas d'échec.
- **UC-BKO-64** : l'étape 1 rend bloquants les coûts non justifiés ; l'exception A2 et l'API préparent le reçu en excluant les lots concernés. Le clip montre des coûts justifiés, sans trancher.
- **UC-BKO-64** : l'étape 1 exige une convention-cadre active, sans objet pour une note demandée par un commerce (UC-COM-10). Le clip montre un don de lots.
- **UC-BKO-64** : le reçu passe « À signer » deux fois, au pré-remplissage (étape 3) et à la soumission (étape 5). Le clip le montre une fois, à la soumission.
- **UC-BKO-70, 73, 74, 75, 76** : aucune opération API ne lit, traite, publie ou classe un ticket. Les clips affichent « opération à définir ».
- **UC-BKO-70, 73, 74, 76** : le #numéro de ticket exigé à l'écran et dans les mails n'a pas de colonne dans `support_tickets`, pas plus que la date de réponse. Les clips ne montrent pas de numéro.

## L9

- **UC-FAQ-01** : la spec exclut les catégories ; l'API expose `GET /faq-categories` et le MLD impose `id_faq_categories`. Le clip suit la spec : aucune catégorie.
- **UC-FAQ-01, 02, 03, 04** : le #numéro et la date de publication n'existent pas au MLD (`faq_questions`, `support_tickets`), et `faq_questions` n'a pas de sujet. Le clip montre le #numéro et le sujet.
- **UC-FAQ-03** : aucune opération ne crée un ticket. Le clip affiche « opération à définir ».
- **UC-FAQ-03** : la longueur maximale du sujet et l'adresse de suivi restent à définir. Le clip ne les montre pas.
- **UC-FAQ-04, 05** : le brief ne liste aucune opération, et les notes techniques de leurs étapes parlent d'un autre cas (tickets). Le clip affiche `PUT /faq-questions/{id}/publication`, reprise de UC-BKO-45.
- **UC-FAQ-04** : la spec veut une publication immédiate, sans brouillon ; l'API crée la question en brouillon (`POST /faq-questions`). Le clip montre une republication.
- **UC-FAQ-05** : la spec dit « Dépublié », l'API « Masquée ». Le clip écrit « dépublié ».
