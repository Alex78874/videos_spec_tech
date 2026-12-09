## UC-BKO-26
Nom: Gérer le catalogue de badges
Acteur concerné: Administrateur·ice
Préconditions: L'administrateur·ice est authentifié·e et a accès au Back-Office.
Déclencheur: L'administrateur·ice ouvre le catalogue de badges.
Règles métier: • Catalogue de départ : 50 badges de niveau, un par niveau, et 3 badges d'événement (Halloween, Noël, Saint-Valentin), soit environ 53 badges (UC-GAM-01, L5). ; • L'administrateur·ice crée un nouveau badge simplement depuis ce catalogue (nom, illustration, catégorie, condition), sans intervention de l'équipe de développement. Le nombre de badges n'est pas limité. ; • Les badges de niveau suivent les 50 niveaux fixés par L5 : on peut modifier leur nom et leur illustration, pas en ajouter. Les nouveaux badges sont des badges d'événement. ; • Un badge ne s'obtient qu'une fois par membre. ; • Un badge n'est jamais retiré, y compris un badge d'événement (UC-GAM-01, L5, qui fait foi).
Exceptions / cas alternatifs: A1, badge d'événement : l'administrateur·ice associe le badge à l'événement ; il est attribué aux présent·es validé·es en fin d'événement et n'expire pas (UC-GAM-01, L5). ; A2, attribution manuelle : l'administrateur·ice choisit un·e membre et un badge ; le système attribue le badge et trace l'auteur·ice. Si le badge est déjà acquis, le système refuse.
Postconditions: • Le catalogue de badges est à jour.
ÉTAPES
L'administrateur·ice ouvre le catalogue de badges → Le système affiche les badges de niveau et les badges d'événement [] tables: badges ; levels ; users_badges op: GET /badges ; listBadges
L'administrateur·ice crée ou modifie un badge (nom, illustration, catégorie, condition) → Le système affiche le formulaire du badge [] tables: — op: — ÉCART : aucune opération ne MODIFIE un badge. createBadge 
L'administrateur·ice enregistre → Le système affiche le badge dans la galerie, grisé avec cadenas tant qu'il n'est pas acquis [] tables: badges ; levels ; users_badges op: POST /badges ; createBadge
API
- GET /badges | accès: Bearer ; Tout compte authentifié | erreurs: — | conséquences: — lecture seule
- POST /badges | accès: Bearer ; Back-office | erreurs: 400 origin: level — seuls des badges d'événement se créent ici | conséquences: Badge ajouté au catalogue, VISIBLE GRISÉ dans la galerie de tout le monde, avec sa condition

## UC-BKO-27
Nom: Publier une nouvelle version de charte
Acteur concerné: Administrateur·ice
Préconditions: L'administrateur·ice est authentifié·e et a accès au Back-Office.
Déclencheur: L'administrateur·ice ouvre la gestion des textes.
Règles métier: • Textes gérés : la charte et les CGU (UC-CPT-06, L1) et la charte de bonne conduite de la messagerie (UC-MSG-10, L4). ; • Une version publiée est figée. ; • Une version majeure exige un résumé des changements. ; • Une nouvelle version est présentée aux membres à leur prochaine ouverture, sans bloquer l'accès (« Plus tard » possible, UC-CPT-06, L1).
Exceptions / cas alternatifs: A1, version majeure : l'administrateur·ice saisit le résumé des changements puis publie ; elle est présentée aux membres à la prochaine ouverture, sans les bloquer. ; A2, résumé vide : le système refuse la publication.
Postconditions: • La nouvelle version est publiée et datée. ; • L'historique des versions est conservé.
ÉTAPES
L'administrateur·ice ouvre la gestion des textes → Le système affiche les textes avec la version en cours et le taux d'acceptation [] tables: legal_document_versions ; consents op: GET /charters ; listCharters
L'administrateur·ice sélectionne un texte et le modifie → Le système ouvre l'éditeur de la version en cours et affiche un aperçu côté membre [] tables: — op: — (côté client) : l'éditeur et l'aperçu côté membre, rien n'
L'administrateur·ice choisit « version mineure » et publie → Le système date la nouvelle version (simple information) [] tables: legal_document_versions ; users op: POST /charter-versions ; publishCharterVersion
Le système fige la version → La version ne peut plus être modifiée [Toute correction crée une nouvelle version] tables: — op: — (côté serveur) : une version publiée ne se modifie plus — 
API
- GET /charters | accès: Public | erreurs: — | conséquences: — lecture seule
- POST /charter-versions | accès: Bearer ; Back-office | erreurs: 400 version majeure sans résumé des changements | conséquences: Nouvelle version publiée et FIGÉE : aucune opération ne la modifiera ; Présentée aux membres à leur prochaine ouverture, SANS bloquer l'accès — sauf la charte de bonne conduite, qui bloque la messagerie ; Historique conservé, les acceptations passées continuent de désigner leur version

## UC-BKO-28
Nom: Exporter le registre des consentements (V2)
Acteur concerné: Administrateur·ice
Préconditions: L'administrateur·ice est authentifié·e et a accès au Back-Office.
Déclencheur: L'administrateur·ice ouvre l'export du registre.
Règles métier: • Fonction prévue en V2. ; • L'historique des consentements n'est jamais écrasé. ; • Tout export est tracé.
Exceptions / cas alternatifs: A1, aucune ligne : le système affiche « Rien à exporter ».
Postconditions: • Le fichier est téléchargé. ; • L'export est tracé.
ÉTAPES
L'administrateur·ice ouvre l'export du registre → Le système affiche le formulaire d'export [] tables: — op: — (côté client) : le formulaire d'export
L'administrateur·ice choisit une période et un texte → Le système affiche le nombre de lignes concernées [] tables: consents ; legal_document_versions op: GET /charter-acceptance-stats ; listCharterAcceptanceStats
L'administrateur·ice lance l'export → Le système génère le CSV : une ligne par consentement (personne, texte, version, valeur, date, canal) [Séparateur point-virgule, UTF-8] tables: — op: — ÉCART : aucune opération n'exporte le registre des consent
L'administrateur·ice télécharge le fichier → Le système trace l'export (qui, quand) [Tout export est tracé] tables: — op: — (côté serveur) : l'export sera tracé (audit_logs) comme le
API
- GET /charter-acceptance-stats | accès: Bearer ; Back-office | erreurs: 403 compte de l'application | conséquences: — lecture seule

## UC-BKO-29
Nom: Créer un compte administrateur·ice
Acteur concerné: Super administrateur·ice
Préconditions: Le ou la super administrateur·ice est authentifié·e et a accès au Back-Office.
Déclencheur: Le ou la super administrateur·ice clique sur « Nouveau compte administrateur·ice ».
Règles métier: • Seul·e le ou la super administrateur·ice crée un compte administrateur·ice. ; • L'e-mail est unique. ; • Le ou la nouvel·le administrateur·ice se connecte en deux temps.
Exceptions / cas alternatifs: A1, e-mail déjà utilisé : le système affiche « Compte existant ».
Postconditions: • Le compte administrateur·ice est créé. ; • Le ou la nouvel·le administrateur·ice a reçu son lien.
ÉTAPES
Le ou la super administrateur·ice ouvre « Comptes administrateur·ices » → Le système affiche la liste des comptes administrateur·ices [] tables: users op: GET /users ; listUsers
Le ou la super administrateur·ice clique sur « Nouveau compte administrateur·ice » → Le système affiche le formulaire [] tables: — op: — (côté client) : le formulaire
Le ou la super administrateur·ice saisit nom, prénom et e-mail → Le système vérifie que l'e-mail n'est pas déjà utilisé [] tables: — op: — (côté client) : contrôle de forme avant l'envoi ; createAd
Le ou la super administrateur·ice valide → Le système crée le compte avec le rôle Administrateur·ice et envoie un lien pour définir le mot de passe [] tables: users ; verification_tokens op: POST /admin-accounts ; createAdminAccount
Le système trace la création → Le système enregistre l'auteur·ice et la date [Toute action est tracée] tables: — op: — (côté serveur, dans createAdminAccount) : l'auteur·ice et 
API
- GET /users | accès: Bearer ; Back-office | erreurs: 403 compte de l'application : l'e-mail n'est visible que des administrateur·ices | conséquences: — lecture seule
- POST /admin-accounts | accès: Bearer ; Super administrateur·ice seulement — 403 pour un·e admin | erreurs: 409 adresse déjà utilisée, y compris par un compte de bénévole | conséquences: Compte créé SANS mot de passe ; Lien d'activation envoyé : la personne se connecte en deux temps, et le compte ne peut pas ouvrir de session d'ici là

## UC-BKO-30
Nom: Consulter les comptes administrateur·ices
Acteur concerné: Super administrateur·ice
Préconditions: Le ou la super administrateur·ice est authentifié·e et a accès au Back-Office.
Déclencheur: Le ou la super administrateur·ice ouvre « Comptes administrateur·ices ».
Règles métier: • Seul·e le ou la super administrateur·ice accède à cette liste.
Exceptions / cas alternatifs: A1, aucun résultat : le système affiche « Aucun compte ne correspond ».
Postconditions: • La fiche du compte a été consultée.
ÉTAPES
Le ou la super administrateur·ice ouvre « Comptes administrateur·ices » → Le système affiche la liste : nom, prénom, e-mail, rôle, statut, dernière connexion [] tables: users ; devices op: GET /users ; listUsers
Le ou la super administrateur·ice recherche ou filtre la liste → Le système met la liste à jour [] tables: — op: — (côté serveur, dans listUsers) : la recherche et les filtr
Le ou la super administrateur·ice ouvre un compte → Le système affiche la fiche du compte et l'historique de ses modifications [] tables: users ; audit_logs op: GET /users/{id} ; getUser
API
- GET /users | accès: Bearer ; Back-office | erreurs: 403 compte de l'application : l'e-mail n'est visible que des administrateur·ices | conséquences: — lecture seule
- GET /users/{id} | accès: Bearer ; Back-office | erreurs: 403 compte de l'application : l'e-mail n'est visible que des administrateur·ices ; 404 compte supprimé | conséquences: — lecture seule

## UC-BKO-31
Nom: Modifier un compte administrateur·ice
Acteur concerné: Super administrateur·ice
Préconditions: Le ou la super administrateur·ice est authentifié·e et a accès au Back-Office.
Déclencheur: Le ou la super administrateur·ice ouvre la fiche d'un compte administrateur·ice.
Règles métier: • L'e-mail est unique. ; • Toute modification est tracée. ; • Un changement d'e-mail est confirmé à la nouvelle adresse.
Exceptions / cas alternatifs: A1, e-mail déjà utilisé : le système affiche « E-mail déjà utilisé ». ; A2, e-mail modifié : le système envoie un e-mail de confirmation à la nouvelle adresse.
Postconditions: • Le compte administrateur·ice est à jour. ; • La modification est tracée.
ÉTAPES
Le ou la super administrateur·ice ouvre la fiche du compte administrateur·ice → Le système affiche la fiche [] tables: users op: GET /users/{id} ; getUser
Le ou la super administrateur·ice modifie nom, prénom ou e-mail → Le système vérifie que le nouvel e-mail n'est pas déjà utilisé [] tables: — op: — (côté client) : contrôle de forme avant l'envoi ; updateUs
Le ou la super administrateur·ice enregistre → Le système enregistre et trace la modification (avant / après, auteur·ice) [Toute modification est tracée] tables: users ; audit_logs op: PATCH /users/{id} ; updateUser
API
- GET /users/{id} | accès: Bearer ; Back-office | erreurs: 403 compte de l'application : l'e-mail n'est visible que des administrateur·ices ; 404 compte supprimé | conséquences: — lecture seule
- PATCH /users/{id} | accès: Bearer ; La personne elle-même, ou un compte du back-office | erreurs: 403 modifier le profil d'autrui depuis l'application ; 403 champ role envoyé par un membre ; 400 PATCH vide | conséquences: Profil modifié

## UC-BKO-32
Nom: Supprimer un compte administrateur·ice
Acteur concerné: Super administrateur·ice
Préconditions: Le ou la super administrateur·ice est authentifié·e et a accès au Back-Office.
Déclencheur: Le ou la super administrateur·ice clique sur « Supprimer » dans la fiche d'un compte administrateur·ice.
Règles métier: • Le ou la super administrateur·ice ne peut pas supprimer son propre compte. ; • La suppression révoque toutes les sessions du compte.
Exceptions / cas alternatifs: A1, propre compte : le système refuse la suppression. ; A2, non confirmé : rien n'est supprimé.
Postconditions: • Le compte administrateur·ice est supprimé. ; • La suppression est tracée.
ÉTAPES
Le ou la super administrateur·ice ouvre la fiche du compte administrateur·ice → Le système affiche la fiche et l'action « Supprimer » [] tables: users op: GET /users/{id} ; getUser
Le ou la super administrateur·ice clique sur « Supprimer » → Le système demande une confirmation [] tables: — op: — (côté client) : la confirmation
Le ou la super administrateur·ice confirme → Le système supprime le compte et révoque toutes ses sessions [] tables: users ; devices op: DELETE /admin-accounts/{id} ; deleteAdminAccount
Le système trace la suppression → Le système enregistre l'auteur·ice et la date [Toute action est tracée] tables: — op: — (côté serveur, dans deleteAdminAccount) : l'auteur·ice et 
API
- GET /users/{id} | accès: Bearer ; Back-office | erreurs: 403 compte de l'application : l'e-mail n'est visible que des administrateur·ices ; 404 compte supprimé | conséquences: — lecture seule
- DELETE /admin-accounts/{id} | accès: Bearer ; Super administrateur·ice seulement | erreurs: 403 son propre compte : sans cette règle, le back-office pourrait se retrouver sans signataire ; 403 compte qui n'est pas administrateur·ice, qui se supprime par deleteUser | conséquences: Compte supprimé ; TOUTES ses sessions révoquées immédiatement ; L'activité du compte — bilans validés, corrections, signatures — reste rattachée et tracée

## UC-BKO-33
Nom: Consulter le tableau de bord
Acteur concerné: Administrateur·ice
Préconditions: L'administrateur·ice est authentifié·e et a accès au Back-Office.
Déclencheur: L'administrateur·ice accède à la section Tableau de bord.
Règles métier: • Les indicateurs sont affichés sur une période par défaut définie par le système. ; • Les indicateurs peuvent être filtrés par période, référent·e et catégorie. ; • Chaque indicateur peut être consulté en détail (graphique et tableau). ; • Les formats d'export disponibles sont CSV et PDF. ; • Chaque export est tracé (qui, quand, quoi).
Exceptions / cas alternatifs: A1, filtrer : l'administrateur·ice choisit la période, le·la référent·e et la catégorie. Le système recalcule les indicateurs et met à jour l'affichage. ; A2, voir le détail : l'administrateur·ice sélectionne un indicateur et le système affiche son détail (graphique et tableau). ; A3, exporter : l'administrateur·ice choisit le format (CSV ou PDF), le système génère le fichier, trace l'export et l'administrateur·ice télécharge le fichier. ; Dans tous les cas : si aucune donnée ne correspond, le système affiche un message « Aucune donnée ».
Postconditions: • Les indicateurs sont affichés, éventuellement filtrés. ; • Si un export a eu lieu, le fichier est téléchargé et l'export est tracé.
ÉTAPES
L'administrateur·ice accède à la section Tableau de bord → Le système charge les indicateurs sur la période par défaut [Période par défaut définie par le système] tables: reports ; cleanups ; users ; brigades op: GET /dashboard ; getDashboard
Le système affiche le tableau de bord → Le système affiche les KPI et les graphiques [Message « Aucune donnée » si aucun indicateur n'est disponible] tables: — op: — (côté serveur, calculé à la lecture) : les indicateurs et 
L'administrateur·ice consulte les indicateurs → Le système laisse l'affichage en place et propose de filtrer, de voir un détail ou d'exporter [Ces trois actions sont facultatives] tables: — op: — (côté client) : l'affichage reste en place ; filtrer relan
API
- GET /dashboard | accès: Bearer ; Back-office | erreurs: 403 compte de l'application | conséquences: — lecture seule

## UC-BKO-34
Nom: Consulter et filtrer les bilans à vérifier
Acteur concerné: Administrateur·ice
Préconditions: L'administrateur·ice est authentifié·e et a accès au Back-Office. Au moins un bilan est au statut « À vérifier ».
Déclencheur: L'administrateur·ice ouvre la page « Bilans à vérifier ».
Règles métier: • Seuls les bilans au statut « À vérifier » sont listés (un bilan hors seuils passe à ce statut). ; • La consultation est en lecture seule : aucun bilan n'est modifié. ; • Les filtres disponibles sont la brigade, la période et le·la référent·e ; ils se cumulent. ; • Les valeurs hors seuils sont mises en évidence dans le détail.
Exceptions / cas alternatifs: A1, aucun bilan à vérifier : le système affiche « Aucun bilan à vérifier ». ; A2, aucun résultat avec les filtres : le système affiche « Aucun bilan ne correspond ». ; A3, réinitialisation : l'administrateur·ice efface les filtres, le système affiche de nouveau tous les bilans à vérifier.
Postconditions: • La liste est affichée selon les filtres choisis. ; • Si un bilan a été ouvert, son détail est affiché. ; • Aucune donnée n'est modifiée.
ÉTAPES
L'administrateur·ice ouvre la page « Bilans à vérifier » → Le système affiche les bilans au statut « À vérifier » avec la brigade, la date de la sortie, le·la référent·e et la date de saisie [Message « Aucun bilan à vérifier » si la liste est vide] tables: reports ; cleanups ; brigades op: GET /reports ; listReports
L'administrateur·ice applique des filtres (brigade, période, référent·e) → Le système affiche uniquement les bilans correspondant aux filtres [Les filtres se cumulent] tables: — op: — (côté serveur, dans listReports) : les filtres brigade, pé
L'administrateur·ice trie la liste → Le système trie les bilans, du plus ancien au plus récent par défaut [] tables: — op: — (côté serveur, dans listReports) : le tri est un paramètre
L'administrateur·ice ouvre un bilan → Le système affiche le détail du bilan : participants, kilos par catégorie, durée, valeurs hors seuils mises en évidence [Lecture seule. Actions proposées : valider ou corriger] tables: reports ; reports_waste_categories ; reports_theme_items op: GET /cleanups/{id}/report ; getReport
API
- GET /reports | accès: Bearer ; Back-office | erreurs: 403 compte de l'application | conséquences: — lecture seule
- GET /cleanups/{id}/report | accès: Bearer ; Membre de la brigade | erreurs: 404 aucun bilan saisi sur ce ramassage | conséquences: — lecture seule

## UC-BKO-35
Nom: Valider un bilan tel quel
Acteur concerné: Administrateur·ice
Préconditions: L'administrateur·ice est authentifié·e et a accès au Back-Office. Le bilan est au statut « À vérifier ».
Déclencheur: L'administrateur·ice choisit « Valider tel quel » dans le détail d'un bilan.
Règles métier: • Seul·e l'administrateur·ice valide un bilan. ; • Un bilan validé est compté dans les compteurs publics (socle historique + bilans validés). ; • Les compteurs sont mis à jour au plus tard toutes les heures. ; • Le·la référent·e est notifié·e de la validation. ; • Toute action est tracée.
Exceptions / cas alternatifs: A1, bilan déjà traité : un·e autre administrateur·ice l'a déjà validé ou corrigé, le système l'indique et affiche son statut actuel. ; A2, annulation : l'administrateur·ice ne confirme pas, le bilan reste « À vérifier ».
Postconditions: • Le bilan est au statut « Validé ». ; • Les compteurs publics en tiennent compte. ; • La validation est tracée. ; • Le·la référent·e a été notifié·e.
ÉTAPES
L'administrateur·ice ouvre le détail d'un bilan à vérifier → Le système affiche le détail du bilan et les valeurs hors seuils [] tables: reports ; reports_waste_categories ; reports_theme_items op: GET /cleanups/{id}/report ; getReport
L'administrateur·ice contrôle les valeurs → Le système rappelle les seuils appliqués à côté de chaque valeur hors seuils [] tables: — op: — (côté serveur, calculé à la lecture) : les seuils viennent
L'administrateur·ice choisit « Valider tel quel » → Le système demande une confirmation, avec un commentaire facultatif [Commentaire facultatif] tables: — op: — (côté client) : la confirmation et le commentaire facultat
L'administrateur·ice confirme → Le système passe le statut du bilan à « Validé » [Seul·e l'administrateur·ice valide] tables: reports ; audit_logs op: POST /reports/{id}/validation ; validateReport
Le système met à jour les compteurs → Le système ajoute le bilan aux compteurs publics [Mise à jour au plus tard toutes les heures] tables: — op: — (côté serveur, calculé à la lecture) : les compteurs publi
Le système trace la validation → Le système enregistre qui a validé, quand et quoi [Toute action est tracée] tables: — op: — (côté serveur, dans validateReport) : qui valide, quand et
Le système notifie le·la référent·e → Le système envoie au·à la référent·e la notification de validation [Notification à chaque décision] tables: — op: — (côté serveur) : notification interne par la file (ADR 001
API
- GET /cleanups/{id}/report | accès: Bearer ; Membre de la brigade | erreurs: 404 aucun bilan saisi sur ce ramassage | conséquences: — lecture seule
- POST /reports/{id}/validation | accès: Bearer ; Back-office | erreurs: 409 bilan déjà traité, avec son statut actuel ; 400 valeurs corrigées sans motif | conséquences: Statut → Validé, et le bilan entre dans les compteurs publics ; Avec des valeurs : les valeurs d'origine sont CONSERVÉES et l'organisateur·rice est notifié·e avec le motif ; Le·la référent·e est notifié·e à chaque décision

## UC-BKO-36
Nom: Corriger puis valider un bilan
Acteur concerné: Administrateur·ice
Préconditions: L'administrateur·ice est authentifié·e et a accès au Back-Office. Le bilan est au statut « À vérifier ».
Déclencheur: L'administrateur·ice choisit « Corriger » dans le détail d'un bilan.
Règles métier: • Un motif de correction est obligatoire. ; • Les valeurs doivent être positives ; le total est la somme des catégories, jamais saisi. ; • Les valeurs d'origine sont conservées dans l'historique des corrections. ; • Un bilan corrigé est validé dans la même action et compté dans les compteurs publics. ; • La décision de l'administrateur·ice prime sur les seuils. ; • Le·la référent·e est notifié·e, avec le motif.
Exceptions / cas alternatifs: A1, valeur invalide : le système refuse l'enregistrement et indique la valeur à revoir. ; A2, motif vide : le système bloque la validation tant que le motif n'est pas saisi. ; A3, annulation : rien n'est enregistré, le bilan reste « À vérifier ». ; A4, bilan déjà traité : le système l'indique et affiche son statut actuel.
Postconditions: • Le bilan est corrigé et au statut « Validé ». ; • Les valeurs d'origine et corrigées sont conservées avec le motif. ; • Les compteurs publics en tiennent compte. ; • Le·la référent·e a été notifié·e.
ÉTAPES
L'administrateur·ice ouvre le détail d'un bilan à vérifier → Le système affiche le détail du bilan [] tables: reports ; reports_waste_categories op: GET /cleanups/{id}/report ; getReport
L'administrateur·ice choisit « Corriger » → Le système rend modifiables les participants, les kilos par catégorie et la durée [Le total est la somme des catégories] tables: — op: — (côté client) : les participants, les kilos et la durée de
L'administrateur·ice modifie les valeurs et saisit le motif → Le système vérifie que les valeurs sont positives et que le motif est renseigné [Motif obligatoire. Refus si une valeur est invalide] tables: — op: — (côté client) : contrôle de forme avant l'envoi ; validate
L'administrateur·ice valide le bilan corrigé → Le système enregistre les valeurs corrigées, conserve les valeurs d'origine et passe le statut à « Validé » [Valeurs d'origine conservées] tables: reports ; report_corrections ; reports_waste_categories op: POST /reports/{id}/validation ; validateReport
Le système trace la correction → Le système enregistre qui a corrigé, quand, les valeurs avant et après et le motif [Toute action est tracée] tables: — op: — (côté serveur, dans validateReport) : une ligne par champ 
Le système met à jour les compteurs → Le système ajoute le bilan corrigé aux compteurs publics [Mise à jour au plus tard toutes les heures] tables: — op: — (côté serveur, calculé à la lecture) : les compteurs publi
Le système notifie le·la référent·e → Le système envoie au·à la référent·e la notification de validation avec le motif de la correction [Notification à chaque décision] tables: — op: — (côté serveur) : notification interne par la file, avec le
API
- GET /cleanups/{id}/report | accès: Bearer ; Membre de la brigade | erreurs: 404 aucun bilan saisi sur ce ramassage | conséquences: — lecture seule
- POST /reports/{id}/validation | accès: Bearer ; Back-office | erreurs: 409 bilan déjà traité, avec son statut actuel ; 400 valeurs corrigées sans motif | conséquences: Statut → Validé, et le bilan entre dans les compteurs publics ; Avec des valeurs : les valeurs d'origine sont CONSERVÉES et l'organisateur·rice est notifié·e avec le motif ; Le·la référent·e est notifié·e à chaque décision

## UC-BKO-37
Nom: Saisir un bilan à la place d'un·e référent·e
Acteur concerné: Administrateur·ice
Préconditions: L'administrateur·ice est authentifié·e et a accès au Back-Office. La sortie est passée et n'a pas de bilan.
Déclencheur: L'administrateur·ice choisit « Saisir à la place du·de la référent·e » depuis une sortie sans bilan.
Règles métier: • Un bilan ne peut être saisi que pour une sortie passée sans bilan. ; • Le formulaire et les contrôles sont les mêmes que ceux du·de la référent·e. ; • Le total est la somme des catégories ; en mode estimation, kg = sacs × poids moyen et le bilan est marqué « estimé ». ; • Un motif de saisie est obligatoire. ; • Le bilan saisi par l'administrateur·ice est validé directement et porte la mention « saisi par l'administrateur·ice ». ; • Toute action est tracée.
Exceptions / cas alternatifs: A1, bilan déjà existant : le système refuse la saisie et propose d'ouvrir le bilan existant. ; A2, valeur invalide ou motif vide : le système refuse l'enregistrement et indique ce qui manque. ; A3, annulation : l'administrateur·ice quitte le formulaire, rien n'est enregistré.
Postconditions: • Le bilan existe au statut « Validé », avec la mention « saisi par l'administrateur·ice ». ; • Les compteurs publics en tiennent compte. ; • La saisie est tracée. ; • Le·la référent·e a été informé·e.
ÉTAPES
L'administrateur·ice ouvre une sortie passée sans bilan → Le système affiche la sortie et l'action « Saisir à la place du·de la référent·e » [Seulement pour une sortie sans bilan] tables: cleanups ; reports op: GET /cleanups/{id} ; getCleanup
L'administrateur·ice choisit « Saisir à la place du·de la référent·e » → Le système affiche le formulaire de bilan, identique à celui du·de la référent·e [] tables: — op: — (côté client) : le formulaire de bilan, identique à celui 
L'administrateur·ice renseigne les participants, les kilos par catégorie et la durée → Le système vérifie que les valeurs sont positives et calcule le total [Le total est la somme des catégories] tables: — op: — (côté client) : contrôle de forme avant l'envoi ; submitRe
L'administrateur·ice saisit le motif et valide → Le système enregistre le bilan au statut « Validé », avec la mention « saisi par l'administrateur·ice » [Motif obligatoire] tables: reports ; reports_waste_categories ; reports_theme_items op: POST /cleanups/{id}/report-substitution ; submitReportOnBeha
Le système trace la saisie → Le système enregistre qui a saisi, quand et le motif [Toute action est tracée] tables: — op: — (côté serveur, dans submitReportOnBehalf) : qui a saisi, q
Le système met à jour les compteurs → Le système ajoute le bilan aux compteurs publics [Mise à jour au plus tard toutes les heures] tables: — op: — (côté serveur, calculé à la lecture) : les compteurs publi
Le système informe le·la référent·e → Le système envoie au·à la référent·e une notification indiquant qu'un bilan a été saisi à sa place [] tables: — op: — (côté serveur) : notification interne par la file, qui dit
API
- GET /cleanups/{id} | accès: Bearer ; Tout compte authentifié | erreurs: 404 demande pas encore validée, pour qui n'est ni son auteur·rice, ni référent·e de la brigade, ni admin | conséquences: — lecture seule
- POST /cleanups/{id}/report-substitution | accès: Bearer ; Admin | erreurs: 409 sortie qui a déjà un bilan, y compris « À corriger » ; 409 sortie qui n'est pas passée | conséquences: Bilan saisi et VALIDÉ DIRECTEMENT, avec la mention « saisi par l'administrateur·ice » visible de tout le monde ; Motif obligatoire ; Le·la référent·e est informé·e, avec le motif

## UC-BKO-38
Nom: Relancer les bilans en retard (côté système)
Acteur concerné: Système (planificateur)
Préconditions: Au moins une sortie terminée n'a pas de bilan saisi dans le délai prévu.
Déclencheur: Le délai de saisie d'un bilan est dépassé, à un passage planifié du système.
Règles métier: • Le délai de saisie est défini dans les paramètres de validation. ; • Un·e référent·e n'est pas relancé·e pour un bilan déjà saisi. ; • Chaque relance est tracée. ; • Les bilans toujours en retard sont visibles par l'administrateur·ice.
Exceptions / cas alternatifs: A1, bilan saisi entre-temps : le système ne relance pas. ; A2, échec d'envoi : le système trace l'échec et réessaie au passage suivant.
Postconditions: • Les référent·e·s concerné·e·s ont été relancés. ; • Chaque relance est tracée. ; • Les bilans toujours en retard sont signalés à l'administrateur·ice.
ÉTAPES
Le système repère les sorties sans bilan dont le délai de saisie est dépassé → Le système établit la liste des bilans en retard, par référent·e [Délai défini dans les paramètres] tables: — op: — (côté serveur, travail de fond) : la liste se calcule depu
Le système relance le·la référent·e → Le système envoie au·à la référent·e une notification avec un lien vers la saisie du bilan [Pas de relance si le bilan est déjà saisi] tables: — op: — (côté serveur, travail de fond) : la relance part par la f
Le système trace la relance → Le système enregistre la date, le·la référent·e et la sortie concernée [Toute action est tracée] tables: — op: — (côté serveur) : la date, le·la référent·e et la sortie vo
Le système signale les retards à l'administrateur·ice → Le système ajoute les bilans toujours en retard à la liste de suivi de l'administrateur·ice [Visible dans « Bilans à vérifier »] tables: reports ; cleanups ; users op: GET /reports ; listReports
API
- GET /reports | accès: Bearer ; Back-office | erreurs: 403 compte de l'application | conséquences: — lecture seule

## UC-BKO-39
Nom: Paramétrer les seuils de validation
Acteur concerné: Administrateur·ice
Préconditions: L'administrateur·ice est authentifié·e et a accès au Back-Office.
Déclencheur: L'administrateur·ice ouvre « Paramètres des données ».
Règles métier: • Un bilan hors seuils passe au statut « À vérifier ». ; • Les valeurs doivent être positives ; un pourcentage ne dépasse pas 100 %. ; • Les nouvelles valeurs ne sont pas rétroactives : elles s'appliquent aux bilans reçus ensuite. ; • Le délai de saisie avant relance se règle au même endroit. ; • Chaque modification est tracée (ancienne et nouvelle valeur).
Exceptions / cas alternatifs: A1, valeur invalide : le système affiche l'erreur et n'enregistre pas. ; A2, annulation : l'administrateur·ice quitte sans enregistrer, les valeurs restent inchangées.
Postconditions: • Les seuils de validation et le délai de saisie sont à jour. ; • Ils s'appliquent aux prochains bilans. ; • La modification est tracée.
ÉTAPES
L'administrateur·ice ouvre « Paramètres des données » → Le système affiche chaque seuil de validation avec sa valeur actuelle, ainsi que le délai de saisie avant relance [] tables: settings op: GET /data-settings ; getDataSettings
L'administrateur·ice modifie une ou plusieurs valeurs → Le système vérifie que les valeurs sont positives et que le pourcentage ne dépasse pas 100 % [Refus si une valeur est invalide] tables: — op: — (côté client) : contrôle de forme avant l'envoi ; updateDa
L'administrateur·ice enregistre → Le système applique les valeurs aux bilans reçus ensuite [Pas d'effet rétroactif] tables: settings op: PATCH /data-settings ; updateDataSettings
Le système trace la modification → Le système enregistre qui a modifié, quand, et les anciennes et nouvelles valeurs [Toute action est tracée] tables: — op: — (côté serveur, dans updateDataSettings) : les anciennes et
API
- GET /data-settings | accès: Bearer ; Back-office | erreurs: 403 compte de l'application | conséquences: — lecture seule
- PATCH /data-settings | accès: Bearer ; Back-office | erreurs: 400 pourcentage au-delà de 100, ou valeur négative | conséquences: Réglages enregistrés ; AUCUN N'EST RÉTROACTIF : ils s'appliquent aux bilans reçus ensuite ; Modifier le socle RECALCULE les compteurs publics ; Chaque modification est tracée avec l'ancienne et la nouvelle valeur

## UC-BKO-40
Nom: Consulter l'historique des corrections
Acteur concerné: Administrateur·ice
Préconditions: L'administrateur·ice est authentifié·e et a accès au Back-Office. Au moins un bilan a été corrigé.
Déclencheur: L'administrateur·ice ouvre « Historique des corrections ».
Règles métier: • L'historique est en lecture seule : aucune correction ne peut être modifiée ni supprimée. ; • Chaque correction indique le bilan, la brigade, le·la référent·e, l'administrateur·ice, la date et le motif. ; • Le détail montre les valeurs avant et après, champ par champ. ; • Les filtres se cumulent.
Exceptions / cas alternatifs: A1, aucune correction : le système affiche « Aucune correction enregistrée ». ; A2, aucun résultat avec les filtres : le système affiche « Aucune correction ne correspond ».
Postconditions: • La liste ou le détail demandé est affiché. ; • Aucune donnée n'est modifiée.
ÉTAPES
L'administrateur·ice ouvre « Historique des corrections » → Le système affiche les corrections, de la plus récente à la plus ancienne, avec le bilan, la brigade, le·la référent·e, l'administrateur·ice, la date et le motif [Message « Aucune correction enregistrée » si la liste est vide] tables: report_corrections ; reports ; brigades ; users op: GET /report-corrections ; listReportCorrections
L'administrateur·ice applique des filtres (période, brigade, administrateur·ice) → Le système affiche uniquement les corrections correspondant aux filtres [Les filtres se cumulent] tables: — op: — (côté serveur, dans listReportCorrections) : les filtres p
L'administrateur·ice ouvre une correction → Le système affiche les valeurs avant et après correction, champ par champ, et le motif [Lecture seule] tables: — op: — (côté client) : listReportCorrections a déjà renvoyé l'ava
API
- GET /report-corrections | accès: Bearer ; Back-office | erreurs: 403 compte de l'application | conséquences: — lecture seule

## UC-BKO-68
Nom: Demander une correction d'un bilan
Acteur concerné: Administrateur·ice
Préconditions: L'administrateur·ice est authentifié·e et a accès au Back-Office. Le bilan est au statut « À vérifier ».
Déclencheur: L'administrateur·ice choisit « Demander une correction » dans le détail d'un bilan.
ÉTAPES
L'administrateur·ice ouvre le détail d'un bilan à vérifier → Le système affiche le détail du bilan et les valeurs hors seuils [] tables: reports ; reports_waste_categories op: GET /cleanups/{id}/report ; getReport
L'administrateur·ice choisit « Demander une correction » → Le système demande un commentaire qui explique quoi corriger [Commentaire obligatoire] tables: — op: — (côté client) : le commentaire qui explique quoi corriger
L'administrateur·ice confirme → Le système passe le bilan au statut « À corriger » et trace l'action (auteur·ice, date, commentaire) [Toute action est tracée] tables: reports ; audit_logs op: POST /reports/{id}/correction-request ; requestReportCorrect
Le système notifie l'organisateur·rice → Le système envoie la notification avec le commentaire ; le bilan s'ouvre en modification dans l'application (UC-RAM-14, L3) [] tables: — op: — (côté serveur) : notification interne par la file, avec le
L'organisateur·rice corrige et renvoie le bilan → Le système repasse le bilan au statut « À vérifier » et le remet dans la liste des bilans à vérifier (UC-BKO-34) [Le bilan n'est pas compté tant qu'il n'est pas validé] tables: reports ; reports_waste_categories ; reports_theme_items op: PUT /cleanups/{id}/report ; submitReport
API
- GET /cleanups/{id}/report | accès: Bearer ; Membre de la brigade | erreurs: 404 aucun bilan saisi sur ce ramassage | conséquences: — lecture seule
- POST /reports/{id}/correction-request | accès: Bearer ; Back-office | erreurs: 409 bilan déjà traité, avec son statut actuel | conséquences: Statut → À corriger : le bilan n'entre pas dans les compteurs ; Commentaire obligatoire, qui dit QUOI corriger ; L'organisateur·rice est notifié·e et le bilan s'ouvre en modification dans l'application ; Renvoyé, il repasse « À vérifier » et revient dans la file
- PUT /cleanups/{id}/report | accès: Bearer ; Organisateur·rice — référent·e ou référent·e éphémère — ou admin | erreurs: 400 identifiant qui n'est pas un UUIDv7 ; 409 ramassage À venir ou annulé : la saisie exige En cours ou Terminé ; 409 bilan déjà validé : il ne se corrige plus | conséquences: Bilan enregistré au statut « À vérifier » et envoyé au contrôle de l'association ; En mode Estimation, le serveur calcule les kilos depuis le nombre de sacs, marque le bilan « estimé » et Y COPIE le poids moyen employé, pour que l'historique ne bouge plus ; Le total et le nombre de participant·es sont CALCULÉS par le serveur, jamais envoyés

## UC-BKO-69
Nom: Rejeter un bilan
Acteur concerné: Administrateur·ice
Préconditions: L'administrateur·ice est authentifié·e et a accès au Back-Office. Le bilan est au statut « À vérifier ».
Déclencheur: L'administrateur·ice choisit « Rejeter » dans le détail d'un bilan.
ÉTAPES
L'administrateur·ice ouvre le détail d'un bilan à vérifier → Le système affiche le détail du bilan [] tables: reports op: GET /cleanups/{id}/report ; getReport
L'administrateur·ice choisit « Rejeter » → Le système demande un motif [Motif obligatoire] tables: — op: — (côté client) : le motif du rejet
L'administrateur·ice confirme → Le système passe le bilan au statut « Rejeté » et trace l'action (auteur·ice, date, motif) [Un bilan rejeté n'est jamais compté] tables: reports ; audit_logs op: POST /reports/{id}/rejection ; rejectReport
Le système notifie l'organisateur·rice → Le système envoie la notification avec le motif [Fin du cas : le bilan ne peut plus être modifié] tables: — op: — (côté serveur) : notification interne par la file, avec le
API
- GET /cleanups/{id}/report | accès: Bearer ; Membre de la brigade | erreurs: 404 aucun bilan saisi sur ce ramassage | conséquences: — lecture seule
- POST /reports/{id}/rejection | accès: Bearer ; Back-office | erreurs: 409 bilan déjà traité, avec son statut actuel | conséquences: Statut → Rejeté, motif obligatoire ; Le bilan n'entre NI dans les compteurs NI dans les classements, et reste consultable dans l'historique ; L'organisateur·rice est notifié·e avec le motif

## UC-BKO-42
Nom: Consulter les FAQ
Acteur concerné: Administrateur·ice
Préconditions: L'administrateur·ice est authentifié·e et a accès au Back-Office.
Déclencheur: L'administrateur·ice accède à la section FAQ du Back-Office.
Règles métier: • Une FAQ est un ticket publié : elle garde son #numéro et son lien avec le ticket d'origine. Une FAQ créée directement au Back-Office (UC-BKO-43) reçoit aussi un #numéro. ; • La section FAQ présente les tickets publiés autrement que la liste des tickets (UC-BKO-70), pour suivre ce qui est visible dans l'application. ; • Le Back-Office affiche toujours l'auteur·rice du ticket et le nom de l'administrateur·ice qui a répondu ; l'application ne les affiche jamais. ; • Statuts d'une FAQ : « Publié » (visible dans l'application) ou « Dépublié » (masquée, conservée au Back-Office). ; • La consultation est en lecture seule.
Exceptions / cas alternatifs: A1, aucun résultat pour le filtre : le système affiche « Aucune FAQ ne correspond » et propose d'effacer le filtre. ; A2, aucune FAQ : le système affiche « Aucune FAQ ».
Postconditions: • La liste ou le détail est affiché. ; • Aucune donnée n'est modifiée.
ÉTAPES
L'administrateur·ice accède à la section FAQ → Le système affiche les FAQ (tickets « Publié » ou « Dépublié » et FAQ créées au Back-Office), des plus récentes aux plus anciennes : #numéro, sujet, statut et date de publication [Message « Aucune FAQ » si la liste est vide] tables: faq_questions ; faq_categories op: GET /faq-questions ; listFaqQuestions
L'administrateur·ice filtre par statut → Le système n'affiche que les FAQ « Publié » ou que les FAQ « Dépublié » [] tables: — op: — (côté serveur, dans listFaqQuestions) : la recherche est u
L'administrateur·ice ouvre une FAQ → Le système affiche le détail : #numéro, sujet, question, réponse, statut, auteur·rice du ticket d'origine (ou « Créée au Back-Office »), administrateur·ice qui a répondu, dates et historique [Actions proposées selon le statut : dépublier, ou modifier et republier] tables: — op: — (côté serveur, dans listFaqQuestions) : les filtres catégo
API
- GET /faq-questions | accès: Bearer ; Tout compte authentifié — tous statuts pour un·e admin | erreurs: 403 filtre status demandé sans être admin | conséquences: — lecture seule

## UC-BKO-43
Nom: Créer une FAQ sans ticket
Acteur concerné: Administrateur·ice
Préconditions: L'administrateur·ice est authentifié·e et a accès au Back-Office.
Déclencheur: L'administrateur·ice choisit « Créer une FAQ ».
Règles métier: • L'administrateur·ice saisit lui-même ou elle-même le sujet, la question et la réponse ; les trois sont obligatoires. ; • La réponse fait 1000 caractères maximum. ; • La FAQ est publiée tout de suite, sans brouillon ; elle peut être dépubliée ensuite (UC-BKO-45). ; • Aucun mail n'est envoyé. ; • Toute action est tracée.
Exceptions / cas alternatifs: A1, champ vide ou réponse trop longue : le système refuse l'enregistrement et indique le champ à corriger. ; A2, annulation : l'administrateur·ice quitte le formulaire, rien n'est enregistré. ; A3, erreur à l'enregistrement : le système affiche un toaster d'erreur et rien n'est publié.
Postconditions: • La FAQ existe au statut « Publié » et est visible dans l'application. ; • La création est tracée.
ÉTAPES
L'administrateur·ice choisit « Créer une FAQ » → Le système affiche le formulaire vide : sujet, question et réponse [] tables: — op: — (côté client) : le formulaire de création, vide
L'administrateur·ice saisit le sujet, la question et la réponse → Le système vérifie que les trois champs sont renseignés et que la réponse ne dépasse pas 1000 caractères [Trois champs obligatoires ; réponse de 1000 caractères maximum] tables: — op: — (côté client) : contrôle de forme avant l'envoi ; createFa
L'administrateur·ice valide la création → Le système enregistre la FAQ avec un #numéro, au statut « Publié », avec le nom de l'administrateur·ice [Aucun mail : il n'y a pas d'auteur·rice à prévenir] tables: faq_questions ; faq_categories op: POST /faq-questions ; createFaqQuestion
Le système trace la création → Le système enregistre qui a fait l'action, quand et quoi [Toute action est tracée] tables: — op: — (côté serveur, dans createFaqQuestion) : l'auteur·ice, la 
Le système confirme la création → Le système affiche un message de confirmation ; la FAQ est visible dans l'application (UC-FAQ-04) [Publication immédiate] tables: — op: — (côté client) : le message de confirmation et le retour à 
API
- POST /faq-questions | accès: Bearer ; Back-office | erreurs: 409 question très proche dans la catégorie : c'est un AVERTISSEMENT, que confirmDuplicate lève ; 409 ticket déjà transformé : c'est un refus, et la réponse porte l'identifiant de la question existante | conséquences: Question créée en BROUILLON, invisible du site ; Placée en dernière position de sa catégorie

## UC-BKO-44
Nom: Modifier une FAQ dépubliée
Acteur concerné: Administrateur·ice
Préconditions: L'administrateur·ice est authentifié·e et a accès au Back-Office. La FAQ est au statut « Dépublié ».
Déclencheur: L'administrateur·ice choisit « Modifier » sur une FAQ « Dépublié ».
Règles métier: • Une FAQ « Publié » ne peut pas être modifiée : il faut d'abord la dépublier (UC-BKO-45). ; • La réponse déjà envoyée par mail à l'auteur·rice du ticket ne change pas ; seule la FAQ est modifiée. ; • Aucun mail n'est envoyé. ; • Toute action est tracée.
Exceptions / cas alternatifs: A1, FAQ « Publié » : l'action « Modifier » n'est pas proposée. ; A2, champ vide ou réponse trop longue : le système refuse l'enregistrement et indique le champ à corriger. ; A3, annulation : l'administrateur·ice quitte le formulaire, la FAQ reste inchangée.
Postconditions: • La FAQ est modifiée et reste « Dépublié ». ; • La modification est tracée.
ÉTAPES
L'administrateur·ice sélectionne une FAQ « Dépublié » et choisit « Modifier » → Le système affiche le formulaire prérempli : sujet, question et réponse [Action proposée seulement au statut « Dépublié »] tables: — op: — (côté client) : le formulaire est prérempli par ce que lis
L'administrateur·ice modifie le sujet, la question ou la réponse → Le système vérifie que les trois champs sont renseignés et que la réponse ne dépasse pas 1000 caractères [Refus si un champ est vide] tables: — op: — (côté client) : contrôle de forme avant l'envoi ; updateFa
L'administrateur·ice valide les modifications → Le système enregistre les modifications ; le statut reste « Dépublié » [Rien ne change dans l'application avant la republication] tables: faq_questions ; faq_categories op: PATCH /faq-questions/{id} ; updateFaqQuestion
Le système trace la modification → Le système enregistre qui a fait l'action, quand et ce qui a changé [Toute action est tracée] tables: — op: — (côté serveur, dans updateFaqQuestion) : l'auteur·ice, la 
Le système confirme la modification → Le système affiche un message de confirmation et propose de republier (UC-BKO-45) [] tables: — op: — (côté serveur, calculé à la lecture) : la FAQ publique est
API
- PATCH /faq-questions/{id} | accès: Bearer ; Back-office | erreurs: 409 doublon dans la catégorie | conséquences: LA MODIFICATION NE CHANGE PAS LE STATUT : une question publiée reste publiée et est mise à jour sur le site dès l'enregistrement ; Changer de catégorie la place EN DERNIÈRE POSITION de la nouvelle