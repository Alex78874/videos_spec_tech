## UC-BKO-45
Nom: Dépublier ou republier une FAQ
Acteur concerné: Administrateur·ice
Préconditions: L'administrateur·ice est authentifié·e et a accès au Back-Office. Au moins une FAQ existe.
Déclencheur: L'administrateur·ice choisit « Dépublier » ou « Republier » sur une FAQ.
Règles métier: • Statuts d'une FAQ : « Publié » ou « Dépublié ». ; • Une FAQ n'est jamais supprimée : on peut seulement la dépublier. ; • Une FAQ dépubliée reste au Back-Office ; elle peut être modifiée (UC-BKO-44) puis republiée. ; • Dépublier ou republier n'envoie aucun mail. ; • Le ticket d'origine suit le statut de sa FAQ : il passe à « Dépublié », puis à « Publié » s'il est republié. ; • Toute action est tracée.
Exceptions / cas alternatifs: A1, annulation : l'administrateur·ice quitte sans choisir, le statut ne change pas. ; A2, erreur : le système affiche un toaster d'erreur et le statut ne change pas.
Postconditions: • La FAQ est « Publié » ou « Dépublié ». ; • L'application reflète ce statut. ; • Le changement est tracé.
ÉTAPES
L'administrateur·ice sélectionne une FAQ → Le système affiche le statut actuel et l'action possible : « Dépublier » si elle est « Publié », « Republier » si elle est « Dépublié » [] tables: — op: — (côté client) : le statut actuel a déjà été renvoyé ; l'ac
L'administrateur·ice choisit l'action → Le système passe le statut à « Dépublié » ou à « Publié » [Pas de suppression possible] tables: faq_questions op: PUT /faq-questions/{id}/publication ; setFaqQuestionPublicat
Le système trace le changement → Le système enregistre qui a fait l'action, quand, l'ancien et le nouveau statut [Toute action est tracée] tables: — op: — (côté serveur, dans setFaqQuestionPublication) : l'auteur·
Le système met à jour l'application → La FAQ disparaît de l'application (UC-FAQ-05) ou y réapparaît (UC-FAQ-04) [Effet immédiat] tables: — op: — (côté serveur, calculé à la lecture) : la FAQ publique est
Le système confirme l'action → Le système affiche un message de confirmation et le nouveau statut [] tables: — op: — (côté client) : le message de confirmation et le nouveau s
API
- PUT /faq-questions/{id}/publication | accès: Bearer ; Back-office | erreurs: 409 publication d'une question incomplète — question, réponse et catégorie exigées, en nommant ce qui manque | conséquences: Publier met la question en ligne ; Dépublier la passe au statut « Masquée » : elle quitte le site et reste au back-office

## UC-BKO-50
Nom: Archiver une transaction
Acteur concerné: Système (déclenché par le ou la commerçant·e qui valide un échange)
Préconditions: Un·e bénévole présente un QR code valide ; le ou la commerçant·e a vérifié le récapitulatif de l'échange.
Déclencheur: Le ou la commerçant·e appuie sur « Valider » après le scan du QR code (ou valide en mode confiance).
Règles métier: • L'archive contient pour chaque transaction : ID transaction, date et heure, ID user, ID commerçant·e, produit et nombre de produits. ; • Le mode de validation (QR code ou confiance) et le statut sont enregistrés en plus. ; • L'archive est en ajout seul : une transaction n'est jamais modifiée ni supprimée ; une annulation crée un nouvel état tracé (UC-BKO-52). ; • Le débit des points, du stock et l'archivage forment une seule opération (tout ou rien). ; • Les transactions validées servent au calcul de la note de défiscalisation du commerce (UC-COM-10, L6) ; les transactions annulées en sont exclues.
Exceptions / cas alternatifs: • A1, QR code expiré ou déjà utilisé : le système refuse l'échange, rien n'est archivé. ; • A2, échec technique pendant l'opération : le système annule l'ensemble et affiche « Échange non enregistré, réessayez ».
Postconditions: • La transaction est archivée au statut « Validée ». ; • Points et stock sont débités.
ÉTAPES
Le ou la commerçant·e valide l'échange → Le système débite les points et le stock en une seule opération [Tout ou rien : en cas d'échec, rien n'est débité ni archivé] tables: transactions ; contains ; perks ; point_operations op: POST /shops/{id}/redemption ; redeemPerks
Le système génère l'identifiant de transaction → Le système crée un ID transaction unique et horodate l'échange (date et heure serveur) [Horloge serveur, jamais celle du téléphone] tables: — op: — (côté serveur, dans redeemPerks) : l'identifiant et l'horo
Le système archive la transaction → Le système enregistre : ID transaction, date-heure, ID user, ID commerçant·e, produit, nombre de produits, mode (QR code / confiance), statut « Validée » [Archive en ajout seul : aucune modification ni suppression] tables: — op: — (côté serveur) : la transaction EST l'archive — rien n'est
Le système confirme l'échange → Le système affiche la confirmation au ou à la commerçant·e et au ou à la bénévole avec l'ID transaction [L'ID permet à l'association de retrouver la transaction] tables: — op: — (côté client) : la réponse de redeemPerks porte l'identifi
API
- POST /shops/{id}/redemption | accès: Bearer ; Bénévole authentifié·e | erreurs: 409 solde insuffisant, niveau minimum, nombre de ramassages, limite par personne ou stock — le refus dit lequel ; 409 commerce suspendu ; 409 ou 400 dotation en pause, archivée, ou d'un autre commerce | conséquences: Commande créée EN ATTENTE et jeton rendu pour le QR code ; ELLE NE DÉBITE RIEN : les points restent au·à la bénévole jusqu'au scan, et la commande expire au bout de CINQ MINUTES sans rien avoir prélevé ; En mode confiance, la commande est validée sans scan et la réponse porte déjà le statut validated

## UC-BKO-51
Nom: Consulter le journal des transactions archivées
Acteur concerné: Administrateur·ice
Préconditions: L'administrateur·ice est authentifié·e et a accès au Back-Office.
Déclencheur: L'administrateur·ice ouvre la page « Transactions ».
Règles métier: • Le journal est en lecture seule. ; • Les filtres disponibles sont période, commerçant·e, membre, produit, mode et statut ; ils se cumulent. ; • Le total de produits par membre est affiché pour suivre le cumul des avantages (vigilance bénévolat).
Exceptions / cas alternatifs: • A1, aucun résultat : le système affiche « Aucune transaction ne correspond » et l'administrateur·ice modifie ses critères (retour à l'étape 2). ; • A2, annulation : depuis le détail, l'administrateur·ice peut annuler la transaction (UC-BKO-52). ; • A3, export : depuis la liste filtrée, l'administrateur·ice peut exporter (UC-BKO-53).
Postconditions: • La liste filtrée ou le détail est affiché. ; • La consultation est tracée.
ÉTAPES
L'administrateur·ice ouvre la page « Transactions » → Le système affiche les transactions archivées, les plus récentes en premier [Pages de 50] tables: transactions ; users ; shops ; perks op: GET /transactions ; listTransactions
L'administrateur·ice filtre la liste → Le système filtre par période, commerçant·e, membre, produit, mode et statut [Les filtres se cumulent] tables: — op: — (côté serveur, dans listTransactions) : les filtres périod
L'administrateur·ice ouvre une transaction → Le système affiche le détail : ID transaction, date-heure, ID user, ID commerçant·e, produit, quantité, mode, statut et historique [Lecture seule] tables: — op: — (côté client) : listTransactions a déjà renvoyé le détail 
Le système trace la consultation → Le système enregistre qui a consulté et quand [Toute consultation est tracée] tables: — op: — (côté serveur, dans listTransactions) : qui consulte et qu
API
- GET /transactions | accès: Bearer ; Back-office | erreurs: 403 compte de l'application | conséquences: LA CONSULTATION EST TRACÉE, et c'est inhabituel pour une lecture : le journal nomme qui a échangé quoi

## UC-BKO-52
Nom: Annuler une transaction archivée
Acteur concerné: Administrateur·ice
Préconditions: L'administrateur·ice est authentifié·e et a accès au Back-Office. La transaction est au statut « Validée ».
Déclencheur: L'administrateur·ice clique sur « Annuler la transaction » dans le détail d'une transaction.
Règles métier: • Seule l'association annule une transaction. ; • Le motif est obligatoire. ; • L'annulation recrédite les points et le stock. ; • Une transaction annulée reste dans l'archive mais est exclue des relevés et des totaux.
Exceptions / cas alternatifs: • A1, motif vide : le système bloque l'annulation tant que le motif n'est pas saisi. ; • A2, transaction déjà annulée : l'action n'est pas proposée. ; • A3, non confirmé : rien n'est modifié.
Postconditions: • La transaction est au statut « Annulée ». ; • Points et stock sont recrédités. ; • L'annulation est tracée et notifiée.
ÉTAPES
L'administrateur·ice clique sur « Annuler la transaction » → Le système demande un motif et une confirmation [Motif obligatoire] tables: — op: — (côté client) : le motif et la confirmation
L'administrateur·ice saisit le motif et confirme → Le système passe la transaction au statut « Annulée » et recrédite points et stock [La ligne d'archive est conservée] tables: transactions ; point_operations ; perks op: POST /transactions/{id}/cancellation ; cancelTransaction
Le système trace l'annulation → Le système enregistre l'auteur·ice, la date, le motif et l'état précédent [Toute action est tracée] tables: — op: — (côté serveur, dans cancelTransaction) : l'auteur·ice, la 
Le système informe les parties → Le système notifie le ou la bénévole et le ou la commerçant·e [] tables: — op: — (côté serveur) : les deux parties sont notifiées par la fi
API
- POST /transactions/{id}/cancellation | accès: Bearer ; Back-office seulement : ni le commerce, ni le·la bénévole | erreurs: 403 commerce ou bénévole ; 409 échange en attente, expiré ou déjà annulé | conséquences: Points recrédités par une OPÉRATION DE CORRECTION visible dans l'historique, jamais par réécriture ; Stock de la dotation recrédité en même temps ; Échange exclu de la valorisation annuelle, du relevé d'utilisation, du cumul par membre et du reçu fiscal ; Il reste dans l'historique du commerce, distingué des échanges validés

## UC-BKO-53
Nom: Exporter le journal des transactions (CSV)
Acteur concerné: Administrateur·ice
Préconditions: L'administrateur·ice est authentifié·e et a accès au Back-Office.
Déclencheur: L'administrateur·ice clique sur « Exporter (CSV) » dans la page « Transactions ».
Règles métier: • L'export reprend exactement les filtres affichés. ; • Les membres sont identifié·es par leur ID user (pas de donnée personnelle). ; • Tout export est tracé.
Exceptions / cas alternatifs: • A1, liste vide : le bouton « Exporter » est inactif.
Postconditions: • Un fichier CSV a été téléchargé. ; • L'export est tracé.
ÉTAPES
L'administrateur·ice applique les filtres voulus → Le système affiche la liste filtrée [] tables: transactions ; users ; shops ; perks op: GET /transactions ; listTransactions
L'administrateur·ice clique sur « Exporter (CSV) » → Le système génère le fichier : ID transaction, date-heure, ID user, ID commerçant·e, produit, nombre de produits, mode, statut [Pas de nom ni d'e-mail des membres : ID user seulement] tables: data_export_requests ; transactions op: POST /transactions/exports ; requestTransactionExport
Le système trace l'export → Le système enregistre qui a exporté, quand et avec quels filtres [Tout export est tracé] tables: — op: — (côté serveur, dans requestTransactionExport) : qui export
L'administrateur·ice télécharge le fichier → Le système lance le téléchargement [] tables: — op: — (côté client) : le fichier arrive par URL signée, il ne tr
API
- GET /transactions | accès: Bearer ; Back-office | erreurs: 403 compte de l'application | conséquences: LA CONSULTATION EST TRACÉE, et c'est inhabituel pour une lecture : le journal nomme qui a échangé quoi
- POST /transactions/exports | accès: Bearer ; Back-office | erreurs: 403 compte de l'application | conséquences: Export CSV du journal demandé, avec les filtres affichés ; Tracé comme tous les exports du back-office ; Travail de fond : la réponse est 202 et porte l'avancement ; Fichier mis à disposition par URL signée, à usage unique et valable 24 h — il ne traverse jamais l'API (ADR 0016)

## UC-BKO-54
Nom: Établir et envoyer le relevé de transactions
Acteur concerné: Administrateur·ice
Préconditions: L'administrateur·ice est authentifié·e et a accès au Back-Office. Une demande de relevé est au statut « Demandée ».
Déclencheur: L'administrateur·ice ouvre une demande de relevé.
Règles métier: • Le relevé récapitule les produits, les quantités et les dates des transactions validées. ; • Le relevé ne porte aucun coût : la valeur des dotations est calculée dans la note de défiscalisation demandée par le commerce (UC-COM-10, L6, qui fait foi ; préparation : UC-BKO-64). ; • Le relevé porte la mention « Relevé d'utilisation ».
Exceptions / cas alternatifs: • A1, incohérence constatée : l'administrateur·ice annule les transactions erronées (UC-BKO-52) puis régénère le relevé (retour à l'étape 1). ; • A2, échec d'envoi de l'e-mail : le système garde la demande « À envoyer » et affiche l'erreur.
Postconditions: • Le ou la commerçant·e a reçu son relevé. ; • La demande est au statut « Envoyée ». ; • L'envoi est tracé.
ÉTAPES
L'administrateur·ice ouvre la demande → Le système génère le relevé : nom du commerce, période, produits, quantités et dates [Transactions « Validées » uniquement] tables: statements ; shops op: GET /statements ; listStatements
L'administrateur·ice contrôle le relevé → Le système affiche le total par produit et la liste détaillée [Aucun coût ni valeur fiscale sur le relevé] tables: — op: — (côté serveur, calculé à la lecture) : le total par produi
L'administrateur·ice valide et envoie → Le système génère le PDF, l'envoie par e-mail au ou à la commerçant·e et passe la demande à « Envoyée » [Mention : « Relevé d'utilisation » ; la note de défiscalisation suit UC-COM-10 (L6)] tables: statements ; shops op: POST /statements/{id}/issuance ; issueStatement
Le système trace l'envoi → Le système enregistre l'auteur·ice, la date et le document envoyé [Toute action est tracée] tables: — op: — (côté serveur, dans issueStatement) : l'auteur·ice, la dat
API
- GET /statements | accès: Bearer ; Back-office | erreurs: 403 compte de l'application | conséquences: — lecture seule
- POST /statements/{id}/issuance | accès: Bearer ; Back-office | erreurs: 409 demande déjà envoyée : un relevé reçu ne se remplace pas en silence | conséquences: PDF généré — produits, quantités et dates des transactions VALIDÉES de la période — et envoyé au commerce

## UC-BKO-55
Nom: Enregistrer une convention-cadre de don
Acteur concerné: Administrateur·ice
Préconditions: L'administrateur·ice est authentifié·e et a accès au Back-Office. Le ou la donateur·ice (commerce ou entreprise donatrice) est enregistré·e.
Déclencheur: L'administrateur·ice clique sur « Nouvelle convention » dans la fiche d'un·e donateur·ice.
Règles métier: • Une convention-cadre est signée une fois, puis mise à jour si besoin ; elle évite de renégocier chaque mois. ; • Sans convention « Active », aucune cession de lots ne peut être enregistrée et aucun reçu fiscal ne peut être préparé. ; • Une seule convention active par donateur·ice à une date donnée. ; • Le régime « don » (mécénat) reste séparé du partenariat commercial, même si le commerce cumule les deux rôles.
Exceptions / cas alternatifs: • A1, champ ou engagement manquant : le système bloque l'enregistrement et indique les champs à compléter. ; • A2, convention déjà active sur la période : le système propose de clôturer l'ancienne (date de fin) avant d'activer la nouvelle. ; • A3, échéance : à la date de fin, le système passe la convention à « Expirée » et prévient l'administrateur·ice 30 jours avant.
Postconditions: • La convention est « Active » avec son PDF signé. ; • L'action est tracée.
ÉTAPES
L'administrateur·ice clique sur « Nouvelle convention » → Le système affiche le formulaire de convention-cadre [] tables: — op: — (côté client) : le formulaire de convention-cadre
L'administrateur·ice saisit la convention → Le système demande : dates de début et de fin, nombre de lots prévus par période, catégories de lots, validité des lots, sort des lots non utilisés [Tous ces champs sont obligatoires] tables: — op: — (côté client) : contrôle de forme avant l'envoi ; createFr
L'administrateur·ice coche les engagements → Le système vérifie : gratuité, transfert avant tirage, indépendance du tirage, absence de contrepartie publicitaire significative [Les quatre engagements sont obligatoires] tables: — op: — (côté serveur, dans createFrameworkAgreement) : les quatre
L'administrateur·ice joint la convention signée et enregistre → Le système enregistre la convention au statut « Active » et la date de signature [PDF signé obligatoire] tables: framework_agreements ; donors op: POST /framework-agreements ; createFrameworkAgreement
Le système trace l'action → Le système enregistre l'auteur·ice et la date [Toute action est tracée] tables: — op: — (côté serveur, dans createFrameworkAgreement) : l'auteur·i
API
- POST /framework-agreements | accès: Bearer ; Back-office | erreurs: 400 un des quatre engagements absent ou faux ; 409 convention active qui recouvre la période demandée | conséquences: Convention enregistrée avec son PDF signé, qui est obligatoire

## UC-BKO-56
Nom: Définir les catégories de lots et leurs coûts de revient
Acteur concerné: Administrateur·ice
Préconditions: L'administrateur·ice est authentifié·e et a accès au Back-Office. Le ou la donateur·ice a une convention « Active ».
Déclencheur: L'administrateur·ice ouvre l'onglet « Catégories de lots » de la convention.
Règles métier: • Chaque catégorie de lot (ex. Cinéma) contient un ou plusieurs cas de figure, chacun avec son propre coût de revient unitaire. ; • Le coût de revient est communiqué par le ou la donateur·ice sous sa responsabilité, avec une déclaration signée ; l'association reprend la valeur sans auditer sa comptabilité. ; • Le prix public ne peut pas servir de valeur fiscale par défaut. ; • Les coûts sont historisés : le coût applicable à un lot est celui en vigueur à sa date de cession.
Exceptions / cas alternatifs: • A1, déclaration signée absente : le système enregistre le cas de figure au statut « Coût à justifier », inutilisable pour un reçu fiscal. ; • A2, incohérence manifeste (ex. coût égal ou supérieur au prix public) : le système affiche une alerte et l'administrateur·ice demande une explication au ou à la donateur·ice avant de valider.
Postconditions: • Les catégories et cas de figure sont enregistrés avec un coût de revient justifié et daté. ; • L'action est tracée.
ÉTAPES
L'administrateur·ice ouvre « Catégories de lots » → Le système affiche les catégories et leurs cas de figure [Ex. Cinéma : place à tarif réduit, séance peu fréquentée, plein tarif] tables: prize_categories ; prize_cases ; framework_agreements op: GET /prize-categories ; listPrizeCategories ; GET /framework
L'administrateur·ice ajoute une catégorie ou un cas de figure → Le système affiche le formulaire : catégorie, cas de figure, coût de revient unitaire, date d'effet [] tables: — op: — (côté client) : le formulaire — catégorie, cas de figure, 
L'administrateur·ice saisit le coût de revient déclaré par le ou la donateur·ice → Le système vérifie que le coût est renseigné et supérieur à 0 [Coût de revient, jamais le prix public] tables: — op: — (côté client) : contrôle de forme avant l'envoi ; addCostP
L'administrateur·ice joint la déclaration signée du ou de la donateur·ice → Le système enregistre le coût avec sa date d'effet et la pièce jointe [Déclaration signée obligatoire] tables: cost_prices ; prize_cases op: POST /prize-cases/{id}/cost-prices ; addCostPrice
Le système historise → Le système conserve les coûts précédents avec leur période d'application [Un coût ne s'efface jamais : il est remplacé à une date d'effet] tables: — op: — (côté serveur) : un nouveau coût ne remplace pas l'ancien 
API
- GET /prize-categories | accès: Bearer ; Back-office | erreurs: 403 compte de l'application | conséquences: — lecture seule
- GET /framework-agreements/{id}/prize-cases | accès: Bearer ; Back-office | erreurs: 403 compte de l'application ; 404 convention inconnue | conséquences: — lecture seule
- POST /prize-cases/{id}/cost-prices | accès: Bearer ; Back-office | erreurs: 409 même date d'effet qu'un coût existant : deux coûts en vigueur le même jour laisseraient le choix au hasard | conséquences: Coût daté ajouté ; Sans déclaration signée, il est enregistré « À justifier » et inutilisable pour un reçu ; Un coût supérieur ou égal au prix public est accepté ET signalé

## UC-BKO-57
Nom: Enregistrer une cession de lots
Acteur concerné: Administrateur·ice
Préconditions: L'administrateur·ice est authentifié·e et a accès au Back-Office. Le ou la donateur·ice a une convention « Active » et des catégories de lots définies.
Déclencheur: L'administrateur·ice reçoit les lots du ou de la donateur·ice (e-mail et bordereau) et clique sur « Nouvelle cession ».
Règles métier: • Une cession n'est possible que si la convention-cadre est « Active » à la date de cession. ; • Chaque lot porte : catégorie, cas de figure, code, période de validité, date de cession, coût de revient figé. ; • L'accusé de réception envoyé au ou à la donateur·ice prouve la réalité, la date et la quantité des lots acceptés. ; • Les lots doivent être cédés avant la date du tirage auquel ils sont affectés.
Exceptions / cas alternatifs: • A1, convention absente ou expirée : le système bloque la cession et renvoie vers UC-BKO-55. ; • A2, nombre de codes différent du nombre de lots, ou code en double : le système bloque et signale l'écart. ; • A3, cas de figure « Coût à justifier » : la cession est enregistrée mais signalée « non valorisable » tant que le coût n'est pas justifié.
Postconditions: • Les lots sont « Disponibles » avec leur date de cession et leur coût figé. ; • Le ou la donateur·ice a reçu l'accusé de réception.
ÉTAPES
L'administrateur·ice clique sur « Nouvelle cession » → Le système affiche le formulaire de cession [] tables: — op: — (côté client) : le formulaire de cession
L'administrateur·ice saisit la cession → Le système demande : date de cession, nombre de lots par catégorie et cas de figure, codes, période de validité [La date de cession est celle de la remise effective] tables: — op: — (côté client) : contrôle de forme avant l'envoi — date, no
L'administrateur·ice joint le bordereau du ou de la donateur·ice → Le système vérifie que le nombre de codes correspond au nombre de lots [Codes uniques] tables: — op: — (côté serveur, dans recordDonation) : le nombre de codes d
L'administrateur·ice valide la cession → Le système enregistre les lots au statut « Disponible » et fige le coût de revient applicable [Coût en vigueur à la date de cession] tables: donations ; prizes ; prize_cases ; cost_prices op: POST /framework-agreements/{id}/donations ; recordDonation
Le système envoie l'accusé de réception → Le système envoie au ou à la donateur·ice un e-mail d'accusé de réception (date, nombre de lots, période de validité) [Preuve de la réalité et de la date du don] tables: — op: — (côté serveur) : l'accusé de réception part par e-mail — l
API
- POST /framework-agreements/{id}/donations | accès: Bearer ; Back-office | erreurs: 409 convention non active à la date de cession ; 409 écart ou doublon dans les codes, en nommant le code | conséquences: Cession enregistrée ; UN CODE PAR LOT, et chaque lot naît avec son coût de revient FIGÉ à la date de cession ; Un cas de figure « coût à justifier » n'empêche pas la cession : elle est signalée « non valorisable » ; Accusé de réception au·à la donateur·ice, qui FAIT PREUVE de la réalité, de la date et de la quantité — il porte une URL signée, jamai

## UC-BKO-63
Nom: Consulter le procès-verbal d'un tirage au sort
Acteur concerné: Administrateur·ice
Préconditions: L'administrateur·ice est authentifié·e et a accès au Back-Office. Le tirage au sort est clos (UC-GAM-07, L5).
Déclencheur: L'administrateur·ice ouvre un tirage au sort clos.
Règles métier: • Le tirage au sort est décrit dans L5 (UC-GAM-05 à UC-GAM-07), qui fait foi ; le PV est produit à sa clôture. ; • Le procès-verbal n'est pas modifiable. ; • Les gagnant·es sont identifié·es par leur ID user dans l'export. ; • Le PV sert de « relevé du tirage et des lots attribués » pour le dossier fiscal.
Exceptions / cas alternatifs: • A1, tirage non encore clos : le PV n'est pas disponible.
Postconditions: • Le PV est consulté ou exporté. ; • L'export est tracé.
ÉTAPES
L'administrateur·ice ouvre un tirage au sort clos → Le système affiche le procès-verbal : date-heure effective, période, participant·es, tickets, ordre de tirage, lots, gagnant·es, empreinte [Lecture seule] tables: draws ; draw_tickets ; users ; prizes op: GET /draws/{id}/minutes ; getDrawMinutes
L'administrateur·ice consulte le sort des lots → Le système affiche pour chaque lot : attribué, utilisé, non utilisé, remis à disposition [] tables: — op: — (côté serveur, calculé à la lecture) : le sort de chaque l
L'administrateur·ice exporte le PV (PDF) → Le système génère le PDF du procès-verbal [Pièce du dossier fiscal du ou de la donateur·ice] tables: data_export_requests ; draws op: POST /draws/{id}/minutes/exports ; requestDrawMinutesExport
Le système trace l'export → Le système enregistre qui a exporté et quand [Tout export est tracé] tables: — op: — (côté serveur, dans requestDrawMinutesExport) : qui export
API
- GET /draws/{id}/minutes | accès: Bearer ; Back-office | erreurs: 404 tant que le tirage n'est pas clos : un PV partiel attesterait un tirage qui n'a pas eu lieu | conséquences: — lecture seule
- POST /draws/{id}/minutes/exports | accès: Bearer ; Back-office | erreurs: 403 compte de l'application ; 404 tirage inconnu | conséquences: Export du procès-verbal en PDF ou CSV demandé ; L'EXPORT EST TRACÉ : le PV nomme des lots attribués et sert de pièce justificative ; Travail de fond : la réponse est 202 et porte l'avancement ; Fichier mis à disposition par URL signée, à usage unique et valable 24 h — il ne traverse jamais l'API (ADR 0016)

## UC-BKO-64
Nom: Préparer le reçu fiscal
Acteur concerné: Administrateur·ice
Préconditions: L'administrateur·ice est authentifié·e et a accès au Back-Office. Une demande de reçu est « Demandée » : don de lots (convention-cadre) ou note de défiscalisation demandée par un commerce (UC-COM-10, L6).
Déclencheur: L'administrateur·ice ouvre une demande de reçu fiscal.
Règles métier: • Don de lots : valeur du don = Σ (nombre de lots cédés par cas de figure × coût de revient unitaire en vigueur à la date de cession). ; • Note demandée par un commerce (UC-COM-10, L6, qui fait foi) : valeur = coût unitaire déclaré × nombre de dotations accordées dans l'année ; les transactions annulées sont exclues. ; • La valeur repose sur le coût déclaré par le ou la donateur·ice ou le commerce, jamais sur le prix public. ; • Le dossier joint : convention-cadre, cessions et accusés de réception, déclarations signées de coût de revient, PV des tirages, ou relevé des transactions validées du commerce. ; • Le reçu ne peut pas être préparé tant que l'éligibilité mécénat n'est pas activée (UC-BKO-67).
Exceptions / cas alternatifs: • A1, éligibilité mécénat non activée : le système bloque et affiche « Reçu impossible : éligibilité non validée ». ; • A2, coût « à justifier » : le système exclut les lots concernés et les liste ; l'administrateur·ice peut attendre la justification (UC-BKO-56). ; • A3, incohérence relevée : l'administrateur·ice passe la demande « En attente d'explication » et contacte le ou la donateur·ice.
Postconditions: • Le reçu est pré-rempli et « À signer ». ; • Le ou la signataire est notifié·e.
ÉTAPES
L'administrateur·ice ouvre la demande → Le système vérifie les conditions : éligibilité mécénat active, convention-cadre active à chaque date de cession, coûts de revient justifiés [Toutes les conditions sont bloquantes] tables: tax_receipts ; donors ; framework_agreements ; patronage_eligibility op: GET /tax-receipts/{id} ; getTaxReceipt
Le système calcule la valeur du don → Le système calcule, par catégorie et cas de figure : nombre de lots cédés × coût de revient unitaire, puis le total [Lots utilisés ou non : tous les lots cédés comptent] tables: — op: — (côté serveur, calculé à la lecture) : la valeur du don es
Le système pré-remplit le reçu → Le système pré-remplit le modèle 2041-MEC-SD : donateur·ice, nature du don (en nature), dates de cession, montant [Statut « À signer »] tables: tax_receipts ; donations ; cost_prices op: POST /tax-receipts/{id}/preparation ; prepareTaxReceipt
L'administrateur·ice contrôle le dossier → Le système affiche le détail : cessions, accusés de réception, déclarations de coût, PV des tirages [] tables: — op: — (côté client) : prepareTaxReceipt a renvoyé le dossier — c
L'administrateur·ice soumet à la signature → Le système passe le reçu à « À signer » et notifie le ou la signataire [] tables: — op: — (côté serveur, dans prepareTaxReceipt) : le reçu passe à «
API
- GET /tax-receipts/{id} | accès: Bearer ; Back-office, et le commerce pour son propre reçu | erreurs: 403 autre commerce ; 404 reçu inconnu | conséquences: — lecture seule
- POST /tax-receipts/{id}/preparation | accès: Bearer ; Back-office | erreurs: 409 éligibilité au mécénat non activée : « Reçu impossible : éligibilité non validée » — le verrou le plus important du lot ; 409 reçu déjà signé : il n'est plus modifiable | conséquences: Valeur du don calculée par le SERVEUR, dossier rassemblé, reçu placé « À signer » ; Les lots au coût « À justifier » sont EXCLUS et listés, le reçu est préparé sans eux

## UC-BKO-65
Nom: Valider et signer le reçu fiscal
Acteur concerné: Super administrateur·ice (signataire habilité·e de l'association)
Préconditions: Le ou la super administrateur·ice est authentifié·e. Un reçu est « À signer ».
Déclencheur: Le ou la signataire ouvre un reçu « À signer ».
Règles métier: • Seul·e un·e signataire habilité·e de l'association valide et signe. ; • Chaque reçu a un numéro d'ordre unique et continu par année. ; • Un reçu émis n'est plus modifiable : une erreur se corrige par annulation et nouveau reçu, tous deux tracés. ; • Le reçu atteste un don reconnu éligible ; il ne garantit pas la réduction d'impôt du ou de la donateur·ice.
Exceptions / cas alternatifs: • A1, refus du ou de la signataire : il ou elle saisit un motif et le reçu revient « À préparer » (UC-BKO-64). ; • A2, échec d'envoi : le reçu reste « Signé, à envoyer » et l'erreur est affichée. ; • A3, annulation d'un reçu émis : motif obligatoire ; le reçu passe « Annulé » dans le registre.
Postconditions: • Le reçu est signé, numéroté, envoyé et inscrit au registre.
ÉTAPES
Le ou la signataire ouvre le reçu « À signer » → Le système affiche le reçu pré-rempli et le dossier justificatif [] tables: tax_receipts ; donations ; prizes op: GET /tax-receipts/{id} ; getTaxReceipt
Le ou la signataire valide la valeur → Le système demande une confirmation explicite de la valeur [Engagement de l'association (art. 1740 A du CGI)] tables: — op: — (côté client) : la confirmation explicite de la valeur
Le ou la signataire signe → Le système attribue un numéro d'ordre unique, génère le PDF signé et l'archive [Numérotation continue par année, ex. 2026-0001] tables: tax_receipts ; users op: POST /tax-receipts/{id}/signature ; signTaxReceipt
Le système envoie le reçu → Le système envoie le PDF au ou à la donateur·ice par e-mail et passe la demande à « Émis » [] tables: — op: — (côté serveur, dans signTaxReceipt) : le PDF part par e-ma
Le système inscrit le reçu au registre → Le système ajoute le reçu au registre (numéro, date, donateur·ice, montant) [Registre en ajout seul] tables: — op: — (côté serveur) : le registre EST la table des reçus — list
API
- GET /tax-receipts/{id} | accès: Bearer ; Back-office, et le commerce pour son propre reçu | erreurs: 403 autre commerce ; 404 reçu inconnu | conséquences: — lecture seule
- POST /tax-receipts/{id}/signature | accès: Bearer ; Super administrateur·ice seulement — 403 pour un·e admin | erreurs: 403 compte administrateur·ice ; 409 reçu déjà émis : il n'est plus modifiable | conséquences: LE NUMÉRO D'ORDRE EST ATTRIBUÉ ICI, unique et continu par année (2026-0001, 2026-0002) : un reçu refusé n'en consomme aucun, et le numéro n'est jamais réattribué ; Reçu inscrit au registre et envoyé ; Si l'envoi échoue, il reste signé et numéroté, sentAt absent — état « Signé, à envoyer » : on relance l'envoi, on ne resigne pas

## UC-BKO-66
Nom: Consulter le registre des reçus et préparer la déclaration annuelle
Acteur concerné: Administrateur·ice
Préconditions: L'administrateur·ice est authentifié·e et a accès au Back-Office.
Déclencheur: L'administrateur·ice ouvre le « Registre des reçus fiscaux ».
Règles métier: • Le registre est en ajout seul. ; • La synthèse annuelle donne le nombre de reçus émis et les montants correspondants. ; • Les reçus annulés restent visibles mais sont exclus des totaux.
Exceptions / cas alternatifs: • A1, aucun reçu sur l'année : le système affiche « Aucun reçu émis » et l'export n'est pas proposé.
Postconditions: • La synthèse annuelle est disponible. ; • L'export est tracé.
ÉTAPES
L'administrateur·ice ouvre le registre → Le système affiche les reçus : numéro, date, donateur·ice, montant, statut [Lecture seule] tables: tax_receipts ; donors op: GET /tax-receipts ; listTaxReceiptRegister
L'administrateur·ice choisit une année → Le système calcule le nombre de reçus émis et le montant total [Reçus annulés exclus des totaux] tables: tax_receipts op: GET /tax-receipts/annual-summary ; getTaxReceiptAnnualSummar
L'administrateur·ice exporte la synthèse → Le système génère la synthèse annuelle (CSV et PDF) [Sert à la déclaration annuelle (art. 222 bis du CGI)] tables: data_export_requests ; tax_receipts op: POST /tax-receipts/exports ; requestTaxReceiptRegisterExport
Le système trace l'export → Le système enregistre qui a exporté et quand [Tout export est tracé] tables: — op: — (côté serveur, dans requestTaxReceiptRegisterExport) : qui
API
- GET /tax-receipts | accès: Bearer ; Back-office | erreurs: 403 compte de l'application | conséquences: — lecture seule
- GET /tax-receipts/annual-summary | accès: Bearer ; Back-office | erreurs: 403 compte de l'application | conséquences: — lecture seule
- POST /tax-receipts/exports | accès: Bearer ; Back-office | erreurs: 403 compte de l'application | conséquences: Export du registre d'une année en CSV ou PDF demandé ; L'export est tracé : c'est une pièce qui part chez un comptable ou à l'administration ; Travail de fond : la réponse est 202 et porte l'avancement ; Fichier mis à disposition par URL signée, à usage unique et valable 24 h — il ne traverse jamais l'API (ADR 0016)

## UC-BKO-67
Nom: Activer l'éligibilité au mécénat
Acteur concerné: Super administrateur·ice
Préconditions: Le ou la super administrateur·ice est authentifié·e.
Déclencheur: Le ou la super administrateur·ice ouvre « Paramètres › Mécénat ».
Règles métier: • Par défaut, l'éligibilité est « Non validée » : aucun reçu fiscal ne peut être préparé (décision de gestion de la note de cadrage). ; • L'activation exige un rescrit ou un avis juridique couvrant le mécanisme précis (billets redistribués aux bénévoles). ; • La désactivation bloque immédiatement les nouveaux reçus ; les reçus déjà émis restent au registre.
Exceptions / cas alternatifs: • A1, pièce absente : le système bloque l'activation. ; • A2, désactivation : le ou la super administrateur·ice saisit un motif ; l'état repasse « Non validée ».
Postconditions: • L'éligibilité est « Validée » (ou « Non validée ») avec ses pièces. ; • L'action est tracée.
ÉTAPES
Le ou la super administrateur·ice ouvre « Paramètres › Mécénat » → Le système affiche l'état : « Non validée » par défaut [Reçus bloqués tant que « Non validée »] tables: patronage_eligibility op: GET /patronage-eligibility ; getPatronageEligibility
Le ou la super administrateur·ice joint les pièces → Le système demande : rescrit ou avis juridique, date de validation, périmètre validé (dons de lots redistribués aux bénévoles) [Pièce obligatoire] tables: — op: — (côté client) : les pièces se joignent dans l'écran et par
Le ou la super administrateur·ice active → Le système passe l'éligibilité à « Validée » et débloque la préparation des reçus [] tables: patronage_eligibility op: PUT /patronage-eligibility ; setPatronageEligibility
Le système trace l'activation → Le système enregistre l'auteur·ice, la date et les pièces [Toute action est tracée] tables: — op: — (côté serveur, dans setPatronageEligibility) : l'auteur·ic
API
- GET /patronage-eligibility | accès: Bearer ; Back-office — tout·e admin la lit | erreurs: 403 compte de l'application | conséquences: — lecture seule
- PUT /patronage-eligibility | accès: Bearer ; Super administrateur·ice seulement — 403 pour un·e admin | erreurs: 400 activation sans le rescrit ou l'avis juridique, sa date et son périmètre ; 403 compte administrateur·ice | conséquences: Activation : les reçus fiscaux peuvent être préparés ; Désactivation : BLOQUE IMMÉDIATEMENT les nouveaux reçus, motif obligatoire ; Les reçus déjà émis restent au registre : ils ont été signés sous une éligibilité valide

## UC-BKO-70
Nom: Consulter et filtrer les tickets
Acteur concerné: Administrateur·ice
Préconditions: L'administrateur·ice est authentifié·e et a accès au Back-Office.
Déclencheur: L'administrateur·ice ouvre la page « Tickets ».
Règles métier: • Statuts d'un ticket : « Non traité », « Traité », « Publié », « Dépublié », « Doublon », « Hors sujet ». ; • Un ticket arrive au statut « Non traité » (UC-FAQ-03). ; • Il n'y a pas d'attribution : tout·e administrateur·ice peut traiter, publier ou classer n'importe quel ticket. ; • Un ticket « Non traité » depuis plus d'un mois est affiché en priorité. Il n'y a ni délai de réponse cible ni compteur au tableau de bord. ; • Filtres : date, auteur·rice et statut. Pas de recherche par mot-clé. ; • Si l'auteur·rice a supprimé son compte, son nom est remplacé par « Compte supprimé » et aucun mail ne peut lui être envoyé. ; • Le nom de l'administrateur·ice qui a répondu est toujours affiché au Back-Office.
Exceptions / cas alternatifs: A1, aucun résultat : le système affiche « Aucun ticket ne correspond » et propose d'effacer les filtres. ; A2, compte supprimé : le ticket reste consultable, avec « Compte supprimé » à la place du nom.
Postconditions: • La liste reflète les filtres choisis. ; • Aucune donnée n'est modifiée.
ÉTAPES
L'administrateur·ice ouvre la page « Tickets » → Le système affiche les tickets : #numéro, sujet, auteur·rice, date et statut. Les tickets « Non traité » depuis plus d'un mois sont affichés en premier, puis les autres du plus récent au plus ancien [Message « Aucun ticket » si la liste est vide] tables: — op: — ÉCART : aucune opération ne liste les tickets de support. 
L'administrateur·ice filtre par date, auteur·rice ou statut → Le système n'affiche que les tickets correspondant aux filtres [Les filtres se cumulent ; pas de recherche par mot-clé] tables: — op: — ÉCART : la recherche (n°, sujet, message, nom, e-mail) et 
L'administrateur·ice choisit un·e utilisateur·ice → Le système affiche toutes les demandes faites par cette personne [Vue par utilisateur·ice] tables: — op: — ÉCART : aucune opération ne lit un ticket. Le fil complet 
L'administrateur·ice ouvre un ticket → Le système affiche le détail : #numéro, sujet, message, auteur·rice, date, statut et, s'il a été traité, la réponse, l'administrateur·ice qui a répondu, la date de réponse et l'historique [Actions proposées selon le statut (UC-BKO-73 à 76)] tables: — op: — (côté serveur, dans la lecture du ticket, absente du contr
API: aucune

## UC-BKO-73
Nom: Traiter un ticket (répondre sans publier)
Acteur concerné: Administrateur·ice
Préconditions: L'administrateur·ice est authentifié·e et a accès au Back-Office. Le ticket est au statut « Non traité ».
Déclencheur: L'administrateur·ice choisit « Traiter » sur un ticket « Non traité ».
Règles métier: • La réponse est obligatoire et fait 1000 caractères maximum. ; • Une fois envoyée, la réponse ne peut plus être modifiée. ; • Un ticket « Traité » peut être publié plus tard (UC-BKO-75). ; • Le mail part d'une adresse no-reply, sans lien ; il indique qu'il ne sert à rien d'y répondre et donne l'adresse de suivi (à définir) à utiliser avec le #numéro. ; • Toute action est tracée, avec le nom de l'administrateur·ice.
Exceptions / cas alternatifs: A1, réponse vide ou trop longue : le système refuse et indique le problème. ; A2, échec de l'envoi du mail ou erreur : le système affiche un toaster d'erreur ; le ticket reste « Non traité » et rien n'est enregistré. ; A3, compte supprimé : le système prévient qu'aucun mail ne sera envoyé ; si l'administrateur·ice confirme, le ticket passe à « Traité » sans mail. ; A4, annulation : le ticket reste « Non traité ».
Postconditions: • Le ticket est « Traité » et sa réponse est enregistrée. ; • L'auteur·rice a reçu la réponse par mail (sauf compte supprimé). ; • L'action est tracée.
ÉTAPES
L'administrateur·ice choisit « Traiter » → Le système affiche le sujet, le message et la zone de réponse [] tables:  op: 
L'administrateur·ice saisit la réponse → Le système vérifie que la réponse est renseignée et ne dépasse pas 1000 caractères [La réponse peut renvoyer vers une FAQ en citant son #numéro] tables:  op: 
L'administrateur·ice valide → Le système envoie le mail no-reply à l'adresse du compte : #numéro, question et réponse, sans lien, avec la mention de ne pas répondre et l'adresse de suivi [Échec d'envoi : voir A2] tables:  op: 
Le système enregistre le traitement → Le système passe le ticket à « Traité » et enregistre la réponse, l'administrateur·ice et la date [Action tracée] tables:  op: 
Le système confirme → Le système affiche un message de confirmation [] tables:  op: 
API: aucune

## UC-BKO-74
Nom: Traiter et publier un ticket
Acteur concerné: Administrateur·ice
Préconditions: L'administrateur·ice est authentifié·e et a accès au Back-Office. Le ticket est au statut « Non traité ».
Déclencheur: L'administrateur·ice choisit « Traiter et publier » sur un ticket « Non traité ».
Règles métier: • La publication est immédiate, sans brouillon. ; • L'administrateur·ice peut reformuler le sujet et la question avant publication ; le mail le précise. ; • La FAQ publiée n'affiche ni l'auteur·rice ni l'administrateur·ice, seulement « Réponse apportée par l'administrateur ». Le Back-Office garde l'auteur·rice et l'administrateur·ice. ; • La réponse fait 1000 caractères maximum ; une fois publiée, elle ne se modifie qu'après dépublication (UC-BKO-44). ; • Mail no-reply, sans lien, avec la mention de ne pas répondre et l'adresse de suivi (à définir). ; • Toute action est tracée.
Exceptions / cas alternatifs: A1, champ vide ou réponse trop longue : le système refuse et indique le champ à corriger. ; A2, échec de l'envoi du mail ou erreur : le système affiche un toaster d'erreur ; le ticket reste « Non traité » et rien n'est publié. ; A3, compte supprimé : le système prévient qu'aucun mail ne sera envoyé ; si l'administrateur·ice confirme, le ticket est publié sans mail. ; A4, annulation : le ticket reste « Non traité ».
Postconditions: • Le ticket est « Publié » et visible comme FAQ dans l'application. ; • L'auteur·rice a reçu le mail de publication (sauf compte supprimé). ; • L'action est tracée.
ÉTAPES
L'administrateur·ice choisit « Traiter et publier » → Le système affiche le sujet et la question préremplis et modifiables, et la zone de réponse [Le nom de l'auteur·rice n'est jamais repris] tables:  op: 
L'administrateur·ice reformule si besoin le sujet ou la question et saisit la réponse → Le système vérifie que le sujet, la question et la réponse sont renseignés et que la réponse ne dépasse pas 1000 caractères [La même réponse sert pour le mail et pour la FAQ] tables:  op: 
L'administrateur·ice valide → Le système envoie le mail no-reply : #numéro, question et réponse, sans lien, en précisant que la question est publiée dans la FAQ sans citer son auteur·rice et qu'elle a pu être reformulée [Échec d'envoi : voir A2] tables:  op: 
Le système publie la FAQ → Le système passe le ticket à « Publié », enregistre la réponse, l'administrateur·ice et la date ; la FAQ apparaît dans l'application (UC-FAQ-04) [Publication immédiate ; action tracée] tables:  op: 
Le système confirme → Le système affiche un message de confirmation [La FAQ peut être dépubliée ensuite (UC-BKO-45)] tables:  op: 
API: aucune

## UC-BKO-75
Nom: Publier un ticket déjà traité
Acteur concerné: Administrateur·ice
Préconditions: L'administrateur·ice est authentifié·e et a accès au Back-Office. Le ticket est au statut « Traité ».
Déclencheur: L'administrateur·ice choisit « Publier » sur un ticket « Traité ».
Règles métier: • Seul un ticket « Traité » peut être publié de cette façon. ; • La réponse publiée est celle déjà envoyée ; elle n'est pas modifiable ici. ; • L'administrateur·ice peut reformuler le sujet et la question ; le mail le précise. ; • La publication est immédiate et la FAQ ne cite pas d'auteur·rice. ; • Toute action est tracée.
Exceptions / cas alternatifs: A1, champ vide : le système refuse et indique le champ à compléter. ; A2, échec de l'envoi du mail ou erreur : le système affiche un toaster d'erreur ; le ticket reste « Traité » et rien n'est publié. ; A3, compte supprimé : le système prévient qu'aucun mail ne sera envoyé ; si l'administrateur·ice confirme, le ticket est publié sans mail. ; A4, annulation : le ticket reste « Traité ».
Postconditions: • Le ticket est « Publié » et visible comme FAQ dans l'application. ; • L'auteur·rice a été prévenu·e par mail (sauf compte supprimé). ; • L'action est tracée.
ÉTAPES
L'administrateur·ice choisit « Publier » → Le système affiche le sujet et la question modifiables, et la réponse déjà envoyée [La réponse n'est pas modifiable] tables:  op: 
L'administrateur·ice reformule si besoin le sujet ou la question → Le système vérifie que le sujet et la question sont renseignés [] tables:  op: 
L'administrateur·ice valide → Le système envoie le mail no-reply indiquant que la question est maintenant publiée dans la FAQ, sans citer son auteur·rice, avec la question et la réponse [Échec d'envoi : voir A2] tables:  op: 
Le système publie la FAQ → Le système passe le ticket à « Publié » ; la FAQ apparaît dans l'application (UC-FAQ-04) [Action tracée] tables:  op: 
Le système confirme → Le système affiche un message de confirmation [] tables:  op: 
API: aucune

## UC-BKO-76
Nom: Classer un ticket en doublon ou hors sujet
Acteur concerné: Administrateur·ice
Préconditions: L'administrateur·ice est authentifié·e et a accès au Back-Office. Le ticket est au statut « Non traité ».
Déclencheur: L'administrateur·ice choisit « Doublon » ou « Hors sujet » sur un ticket « Non traité ».
Règles métier: • L'administrateur·ice décide de prévenir ou non l'utilisateur·ice, pour un doublon comme pour un hors sujet. ; • Le message est un texte libre de 1000 caractères maximum. ; • Un ticket « Doublon » ou « Hors sujet » ne revient jamais à « Non traité ». ; • Un ticket « Doublon » peut être supprimé définitivement (A3), sans mail. ; • Toute action est tracée.
Exceptions / cas alternatifs: A1, case cochée et message vide ou trop long : le système refuse et indique le problème. ; A2, échec de l'envoi du mail ou erreur : le système affiche un toaster d'erreur ; le ticket reste « Non traité ». ; A3, suppression d'un doublon : sur un ticket « Doublon », l'administrateur·ice choisit « Supprimer » et confirme ; le ticket est supprimé définitivement, aucun mail n'est envoyé et la suppression est tracée. ; A4, compte supprimé : la case « Prévenir » n'est pas proposée. ; A5, annulation : le ticket reste « Non traité ».
Postconditions: • Le ticket est « Doublon » ou « Hors sujet » (ou supprimé, pour un doublon). ; • L'utilisateur·ice a été prévenu·e si la case était cochée. ; • L'action est tracée.
ÉTAPES
L'administrateur·ice choisit « Doublon » ou « Hors sujet » → Le système affiche la case « Prévenir l'utilisateur·ice par mail » et une zone de message libre [] tables:  op: 
L'administrateur·ice coche ou non la case et, s'il ou elle prévient, rédige le message → Si la case est cochée, le système vérifie que le message est renseigné et ne dépasse pas 1000 caractères [Pour un doublon, le message peut renvoyer vers une FAQ en citant son #numéro] tables:  op: 
L'administrateur·ice valide → Si la case est cochée, le système envoie le mail no-reply : #numéro, question et message, sans lien, avec la mention de ne pas répondre et l'adresse de suivi [Aucun mail si la case n'est pas cochée] tables:  op: 
Le système enregistre le classement → Le système passe le ticket à « Doublon » ou « Hors sujet » et enregistre l'administrateur·ice, la date et le message éventuel [Action tracée] tables:  op: 
Le système confirme → Le système affiche un message de confirmation [] tables:  op: 
API: aucune