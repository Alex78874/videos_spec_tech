## UC-BKO-01
Nom: Rechercher et filtrer les membres
Acteur concerné: Administrateur·ice
Préconditions: L'administrateur·ice est authentifié·e et a accès au Back-Office.
Déclencheur: L'administrateur·ice ouvre la page « Membres ».
Règles métier: • La liste est paginée par 20 (à tester). ; • La recherche porte sur le nom et l'e-mail. ; • Les filtres disponibles sont brigade, statut, rôle et « sans brigade » ; ils se cumulent. ; • Le filtre « sans brigade » affiche la date d'inscription. ; • La consultation et la modification d'un compte sont décrites dans UC-BKO-02.
Exceptions / cas alternatifs: A1, aucun résultat : le système affiche « Aucun·e membre ne correspond » et l'administrateur·ice modifie ses critères (retour à l'étape 2).
Postconditions: • La liste filtrée est affichée. ; • Si un·e membre a été sélectionné·e, sa fiche est ouverte.
ÉTAPES
L'administrateur·ice ouvre la page « Membres » → Le système affiche la liste des membres avec leur statut de compte et des indicateurs [Liste affichée par pages de 20] tables: users ; users_brigades_join ; brigades op: GET /users ; listUsers
L'administrateur·ice saisit une recherche et/ou des filtres → Le système filtre la liste selon la recherche (nom, e-mail) et les filtres brigade, statut, rôle et « sans brigade » [Les filtres se cumulent] tables: — op: — (côté serveur, dans listUsers) : la recherche et les filtr
Le système affiche les membres trouvé·es → Le système affiche les membres, avec leur date d'inscription si le filtre « sans brigade » est actif [] tables: — op: — (côté serveur, calculé à la lecture) : la date d'inscripti
L'administrateur·ice sélectionne un·e membre → Le système ouvre la fiche du ou de la membre (UC-BKO-02) [] tables: users ; users_brigades_join ; brigades op: GET /users/{id} ; getUser
API
- GET /users | accès: Bearer ; Back-office | erreurs: 403 compte de l'application : l'e-mail n'est visible que des administrateur·ices | conséquences: — lecture seule
- GET /users/{id} | accès: Bearer ; Back-office | erreurs: 403 compte de l'application : l'e-mail n'est visible que des administrateur·ices ; 404 compte supprimé | conséquences: — lecture seule

## UC-BKO-02
Nom: Consulter et modifier la fiche d'un·e membre
Acteur concerné: Administrateur·ice
Préconditions: L'administrateur·ice est authentifié·e et a accès au Back-Office.
Déclencheur: L'administrateur·ice ouvre la fiche d'un·e membre depuis la liste (UC-BKO-01).
Règles métier: • Les consentements sont en lecture seule : seul·e le ou la membre peut donner ou retirer son accord. ; • Toute consultation de fiche est tracée à l'ouverture (qui, quand). ; • La durée de conservation de la trace est à définir avec l'association. ; • Champs modifiables : prénom, nom, e-mail. Les brigades se gèrent dans L2 (UC-BRI-03), le rôle dans UC-BKO-07. ; • Toute modification est journalisée (auteur·ice, date, champs, valeurs avant et après) ; aucun mot de passe n'est journalisé. ; • Aucun numéro de téléphone n'est collecté (AO 4.3).
Exceptions / cas alternatifs: A1, tentative de modification d'un consentement : le système refuse et rappelle que seul·e le ou la membre peut donner ou retirer son accord. ; A2, e-mail déjà utilisé : refus. ; A3, champ obligatoire vide : refus. ; A4, fiche modifiée entre-temps par un·e autre administrateur·ice : rechargement et message.
Postconditions: • La fiche a été consultée et la consultation est tracée. ; • Les modifications éventuelles sont enregistrées et journalisées.
ÉTAPES
L'administrateur·ice ouvre la fiche depuis la liste → Le système affiche le statut du compte, le profil (nom, e-mail, brigades, rôle) et l'historique des modifications, et trace la consultation (qui, quand) [Toute consultation est tracée à l'ouverture] tables: users ; users_brigades_join ; users_brigades_lead_brigade op: GET /users/{id} ; getUser
L'administrateur·ice consulte « Déclarations et consentements » → Le système affiche la déclaration de majorité et chaque consentement (texte, version, valeur, date, canal) [Lecture seule] tables: consents ; legal_document_versions ; users op: GET /users/{id} ; getUser
L'administrateur·ice consulte la progression → Le système affiche le niveau, les XP et les badges du ou de la membre [] tables: users ; levels ; users_badges ; badges op: GET /users/{id} ; getUser
L'administrateur·ice clique sur « Modifier » et change les champs autorisés → Le système contrôle les champs : champs obligatoires, e-mail non déjà utilisé [Champs modifiables : prénom, nom, e-mail] tables: — op: — (côté client) : contrôle de forme avant l'envoi ; updateUs
L'administrateur·ice enregistre → Le système enregistre les nouvelles valeurs et les journalise : auteur·ice, date, champs modifiés, valeurs avant et après [Aucun mot de passe n'est journalisé] tables: users ; audit_logs op: PATCH /users/{id} ; updateUser
API
- GET /users/{id} | accès: Bearer ; Back-office | erreurs: 403 compte de l'application : l'e-mail n'est visible que des administrateur·ices ; 404 compte supprimé | conséquences: — lecture seule
- GET /users/{id} | accès: Bearer ; Back-office | erreurs: 403 compte de l'application : l'e-mail n'est visible que des administrateur·ices ; 404 compte supprimé | conséquences: — lecture seule
- GET /users/{id} | accès: Bearer ; Back-office | erreurs: 403 compte de l'application : l'e-mail n'est visible que des administrateur·ices ; 404 compte supprimé | conséquences: — lecture seule
- PATCH /users/{id} | accès: Bearer ; La personne elle-même, ou un compte du back-office | erreurs: 403 modifier le profil d'autrui depuis l'application ; 403 champ role envoyé par un membre ; 400 PATCH vide | conséquences: Profil modifié

## UC-BKO-03
Nom: Désactiver / réactiver un compte
Acteur concerné: Administrateur·ice
Préconditions: L'administrateur·ice est authentifié·e et a accès au Back-Office. Le compte du ou de la membre existe.
Déclencheur: L'administrateur·ice clique sur « Désactiver » dans la fiche d'un·e membre.
Règles métier: • Désactivation, et non suppression : les bilans et l'historique restent rattachés au compte. Terme retenu : « Désactivé » (et non « Suspendu »). ; • Un compte désactivé ne peut plus se connecter ; la désactivation ferme toutes ses sessions. ; • Effets : inscriptions aux ramassages à venir annulées (L3) ; adhésions aux brigades conservées pour une éventuelle réactivation (L2) ; référent·e : si la brigade n'a plus de référent·e actif·ve, elle apparaît « sans référent·e » dans le suivi (UC-BRI-10, L2) ; commerçant·e : le commerce est suspendu (UC-COM-12, L6). ; • Le compte du ou de la super administrateur·ice ne peut pas être désactivé. ; • Réactivation : le compte repasse actif, l'action est journalisée et la personne est informée par e-mail ; les inscriptions annulées ne sont pas restaurées.
Exceptions / cas alternatifs: A1, compte du ou de la super administrateur·ice : refus. ; A2, compte déjà désactivé : seule l'action « Réactiver le compte » est proposée.
Postconditions: • Le compte est désactivé (ou réactivé), ses sessions sont fermées. ; • L'action est journalisée et la personne est informée par e-mail.
ÉTAPES
L'administrateur·ice ouvre la fiche du ou de la membre (UC-BKO-02) → Le système affiche la fiche et l'action « Désactiver » [] tables: users op: GET /users/{id} ; getUser
L'administrateur·ice clique sur « Désactiver » → Le système demande une confirmation et un motif [Motif obligatoire] tables: — op: — (côté client) : la confirmation et le motif se saisissent 
L'administrateur·ice saisit le motif et confirme → Le système vérifie que le compte n'est pas celui du ou de la super administrateur·ice [Compte super administrateur·ice : refus] tables: — op: — (côté serveur, dans deactivateUser) : le compte du ou de l
Le système désactive le compte → Le système passe le compte au statut « Désactivé » et ferme toutes ses sessions [Données et historique conservés] tables: users ; devices op: POST /users/{id}/deactivation ; deactivateUser
Le système journalise et informe → Le système enregistre l'action et envoie un e-mail d'information au ou à la membre [Motif consigné dans le journal, non visible du ou de la membre] tables: — op: — (côté serveur, dans deactivateUser) : journal (audit_logs)
Pour réactiver, l'administrateur·ice clique sur « Réactiver le compte » → Le système repasse le compte au statut actif, journalise l'action et informe la personne par e-mail [Inscriptions annulées non restaurées] tables: users ; audit_logs op: POST /users/{id}/reactivation ; reactivateUser
API
- GET /users/{id} | accès: Bearer ; Back-office | erreurs: 403 compte de l'application : l'e-mail n'est visible que des administrateur·ices ; 404 compte supprimé | conséquences: — lecture seule
- POST /users/{id}/deactivation | accès: Bearer ; Back-office | erreurs: 403 compte du·de la super administrateur·ice ; 409 compte déjà désactivé | conséquences: Connexion empêchée et toutes les sessions du compte fermées ; Inscriptions aux ramassages à venir annulées ; Adhésions aux brigades CONSERVÉES, pour une éventuelle réactivation ; Si c'était un·e commerçant·e, son commerce est suspendu ; E-mail d'information à la personne, sans le motif ; Motif consigné au journal
- POST /users/{id}/reactivation | accès: Bearer ; Back-office | erreurs: 409 compte déjà actif | conséquences: Le compte peut à nouveau se connecter ; Les adhésions aux brigades sont retrouvées ; LES INSCRIPTIONS ANNULÉES NE SONT PAS RESTAURÉES ; E-mail d'information ; Action journalisée

## UC-BKO-04
Nom: Supprimer un compte
Acteur concerné: Administrateur·ice
Préconditions: L'administrateur·ice est authentifié·e et a accès au Back-Office. Le compte du ou de la membre existe. La personne a demandé par écrit la suppression de son compte.
Déclencheur: La personne demande à l'association la suppression de son compte (e-mail ou courrier), au titre du droit à l'effacement (RGPD).
Règles métier: • L'administrateur·ice ne supprime un compte qu'à la demande écrite de la personne (droit à l'effacement, RGPD) ; dans les autres cas, il ou elle désactive le compte (UC-BKO-03). La personne peut aussi supprimer son compte elle-même (UC-CPT-14, L1). ; • Seul·e le ou la super administrateur·ice peut supprimer un compte administrateur·ice (UC-BKO-32) ; le compte super administrateur·ice ne se supprime pas. ; • La suppression demande de retaper l'e-mail du ou de la membre. ; • Les effets sont ceux de UC-CPT-14 (L1) : données personnelles effacées, bilans et participations anonymisés et gardés dans les totaux, désinscription des sorties à venir. La base légale et la durée de conservation sont celles de UC-CPT-14.
Exceptions / cas alternatifs: A1, compte administrateur·ice : le système refuse et indique que seul·e le ou la super administrateur·ice peut le supprimer. ; A2, non confirmé : rien n'est supprimé. ; A3, dernier·ère référent·e d'une brigade : la brigade reste Active et apparaît « sans référent·e » dans le suivi des brigades (UC-BRI-10, L2).
Postconditions: • Le compte est supprimé et ses données d'activité sont anonymisées. ; • La personne n'est plus inscrite aux sorties à venir. ; • La personne a reçu un e-mail de confirmation.
ÉTAPES
L'administrateur·ice clique sur « Supprimer » → Le système vérifie que le compte n'est pas un compte administrateur·ice [Un compte administrateur·ice ne se supprime pas ici] tables: — op: — (côté serveur, dans deleteUser) : un compte administrateur
Le système affiche les conséquences → Le système affiche les conséquences et demande de retaper l'e-mail du ou de la membre [] tables: — op: — (côté client) : les conséquences sont affichées et l'e-mai
L'administrateur·ice confirme → Le système supprime le compte, désinscrit la personne des sorties à venir et anonymise les bilans et participations [Les données restent dans les totaux] tables: users ; users_cleanups_register ; reports op: POST /users/{id}/deletion ; deleteUser
Le système informe la personne → Le système envoie un e-mail de confirmation de suppression [] tables: — op: — (côté serveur, dans deleteUser) : e-mail de confirmation p
API
- POST /users/{id}/deletion | accès: Bearer ; Back-office, à la demande écrite de la personne | erreurs: 400 emailConfirmation qui ne reprend pas exactement l'adresse du compte ; 403 compte administrateur·ice : seul·e le ou la super administrateur·ice en supprime, par une autre opération | conséquences: Mêmes effets que deleteMyAccount : deleted_at posé, données personnelles effacées, bilans et participations anonymisés et conservés dans les totaux, désinscription des sorties à venir ; E-mail de confirmation à la personne ; Si c'était le·la dernier·ère référent·e d'une brigade, elle reste Active et apparaît « sans référent·e »

## UC-BKO-05
Nom: Renvoyer l'e-mail de vérification (sans objet)
Acteur concerné: Administrateur·ice
Préconditions: Sans objet.
Déclencheur: Sans objet.
Règles métier: • Sans objet : selon UC-CPT-01 (L1), le compte n'est créé qu'après la saisie du code de vérification ; il n'existe donc pas de compte non vérifié à relancer. ; • Le renvoi du code est fait par l'utilisateur·ice pendant son inscription (UC-CPT-01 : 5 envois maximum par heure, 30 s d'écart).
Exceptions / cas alternatifs: Voir UC-CPT-01 (L1).
Postconditions: • Voir UC-CPT-01 (L1).
ÉTAPES
L'administrateur·ice recherche la personne dans « Membres » → Le système n'affiche aucun compte : une inscription non terminée ne crée pas de compte (UC-CPT-01, L1) [] tables: users op: GET /users ; listUsers
L'administrateur·ice invite la personne à reprendre son inscription → Le système n'a rien à renvoyer depuis le back-office [Sans objet en back-office] tables: — op: — (hors système) : rien à renvoyer depuis le back-office, un
La personne demande un nouveau code depuis l'écran d'inscription → Le système envoie un nouveau code valable 15 minutes (UC-CPT-01, L1) [5 envois maximum par heure, 30 s d'écart] tables: verification_tokens op: POST /registrations ; startRegistration
API
- GET /users | accès: Bearer ; Back-office | erreurs: 403 compte de l'application : l'e-mail n'est visible que des administrateur·ices | conséquences: — lecture seule
- POST /registrations | accès: Public | erreurs: 409 adresse déjà rattachée à un compte, avec de quoi orienter vers la connexion et « Mot de passe oublié » ; 429 moins de 30 secondes entre deux envois, ou plus de 5 par heure | conséquences: AUCUN COMPTE N'EST CRÉÉ : la saisie est retenue le temps de l'inscription et effacée au bout de 24 h si elle n'aboutit pas ; Code à 6 chiffres envoyé à l'adresse, à usage unique et valable 15 minutes

## UC-BKO-06
Nom: Exporter la liste des membres (CSV)
Acteur concerné: Administrateur·ice
Préconditions: L'administrateur·ice est authentifié·e et a accès au Back-Office.
Déclencheur: L'administrateur·ice clique sur « Exporter (CSV) ».
Règles métier: • L'export reprend les membres filtré·es. ; • Le téléphone n'est pas exporté. ; • Le fichier est encodé en UTF-8, séparateur point-virgule (comme UC-BKO-28). ; • Le fichier contient des données personnelles : son lieu de stockage et sa durée de conservation sont à définir avec l'association (RGPD). ; • Tout export est tracé (qui, quand).
Exceptions / cas alternatifs: A1, liste vide : le système affiche « Rien à exporter ».
Postconditions: • Le fichier CSV est téléchargé. ; • L'export est tracé.
ÉTAPES
L'administrateur·ice applique les filtres voulus → Le système affiche la liste filtrée [] tables: users ; brigades ; users_brigades_join op: GET /users ; listUsers
L'administrateur·ice clique sur « Exporter (CSV) » → Le système génère le fichier CSV (nom, prénom, e-mail, brigade, rôle, statut) [Téléphone exclu ; UTF-8, point-virgule] tables: data_export_requests ; users ; audit_logs op: POST /users/exports ; requestUserExport
Le système trace l'export → Le système enregistre qui a exporté et quand [Tout export est tracé] tables: — op: — (côté serveur, dans requestUserExport) : qui exporte et qu
L'administrateur·ice télécharge le fichier → Le système lance le téléchargement [] tables: — op: — (côté client) : le fichier arrive par URL signée, il ne tr
API
- GET /users | accès: Bearer ; Back-office | erreurs: 403 compte de l'application : l'e-mail n'est visible que des administrateur·ices | conséquences: — lecture seule
- POST /users/exports | accès: Bearer ; Back-office | erreurs: 403 compte de l'application | conséquences: Export CSV des membres filtré·es demandé : nom, prénom, e-mail, brigade, rôle, statut ; TOUT EXPORT EST TRACÉ (qui, quand) ; Travail de fond : la réponse est 202 et porte l'avancement ; Fichier mis à disposition par URL signée, à usage unique et valable 24 h — il ne traverse jamais l'API (ADR 0016)

## UC-BKO-07
Nom: Attribuer / retirer un rôle
Acteur concerné: Administrateur·ice
Préconditions: L'administrateur·ice est authentifié·e et a accès au Back-Office.
Déclencheur: L'administrateur·ice ouvre la section « Rôle » de la fiche d'un·e membre.
Règles métier: • Rôles : Super administrateur·ice, Administrateur·ice, Référent·e, Bénévole, Commerçant·e (AO 4.3). Un seul rôle actif par compte. ; • Un·e référent·e est rattaché·e à une ou plusieurs brigades (L2). Un·e commerçant·e est rattaché·e à la fiche de son commerce (L6). ; • Le rôle Administrateur·ice est géré par le ou la super administrateur·ice (UC-BKO-29 à UC-BKO-32). Le rôle Commerçant·e s'obtient par invitation (UC-COM-01, L6). ; • Une personne devient référent·e sur sa demande, acceptée par un·e administrateur·ice (AO 4.1) ; depuis la fiche d'une brigade : UC-BKO-11. ; • Chaque changement est journalisé (auteur·ice, date, ancien et nouveau rôle) ; le journal n'est pas modifiable. ; • Le changement est effectif immédiatement (contrôle à chaque requête, UC-CPT-11, L1). ; • Aucun numéro de téléphone n'est demandé.
Exceptions / cas alternatifs: A1, rôle Administrateur·ice : le système renvoie vers le ou la super administrateur·ice. ; A2, rôle Commerçant·e : le système renvoie vers l'invitation d'un commerce (UC-COM-01, L6). ; A3, référent·e sans brigade : refus avec message. ; A4, rôle identique à l'actuel : aucune modification. ; A5, retrait du rôle de référent·e : si la brigade n'a plus de référent·e, elle reste Active et apparaît « sans référent·e » dans le suivi (RG-BRI-16, L2). ; A6, retrait du rôle de commerçant·e : le commerce est suspendu (UC-COM-12, L6) jusqu'au rattachement d'un autre compte. ; A7, échec de la notification : le changement reste enregistré et l'échec est journalisé.
Postconditions: • Le nouveau rôle est effectif immédiatement. ; • Le changement est journalisé et la personne est notifiée.
ÉTAPES
L'administrateur·ice ouvre la section « Rôle » de la fiche du ou de la membre → Le système affiche le rôle actuel (Bénévole, Référent·e, Commerçant·e, Administrateur·ice) [] tables: users ; users_brigades_lead_brigade ; shops op: GET /users/{id} ; getUser
L'administrateur·ice choisit le rôle à attribuer ou à retirer → Le système propose les champs liés au rôle choisi : brigade(s) pour un·e référent·e, fiche du commerce pour un·e commerçant·e [Administrateur·ice : super administrateur·ice ; Commerçant·e : invitation (UC-COM-01, L6)] tables: — op: — (côté client) : les champs dépendent du rôle choisi — brig
L'administrateur·ice confirme → Le système vérifie le rattachement requis [Référent·e sans brigade : refus] tables: — op: — (côté serveur, dans updateUser) : le rattachement requis p
Le système enregistre le changement → Le système met à jour le rôle et journalise l'auteur·ice, la date, l'ancien et le nouveau rôle [Journal non modifiable] tables: users ; users_brigades_lead_brigade ; audit_logs op: PATCH /users/{id} ; updateUser
Le système notifie la personne → Le système envoie une notification avec le nouveau rôle [Échec de notification : le changement reste enregistré] tables: — op: — (côté serveur) : notification interne par la file (ADR 001
API
- GET /users/{id} | accès: Bearer ; Back-office | erreurs: 403 compte de l'application : l'e-mail n'est visible que des administrateur·ices ; 404 compte supprimé | conséquences: — lecture seule
- PATCH /users/{id} | accès: Bearer ; La personne elle-même, ou un compte du back-office | erreurs: 403 modifier le profil d'autrui depuis l'application ; 403 champ role envoyé par un membre ; 400 PATCH vide | conséquences: Profil modifié

## UC-BKO-08
Nom: Créer / modifier un quartier
Acteur concerné: Administrateur·ice
Préconditions: L'administrateur·ice est authentifié·e et a accès au Back-Office.
Déclencheur: L'administrateur·ice ouvre « Quartiers & Demandes » › Quartiers.
Règles métier: • Le nom du quartier est obligatoire et unique. ; • Un quartier a au plus une brigade verte non fermée ; un quartier peut ne pas avoir de brigade (RG-BRI-14, L2). ; • En V1, le périmètre n'est pas dessiné : l'administrateur·ice indique les quartiers limitrophes à la main. ; • Le dessin du périmètre sur la carte et le calcul automatique des quartiers limitrophes sont prévus en V2. ; • Les quartiers limitrophes servent aux notifications des sorties (UC-BKO-23). ; • Un quartier déjà utilisé s'archive, il ne se supprime pas.
Exceptions / cas alternatifs: A1, nom vide ou déjà utilisé : le système affiche l'erreur et n'enregistre pas. ; A2, archivage : l'administrateur·ice clique sur « Archiver » ; le quartier n'est plus proposé mais reste dans l'historique et les totaux.
Postconditions: • Le quartier est enregistré (ou archivé). ; • Les quartiers limitrophes sont à jour.
ÉTAPES
L'administrateur·ice ouvre « Quartiers & Demandes » › Quartiers → Le système affiche la carte (polygones par statut) et le tableau des quartiers [] tables: districts ; districts_districts op: GET /districts ; listDistricts
L'administrateur·ice sélectionne un quartier ou clique sur « Nouveau quartier » → Le système ouvre la fiche du quartier [] tables: districts ; districts_districts op: GET /districts/{id} ; getDistrict
L'administrateur·ice saisit le nom et l'arrondissement → Le système vérifie que le nom est renseigné et unique [Dessin du périmètre en V2] tables: — op: — (côté client) : contrôle de forme avant l'envoi ; createDi
L'administrateur·ice indique les quartiers limitrophes → Le système affiche les quartiers sélectionnés [Saisie manuelle en V1, calcul automatique en V2] tables: — op: — (côté client) : les limitrophes se choisissent dans l'écra
L'administrateur·ice enregistre → Le système enregistre le quartier et ses quartiers limitrophes [] tables: districts ; districts_districts op: POST /districts ; createDistrict ; PUT /districts/{id} ; upd
API
- GET /districts | accès: Bearer ; Tout compte authentifié | erreurs: — | conséquences: — lecture seule
- GET /districts/{id} | accès: Bearer ; Tout compte authentifié | erreurs: 404 quartier inconnu | conséquences: — lecture seule
- POST /districts | accès: Bearer ; Back-office | erreurs: 409 nom en doublon | conséquences: Quartier créé avec son arrondissement et ses limitrophes, qui servent aux notifications des sorties
- PUT /districts/{id} | accès: Bearer ; Back-office | erreurs: 409 nom en doublon | conséquences: Nom, arrondissement et liste des limitrophes remplacés

## UC-BKO-11
Nom: Ajouter / retirer un·e référent·e
Acteur concerné: Administrateur·ice
Préconditions: L'administrateur·ice est authentifié·e et a accès au Back-Office.
Déclencheur: L'administrateur·ice ouvre « Référent·es & membres » d'une brigade.
Règles métier: • Le rôle est attribué ou retiré selon UC-BKO-07 ; cette UC en décrit l'accès depuis la fiche d'une brigade. ; • Les membres de la brigade sont proposé·es en premier ; les autres membres restent accessibles. ; • Un·e référent·e peut animer plusieurs brigades (L2) : le·la nommer dans une nouvelle brigade ne lui retire pas les autres. ; • Aucun numéro de téléphone n'est demandé. ; • Le retrait du ou de la dernier·ère référent·e ne change pas le statut de la brigade : elle reste Active et apparaît « sans référent·e » dans le suivi (RG-BRI-16, UC-BRI-10, L2).
Exceptions / cas alternatifs: A1, retrait : l'administrateur·ice clique sur « Retirer » et confirme ; le système retire le rôle Référent·e pour cette brigade et notifie la personne. S'il s'agit du ou de la dernier·ère référent·e, une alerte s'affiche. ; A2, compte désactivé : la personne ne peut pas être nommée référent·e.
Postconditions: • Le ou la membre est référent·e de la brigade (ou n'est plus référent·e après retrait). ; • La personne a été notifiée.
ÉTAPES
L'administrateur·ice ouvre « Référent·es & membres » de la brigade → Le système affiche les référent·es et les membres [] tables: users_brigades_join ; users ; users_brigades_lead_brigade op: GET /brigades/{id}/members ; listBrigadeMembers
L'administrateur·ice clique sur « Ajouter un·e référent·e » et recherche un·e membre → Le système affiche deux sections : « Membres de la brigade » (ouverte) et « Autres membres » (repliée) [] tables: users ; users_brigades_join op: GET /users ; listUsers
L'administrateur·ice sélectionne un·e membre et confirme → Le système vérifie que le compte du ou de la membre est actif [Compte désactivé : refus] tables: — op: — (côté serveur, dans addBrigadeLeader) : un compte qui n'es
Le système attribue le rôle → Le système attribue le rôle Référent·e (UC-BKO-07), rattache la personne à la brigade et la notifie [Un·e référent·e peut animer plusieurs brigades (L2)] tables: users_brigades_lead_brigade ; users_brigades_join ; brigades ; districts ; audit_logs op: POST /brigades/{id}/leaders ; addBrigadeLeader
API
- GET /brigades/{id}/members | accès: Bearer ; Référent·e de cette brigade, ou back-office | erreurs: 403 membre ordinaire : la fiche de brigade lui donne le nombre, pas la liste nominative | conséquences: — lecture seule
- GET /users | accès: Bearer ; Back-office | erreurs: 403 compte de l'application : l'e-mail n'est visible que des administrateur·ices | conséquences: — lecture seule
- POST /brigades/{id}/leaders | accès: Bearer ; Back-office | erreurs: 409 compte désactivé ; 409 déjà référent·e de cette brigade | conséquences: Rôle de référent·e attribué POUR CETTE BRIGADE ; Rattachement à la brigade si la personne n'en était pas membre ; La personne est notifiée

## UC-BKO-13
Nom: Inviter un commerce partenaire
Acteur concerné: Administrateur·ice
Préconditions: L'administrateur·ice est authentifié·e et a accès au Back-Office.
Déclencheur: L'administrateur·ice clique sur « Inviter un commerce ».
Règles métier: • La création d'un commerce et son invitation sont décrites dans UC-COM-01 (L6), qui fait foi. ; • Propre au back-office : le lien d'invitation est valable 7 jours ; l'administrateur·ice peut le renvoyer.
Exceptions / cas alternatifs: Voir UC-COM-01 (L6).
Postconditions: • Voir UC-COM-01 (L6).
ÉTAPES
L'administrateur·ice ouvre « Commerces » et clique sur « Inviter un commerce » → Le système affiche le formulaire de création du commerce [UC-COM-01 (L6)] tables: — op: — (côté client) : le formulaire se remplit dans l'écran
L'administrateur·ice renseigne les informations et l'adresse du commerce → Le système vérifie les champs requis et que l'e-mail n'est pas déjà utilisé [E-mail déjà utilisé : « Compte existant »] tables: — op: — (côté client) : contrôle de forme avant l'envoi ; createSh
L'administrateur·ice valide → Le système géolocalise l'adresse et rattache le commerce au quartier de son adresse [Un seul quartier par commerce] tables: shops ; districts ; users op: POST /shops ; createShop
Le système envoie l'invitation → Le système envoie au commerce un lien d'invitation et actualise la liste des commerces [Lien valable 7 jours] tables: shops ; verification_tokens op: POST /shops/{id}/invitation ; resendShopInvitation
API
- POST /shops | accès: Bearer ; Back-office — 403 pour un compte de l'application | erreurs: 400 adresse introuvable à la géolocalisation ; 409 adresse e-mail déjà rattachée à un autre commerce | conséquences: Commerce créé Actif, quartier de rattachement calculé depuis l'adresse ; Invitation envoyée par e-mail au·à la commerçant·e pour créer son compte
- POST /shops/{id}/invitation | accès: Bearer ; Back-office | erreurs: 409 invitation déjà acceptée : le compte existe | conséquences: Nouvelle invitation envoyée par e-mail, avec un nouveau lien valable 7 jours — l'ancien ne se prolonge pas

## UC-BKO-14
Nom: Modifier la fiche d'un commerce
Acteur concerné: Administrateur·ice
Préconditions: L'administrateur·ice est authentifié·e et a accès au Back-Office. Le commerce existe.
Déclencheur: L'administrateur·ice ouvre la fiche d'un commerce.
Règles métier: • La modification d'un commerce est décrite dans UC-COM-11 (L6), qui fait foi. ; • Propre au back-office : l'administrateur·ice active ou non le mode confiance du commerce (L7, UC-CAR-13). ; • Le commerce est responsable de ses offres : elles sont publiées sans validation de l'association (UC-COM-04, L6).
Exceptions / cas alternatifs: Voir UC-COM-11 (L6).
Postconditions: • Voir UC-COM-11 (L6).
ÉTAPES
L'administrateur·ice ouvre la fiche du commerce → Le système affiche les informations, le quartier, le mode confiance et le statut [UC-COM-11 (L6)] tables: shops ; districts op: GET /shops/{id} ; getShop
L'administrateur·ice modifie les informations → Si l'adresse change, le système la géolocalise à nouveau et recalcule le quartier [] tables: shops ; districts op: PATCH /shops/{id} ; updateShop
L'administrateur·ice active ou désactive le mode confiance → Le système applique le réglage au commerce [Mode confiance : validation d'une commande sans scan (L7, UC-CAR-13)] tables: shops op: PUT /shops/{id}/trust-mode ; setShopTrustMode
L'administrateur·ice enregistre → Le système enregistre et historise la modification (avant / après, auteur·ice) [Toute modification est historisée] tables: — op: — (côté serveur, dans updateShop) : l'avant et l'après vont 
API
- GET /shops/{id} | accès: Bearer ; Tout compte authentifié | erreurs: 404 commerce suspendu, pour un compte de l'application ; sa fiche reste visible du back-office et de son·sa commerçant·e | conséquences: — lecture seule
- PATCH /shops/{id} | accès: Bearer ; Back-office — 403 pour un·e commerçant·e | erreurs: 403 commerçant·e, qui tient sa vitrine par updateStorefront ; 409 adresse e-mail déjà rattachée ailleurs | conséquences: Nom, adresse ou adresse e-mail modifiés ; Un changement d'adresse RECALCULE le quartier de rattachement ; Un changement d'adresse e-mail ENVOIE UNE NOUVELLE INVITATION : c'est un transfert de compte ; Chaque modification est enregistrée à l'historique du commerce
- PUT /shops/{id}/trust-mode | accès: Bearer ; Back-office — le commerce ne se l'accorde pas lui-même | erreurs: 403 compte de l'application | conséquences: En mode confiance, redeemPerks renvoie une commande DÉJÀ VALIDÉE et les points sont débités sans que personne ait présenté son écran ; Historisé comme toute modification de la fiche

## UC-BKO-17
Nom: Gérer le catalogue d'articles
Acteur concerné: Administrateur·ice
Préconditions: L'administrateur·ice est authentifié·e et a accès au Back-Office.
Déclencheur: L'administrateur·ice ouvre Inventaire › Articles.
Règles métier: • Le nom d'un article est unique. ; • Un article est réutilisable ou consommable ; un article consommable n'a pas de retour attendu. ; • Si la personne ne coche pas « J'ai mes propres… » à l'inscription, l'organisateur·rice prévoit 1 unité de l'article pour elle. ; • Sous le seuil, l'article porte un badge dans l'inventaire. ; • Un article déjà utilisé s'archive, il ne se supprime pas.
Exceptions / cas alternatifs: A1, seuil invalide ou nom déjà utilisé : le système affiche l'erreur et n'enregistre pas. ; A2, archivage : l'administrateur·ice clique sur « Archiver » ; l'article n'est plus proposé mais reste dans l'historique.
Postconditions: • L'article est enregistré dans le catalogue (ou archivé). ; • Le questionnaire d'inscription est à jour.
ÉTAPES
L'administrateur·ice ouvre Inventaire › Articles → Le système affiche le catalogue [] tables: equipment op: GET /equipment ; listEquipmentItems
L'administrateur·ice crée ou sélectionne un article → Le système affiche le formulaire de l'article [] tables: — op: — (côté client) : le formulaire de l'article
L'administrateur·ice saisit le nom, le type et le seuil d'alerte → Le système vérifie que le nom est unique, que le type est choisi et que le seuil est un entier positif [Type : réutilisable ou consommable] tables: — op: — (côté client) : contrôle de forme avant l'envoi ; createEq
L'administrateur·ice indique si l'article est demandé à l'inscription → Si oui, le système ajoute la question « J'ai mes propres… » au questionnaire d'inscription [Sans mise à jour de l'app] tables: equipment op: POST /equipment ; createEquipmentItem ; PATCH /equipment/{id
API
- GET /equipment | accès: Bearer ; Tout compte authentifié | erreurs: — | conséquences: — lecture seule
- POST /equipment | accès: Bearer ; Back-office | erreurs: 409 nom déjà porté par un article, archivé compris | conséquences: Article ajouté au catalogue, SANS stock : le stock résulte des sorties et des retours, jamais d'une saisie
- PATCH /equipment/{id} | accès: Bearer ; Back-office | erreurs: 409 nom déjà porté par un autre article | conséquences: Changer askedAtRegistration ou blocksRegistration change le questionnaire des PROCHAINES sorties

## UC-BKO-18
Nom: Gérer les catégories de déchets
Acteur concerné: Administrateur·ice
Préconditions: L'administrateur·ice est authentifié·e et a accès au Back-Office.
Déclencheur: L'administrateur·ice ouvre « Paramètres des données ».
Règles métier: • Le nom d'une catégorie est unique. ; • La liste initiale des catégories figure en annexe. ; • En mode pesée, le total d'un bilan est la somme des catégories, jamais saisi ; en mode estimation, il est calculé à partir du nombre de sacs (UC-BKO-19). ; • Une catégorie déjà utilisée se désactive, elle ne se supprime pas.
Exceptions / cas alternatifs: A1, nom déjà utilisé : le système affiche l'erreur. ; A2, désactivation : l'administrateur·ice clique sur « Désactiver » ; la catégorie n'est plus proposée dans les prochains bilans mais reste dans les bilans passés.
Postconditions: • La liste des catégories est à jour pour les prochains bilans.
ÉTAPES
L'administrateur·ice ouvre « Paramètres des données » → Le système affiche les catégories actives, dans leur ordre d'affichage [Liste initiale en annexe] tables: waste_categories op: GET /waste-categories ; listWasteCategories
L'administrateur·ice ajoute ou renomme une catégorie et règle l'ordre → Le système vérifie que le nom est unique [] tables: — op: — (côté client) : contrôle de forme avant l'envoi ; createWa
L'administrateur·ice enregistre → Le système affiche la liste dans l'étape « Pesée » des prochains bilans (UC-RAM-14, L3) [] tables: waste_categories op: POST /waste-categories ; createWasteCategory ; PUT /waste-ca
API
- GET /waste-categories | accès: Bearer ; Tout compte authentifié | erreurs: — | conséquences: — lecture seule
- POST /waste-categories | accès: Bearer ; Back-office | erreurs: 409 nom en doublon | conséquences: Catégorie créée active, en dernière position ; Elle apparaît dans les PROCHAINS bilans
- PUT /waste-categories/{id} | accès: Bearer ; Back-office | erreurs: 409 nom en doublon | conséquences: Nom ou ordre d'affichage changés ; RENOMMER NE TOUCHE PAS AUX BILANS PASSÉS : ils référencent la catégorie par son identifiant et affichent donc le nouveau nom

## UC-BKO-19
Nom: Régler le poids moyen par sac
Acteur concerné: Administrateur·ice
Préconditions: L'administrateur·ice est authentifié·e et a accès au Back-Office.
Déclencheur: L'administrateur·ice ouvre « Paramètres des données ».
Règles métier: • Les seuils de validation des bilans se règlent dans UC-BKO-39. ; • Mode estimation : l'organisateur·rice le choisit à la saisie du bilan (UC-RAM-14, L3) ; kg = sacs × poids moyen, et le bilan est marqué « estimé ». ; • Les nouvelles valeurs ne sont pas rétroactives. ; • Chaque modification est tracée (ancienne et nouvelle valeur).
Exceptions / cas alternatifs: A1, valeur invalide : le système affiche l'erreur.
Postconditions: • Le nouveau poids moyen s'applique aux prochains bilans estimés. ; • La modification est tracée.
ÉTAPES
L'administrateur·ice ouvre « Paramètres des données » → Le système affiche le poids moyen par sac (5 kg par défaut) [Seuils de validation : UC-BKO-39] tables: settings op: GET /data-settings ; getDataSettings
L'administrateur·ice modifie le poids moyen → Le système vérifie que la valeur est un nombre positif [Refus si la valeur est invalide] tables: — op: — (côté client) : contrôle de forme avant l'envoi ; updateDa
L'administrateur·ice enregistre → Le système enregistre la nouvelle valeur [Pas d'effet rétroactif] tables: settings op: PATCH /data-settings ; updateDataSettings
Le système trace la modification → Le système enregistre qui a modifié, quand, l'ancienne et la nouvelle valeur [Toute modification est tracée] tables: — op: — (côté serveur, dans updateDataSettings) : l'ancienne et la
Le système applique la valeur → Les bilans saisis ensuite en mode « Estimation » calculent kg = sacs × poids moyen (UC-RAM-14, L3) [Bilan marqué « estimé »] tables: — op: — (côté serveur, dans submitReport) : le réglage est RECOPIÉ
API
- GET /data-settings | accès: Bearer ; Back-office | erreurs: 403 compte de l'application | conséquences: — lecture seule
- PATCH /data-settings | accès: Bearer ; Back-office | erreurs: 400 pourcentage au-delà de 100, ou valeur négative | conséquences: Réglages enregistrés ; AUCUN N'EST RÉTROACTIF : ils s'appliquent aux bilans reçus ensuite ; Modifier le socle RECALCULE les compteurs publics ; Chaque modification est tracée avec l'ancienne et la nouvelle valeur

## UC-BKO-20
Nom: Saisir le socle historique
Acteur concerné: Administrateur·ice
Préconditions: L'administrateur·ice est authentifié·e et a accès au Back-Office.
Déclencheur: L'administrateur·ice ouvre Paramètres › Socle historique.
Règles métier: • Compteurs publics = socle historique + bilans validés. ; • « Jeunes sensibilisés » : nombre de jeunes ayant suivi un atelier de sensibilisation de l'association. ; • Le socle ne contient que les totaux d'avant l'application qui ne sont pas repris en détail depuis les tableurs ; une sortie reprise des tableurs n'est pas comptée dans le socle. ; • Les compteurs sont mis à jour au plus tard toutes les heures. ; • Toute modification du socle est historisée.
Exceptions / cas alternatifs: A1, valeur invalide : le système affiche l'erreur. ; A2, correction d'une valeur : l'administrateur·ice saisit la nouvelle valeur, à la hausse ou à la baisse ; l'ancienne reste dans l'historique.
Postconditions: • Le socle est enregistré. ; • Les compteurs publics sont à jour.
ÉTAPES
L'administrateur·ice ouvre Paramètres › Socle historique → Le système affiche les totaux d'avant l'app [] tables: historical_counters op: GET /data-settings ; getDataSettings
L'administrateur·ice saisit sorties, kg et jeunes sensibilisés → Le système vérifie que ce sont des nombres positifs [] tables: — op: — (côté client) : contrôle de forme avant l'envoi ; updateDa
L'administrateur·ice enregistre → Le système historise la modification [] tables: historical_counters ; audit_logs op: PATCH /data-settings ; updateDataSettings
Le système met à jour les compteurs → Le système recalcule les compteurs publics (socle + bilans validés) [Mise à jour au plus tard toutes les heures] tables: — op: — (côté serveur, calculé à la lecture) : les compteurs publi
API
- GET /data-settings | accès: Bearer ; Back-office | erreurs: 403 compte de l'application | conséquences: — lecture seule
- PATCH /data-settings | accès: Bearer ; Back-office | erreurs: 400 pourcentage au-delà de 100, ou valeur négative | conséquences: Réglages enregistrés ; AUCUN N'EST RÉTROACTIF : ils s'appliquent aux bilans reçus ensuite ; Modifier le socle RECALCULE les compteurs publics ; Chaque modification est tracée avec l'ancienne et la nouvelle valeur

## UC-BKO-21
Nom: Gérer la liste des présent·es
Acteur concerné: Administrateur·ice
Préconditions: L'administrateur·ice est authentifié·e et a accès au Back-Office. La sortie a eu lieu.
Déclencheur: L'administrateur·ice ouvre une sortie depuis le calendrier ou les bilans.
Règles métier: • La saisie des présences revient en priorité au ou à la référent·e (UC-RAM-12, L3) ; l'administrateur·ice intervient en correction (AO 4.7). ; • Seul·es les présent·es pointé·es qui ont un compte reçoivent points et XP, selon le barème de L5 (UC-GAM-03). ; • Les « venu·es sans inscription » sans compte comptent dans les statistiques, sans points ni XP. ; • Présence annulée : les 10 points sont retirés par une opération de correction visible dans l'historique (UC-GAM-03, UC-GAM-04, L5) ; l'XP reste acquise, car un niveau n'est jamais retiré (UC-GAM-01) ; les statistiques sont corrigées. ; • Heures bénévoles = présent·es × durée réelle.
Exceptions / cas alternatifs: A1, présence annulée : le système retire les 10 points par une opération de correction visible dans l'historique (UC-GAM-04), conserve l'XP et le niveau, et corrige les statistiques.
Postconditions: • La liste des présent·es est à jour. ; • La correction est tracée. ; • Les statistiques sont recalculées.
ÉTAPES
L'administrateur·ice ouvre une sortie depuis le calendrier ou les bilans → Le système affiche les inscrit·es, la présence pointée par le ou la référent·e et les « venu·es sans inscription » [] tables: users_cleanups_register ; users ; cleanups op: GET /cleanups/{id}/registrations ; listCleanupRegistrations
L'administrateur·ice pointe ou dépointe des présent·es et ajuste les « venu·es sans inscription » → Le système met à jour la liste [] tables: — op: — (côté client) : le pointage se fait dans l'écran, rien n'e
L'administrateur·ice enregistre → Le système trace la correction (avant / après, auteur·ice) [Toute correction est tracée] tables: users_cleanups_register ; cleanups ; audit_logs op: PUT /cleanups/{id}/attendance ; recordAttendance
Le système applique les effets → Le système attribue points et XP aux présent·es ajouté·es qui ont un compte, retire les points des présences annulées par une opération de correction, et recalcule les heures bénévoles (présent·es × durée réelle) [Barème : L5 (UC-GAM-03)] tables: — op: — (côté serveur, dans recordAttendance) : les XP s'incrément
API
- GET /cleanups/{id}/registrations | accès: Bearer ; Organisateur·rice, ou référent·e inscrit·e au ramassage | erreurs: 403 bénévole simplement inscrit·e | conséquences: — lecture seule
- PUT /cleanups/{id}/attendance | accès: Bearer ; Organisateur·rice, ou admin pour corriger | erreurs: 409 ramassage ni En cours ni Terminé ; 409 personne qui n'est pas membre de la brigade | conséquences: Présences enregistrées : une personne absente de la liste est marquée absente ; Chaque présence validée compte comme PARTICIPATION — points, XP, chiffres de la brigade ; Les heures bénévoles se calculent d'ici : présent·es × durée réelle du bilan ; RETIRER UNE PRÉSENCE NE RETIRE PAS L'XP : les 10 points partent par une opération de correction visib

## UC-BKO-22
Nom: Définir le lieu et la date d'un grand événement
Acteur concerné: Administrateur·ice
Préconditions: L'administrateur·ice est authentifié·e et a accès au Back-Office.
Déclencheur: L'administrateur·ice ouvre le formulaire d'un grand événement.
Règles métier: • Cette UC concerne les grands événements ; la date et le lieu d'une sortie de brigade sont décrits dans UC-RAM-01 et UC-RAM-03 (L3). ; • La date doit être future et la fin postérieure au début. ; • Les grands événements ne demandent aucune inscription : la venue reste libre, comme aujourd'hui (RG-RAM-59, L3). Pas de notification. Ils servent à générer le QR code et le code de présence, qui mesurent la fréquentation (UC-RAM-15, L3).
Exceptions / cas alternatifs: A1, date invalide : le système affiche l'erreur.
Postconditions: • Le grand événement a un lieu et une date valides. ; • Son QR code de présence peut être généré (UC-RAM-15, L3).
ÉTAPES
L'administrateur·ice ouvre le formulaire d'un grand événement → Le système affiche l'étape « Date & lieu », vide pour un nouvel événement ou pré-remplie sinon [Sorties de brigade : UC-RAM-01 et UC-RAM-03 (L3)] tables: cleanups op: GET /cleanups/{id} ; getCleanup
L'administrateur·ice saisit la date, l'heure de début et l'heure de fin → Le système vérifie que la date est future et que la fin est après le début [Refus si la date est invalide] tables: — op: — (côté client) : contrôle de forme avant l'envoi ; createPu
L'administrateur·ice place le lieu sur la carte et précise le point de rendez-vous → Le système enregistre le lieu, les coordonnées et le point de rendez-vous [] tables: — op: — (côté client) : le lieu se place sur la carte, les coordon
L'administrateur·ice enregistre → Le système enregistre le grand événement [] tables: cleanups ; districts op: POST /public-events ; createPublicEvent ; PUT /public-events
API
- GET /cleanups/{id} | accès: Bearer ; Tout compte authentifié | erreurs: 404 demande pas encore validée, pour qui n'est ni son auteur·rice, ni référent·e de la brigade, ni admin | conséquences: — lecture seule
- POST /public-events | accès: Bearer ; Back-office | erreurs: 400 date passée, ou fin avant le début ; 409 brigade désignée non Active | conséquences: Grand événement créé ; Il sert à générer le QR code de présence et à porter le bilan saisi par l'association
- PUT /public-events/{id} | accès: Bearer ; Back-office | erreurs: 409 ramassage de brigade, qui se modifie par updateCleanup | conséquences: Date, lieu, note et brigades participantes remplacés ; AUCUNE NOTIFICATION, même en cas de changement de date

## UC-BKO-23
Nom: Associer les brigades concernées
Acteur concerné: Administrateur·ice
Préconditions: L'administrateur·ice est authentifié·e et a accès au Back-Office.
Déclencheur: L'administrateur·ice ouvre l'étape « Brigades » d'un grand événement.
Règles métier: • Un micro-ramassage est rattaché à sa brigade lors de sa création (UC-RAM-01, L3). ; • Un grand événement n'appartient à aucune brigade ; l'administrateur·ice peut indiquer les brigades participantes, pour information et pour préparer le matériel. ; • Seules les brigades Actives peuvent être sélectionnées (L2). ; • Aucune notification n'est envoyée dans l'application : les grands événements sont annoncés sur le site de l'association (RG-RAM-59, L3).
Exceptions / cas alternatifs: A1, aucune brigade sélectionnée : le grand événement est créé sans brigade participante. ; A2, brigade non Active : elle n'est pas proposée.
Postconditions: • Le grand événement indique ses brigades participantes. ; • La liste du matériel à préparer est établie.
ÉTAPES
L'administrateur·ice ouvre l'étape « Brigades » du grand événement → Le système affiche les brigades Actives [] tables: brigades op: GET /brigades ; listBrigades
L'administrateur·ice coche les brigades participantes (facultatif) → Le système les enregistre comme participantes, sans rattacher l'événement à une brigade [Hors brigade] tables: cleanups_brigades ; cleanups op: PUT /public-events/{id} ; updatePublicEvent
L'administrateur·ice enregistre → Le système établit la liste du matériel à préparer [] tables: — op: — (côté serveur, calculé à la lecture) : la liste du matérie
API
- GET /brigades | accès: Bearer ; Tout compte authentifié | erreurs: 403 filtre status demandé par un compte de l'application : les brigades En création sont réservées au back-office | conséquences: — lecture seule
- PUT /public-events/{id} | accès: Bearer ; Back-office | erreurs: 409 ramassage de brigade, qui se modifie par updateCleanup | conséquences: Date, lieu, note et brigades participantes remplacés ; AUCUNE NOTIFICATION, même en cas de changement de date

## UC-BKO-24
Nom: Consulter le stock et le matériel par brigade
Acteur concerné: Administrateur·ice
Préconditions: L'administrateur·ice est authentifié·e et a accès au Back-Office.
Déclencheur: L'administrateur·ice ouvre l'onglet Inventaire.
Règles métier: • Un seul stock central en V1 ; la vue par brigade montre le matériel sorti par chaque brigade. ; • Les sorties et retours de matériel sont saisis dans L3 (UC-RAM-11, UC-RAM-14). ; • Un stock négatif est autorisé et signalé : il révèle un écart d'inventaire à corriger. ; • Les statistiques détaillées (graphiques, tendances) sont prévues en V2.
Exceptions / cas alternatifs: A1, aucune donnée sur la période : le système affiche « Aucun mouvement sur la période ».
Postconditions: • Le stock et le matériel par brigade ont été consultés. ; • Si demandé, l'export CSV est téléchargé.
ÉTAPES
L'administrateur·ice ouvre l'onglet Inventaire → Le système affiche le stock disponible, le matériel en circulation et les besoins des sorties à venir [Un seul stock central en V1] tables: equipment ; users_cleanups_equipment_lend ; cleanups op: GET /equipment/inventory ; getEquipmentInventory
L'administrateur·ice choisit la vue « Par brigade » et une période → Le système affiche par brigade le matériel sorti, les retours en attente et les pertes [Stock négatif signalé] tables: equipment ; brigades ; users_cleanups_equipment_lend op: GET /equipment/inventory ; getEquipmentInventory
L'administrateur·ice ouvre le détail d'une brigade → Le système affiche l'historique des mouvements de la brigade [Mouvements saisis dans L3 (UC-RAM-11, UC-RAM-14)] tables: — op: — (côté serveur, dans getEquipmentInventory) : l'historique 
L'administrateur·ice exporte la vue (facultatif) → Le système génère un fichier CSV [UTF-8, point-virgule] tables: data_export_requests ; equipment op: POST /equipment/inventory/exports ; requestEquipmentInventor
API
- GET /equipment/inventory | accès: Bearer ; Back-office | erreurs: 403 compte de l'application | conséquences: — lecture seule
- GET /equipment/inventory | accès: Bearer ; Back-office | erreurs: 403 compte de l'application | conséquences: — lecture seule
- POST /equipment/inventory/exports | accès: Bearer ; Back-office | erreurs: 403 compte de l'application | conséquences: Export CSV de l'inventaire demandé ; Tracé comme tous les exports du back-office, bien qu'il ne porte aucune donnée personnelle ; Travail de fond : la réponse est 202 et porte l'avancement ; Fichier mis à disposition par URL signée, à usage unique et valable 24 h — il ne traverse jamais l'API (ADR 0016)

## UC-BKO-25
Nom: Gérer les niveaux
Acteur concerné: Administrateur·ice
Préconditions: L'administrateur·ice est authentifié·e et a accès au Back-Office.
Déclencheur: L'administrateur·ice ouvre Gamification › Niveaux.
Règles métier: • Il y a 50 niveaux, cinq par espèce (AO 4.8) ; la liste des noms figure en annexe. ; • Le barème d'XP et les seuils des niveaux sont fixés par L5 (UC-GAM-01), qui fait foi : ils ne se modifient pas dans le back-office. ; • L'administrateur·ice ne modifie que le nom et l'illustration d'un niveau.
Exceptions / cas alternatifs: A1, nom vide : le système affiche l'erreur et n'enregistre pas.
Postconditions: • Les noms et illustrations des niveaux sont à jour.
ÉTAPES
L'administrateur·ice ouvre Gamification › Niveaux → Le système affiche les 50 niveaux (nom, illustration, seuil) [Liste des noms en annexe] tables: levels op: GET /levels ; listLevels
L'administrateur·ice modifie le nom ou l'illustration d'un niveau → Le système vérifie que le nom n'est pas vide [Seuils d'XP non modifiables (L5)] tables: — op: — (côté client) : contrôle de forme avant l'envoi ; updateLe
L'administrateur·ice enregistre → Le système enregistre les noms et illustrations [] tables: levels op: PUT /levels/{number} ; updateLevel
API
- GET /levels | accès: Bearer ; Tout compte authentifié | erreurs: — | conséquences: — lecture seule
- PUT /levels/{number} | accès: Bearer ; Back-office | erreurs: 404 niveau inconnu | conséquences: Nom ou illustration du niveau changés