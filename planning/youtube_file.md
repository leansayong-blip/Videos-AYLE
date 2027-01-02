> **AYLE&CO (Leans, 31/12)** : 1 envoi par jour reserve a Ayle&Co (file B), et description passee dans outils/desc_ayleco.py (liens chaine principale, TikTok, Instagram), UNIQUEMENT sur Ayle&Co. Voir PIPELINE.md « YOUTUBE AYLE&CO : CHAINE SECONDAIRE ».

> **AVANT CHAQUE ENVOI (Leans, 26/12)** : les brouillons deja crees peuvent contenir une phrase sur l'IA. Lire le brouillon (vidiq_social_post_draft_get), passer son texte dans `python3 outils/check_mentions.py`, retirer la phrase avec vidiq_social_post_draft_update si besoin, puis publier avec la NOUVELLE revision.

> MUSIQUES PRO : version complete seulement, EN DIFFERE, apres tous les autres themes (aucun envoi reserve), TheOne puis bas de la file B (Ayle&Co). Jamais les chansons creees avant le 29/12/2026.

> RESERVE : 6 envois EJAY NEWTON du 01/01 au 14/01, voir la section PRIORITAIRE plus bas.

> RESERVE : 5 envois « Je ne le savais pas » (Remix) du 02/01 au 10/01, voir la section PRIORITAIRE plus bas.

# YouTube : TheOne prioritaire, Ayle&Co en differe (decision de Leans le 21/11, 23:18)
Quota vidIQ gratuit : 3 envois YouTube par jour AU TOTAL (toutes chaines), remise a zero 09:00 Paris.
Regle : chaque jour, les envois servent dans cet ordre :
 1) TheOne : les videos du jour (ex. lundi avec Liam = 3 sur TheOne, 0 sur Ayle&Co) ;
 2) TheOne : le retard TheOne (file A ci-dessous, la plus ancienne d'abord) ;
 3) Ayle&Co : la file B, la plus ancienne d'abord (Ayle&Co recoit TOUTES les videos de TheOne, en retard).
Envois faits UNIQUEMENT par la tache de 09:05, sur les creneaux 17:00 (jour meme), 03:00 et 09:00 (lendemain) (un seul envoi par creneau, publishAt obligatoire, voir PIPELINE.md « YOUTUBE : JAMAIS PLUSIEURS VIDEOS A LA MEME HEURE »).
Une video n'est jamais envoyee deux fois sur la meme chaine. A chaque envoi, retirer la ligne de la file et pousser ce fichier.
Pour une destination YouTube absente d'un post vidIQ : l'ajouter avec vidiq_social_post_draft_update (title, text, tags, privacyStatus public), puis publier ce publicationId.

## Journal
- 22/11 09:06 : TheOne = Elie (sortie immediate), Humour « connait le chemin » (10:00), Motivation « Personne ne viendra te sauver » (16:00). Quota du jour utilise. Ayle&Co : rien (file B).

- 23/11 09:07 : 3 envois TheOne faits (quota du 23 utilise) : Liam ep1 public 09:20 (DC8qFdwR4OM), v49 Biblique public 12:00 (jNsoeNYEEiM), v50 Storytime public 16:00 (DPY4ujAxU3o).

- 23/11 14:47 : v51 Biblique (24/11 05:00) creee sur TheOne (publication f095ff65-d8f8-4410-bdac-d2705190508f, brouillon). Envois du 24/11 apres 09:00 : 1) v51 TheOne, 2) file A n°1, 3) file A n°2 (pas de video 16:00 le 24/11).

- 24/11 14:52 (tache 14:47, AVANT la nouvelle regle de 15:21) : 3 envois TheOne immediats, sans publishAt : v51 Matthieu 6:34 (BKzk0y2zviE), Humour « lundi vs vendredi » (KcKkPY1S4NU), Motivation « Le bon moment n'existe pas » (nBzgp__2tu4). Quota du 24 utilise. Les 3 sont sorties a la meme heure (erreur signalee par Leans, regle corrigee).

- 25/11 09:10 : 3 envois TheOne programmes (quota du 25 utilise), publics a l'heure : v53 Histoire Vraie Popov 25/11 17:00 (9h00tUsRMdI), v52 Biblique Josue 1:9 26/11 03:00 (HR0HIpfDpdY), Apocalypse 21:4 corrigee 26/11 09:00 (j6WXMpI61F4 ; controle langue v45 refait le 25/11 : 0/8/16 s [fr]). File A vide. Prochain envoi : file B n°1 (sauf nouvelles videos TheOne).

- 26/11 et 27/11 09:05 : taches non executees (limite d'utilisation).
- 27/11 21:45 (demande de Leans) : 3 envois Ayle&Co Apocalypse 21:4, Elie, Humour « connait le chemin ». ATTENTION : partis sans publishAt, publics tous les 3 a 21:36 (constate le 27/11 22:05), pas a 22:00/23:00/23:45. Quota du 27 utilise.
- 28/11 09:08 : 3 envois programmes (quota du 28 utilise), creneaux fixes 17:00/03:00/09:00 de la tache (et non 09:30/13:00 de la consigne du 27/11) : v54 Lamentations 3:22-23 TheOne 28/11 17:00 (PT-jbQ7f6Pk), v55 Mincemeat TheOne 29/11 03:00 (tufGrFNh9Vc), Humour « Moi lundi vs moi vendredi » Ayle&Co 29/11 09:00 (HwCc8dXqGSA, publication 020bb54d-a544-4c79-8de7-574fe69720a4). Prives jusqu'a l'heure (introuvables publiquement a 09:09).

- 28/11 14:47 : 3 videos ajoutees en brouillon (aucun envoi YouTube par cette tache).

- 29/11 09:08 : 3 envois TheOne programmes (quota du 29 utilise), publics a l'heure : v57 We The People Weekly France n°1 29/11 19:00 (NjVhC7mgYZ4), v58 Liam ep2 30/11 05:55 (OGpcLQE_uik), v56 Abraham Genese 15:5 30/11 09:00 (pN-B4T3LV8I). Controle langue deja fait (fr). Prochain envoi : video americaine thème 7 (lundi 13:00), puis file B n°2.

- 29/11 14:47 : v59 (USA) et v60 (Biblique) ajoutees en brouillon (aucun envoi YouTube par cette tache).

- 30/11 09:10 : 3 envois programmes (quota du 30 utilise), publics a l'heure : v59 We The People Weekly USA n°1 TheOne 30/11 13:00 (thBh2mMhMUo ; langue [en] OK), v60 Psaume 46 TheOne 01/12 03:00 (zUgTyaJd748 ; [fr] OK), Motivation « Le bon moment n'existe pas » Ayle&Co 01/12 09:00 (VTfmauC5JpE, publication 694d48c8-a345-4c19-9b96-e13328e85338 ; controle langue v43 fait le 30/11 : 0/8 s [fr]). Prochain envoi : file B n°6.

- 30/11 14:47 : v61 (Biblique 01/12) ajoutee en brouillon (aucun envoi YouTube par cette tache).

- 01/12 09:10 : 3 envois programmes (quota du 01/12 utilise) : v61 Philippiens 4:13 TheOne 01/12 17:00 (P_cWKjnuBUY ; [fr] OK), Motivation « Personne ne viendra te sauver » Ayle&Co 02/12 03:00 (vV7fFN2dEuc, publication 50b6a891 ; [fr] controle 21/11), Liam ep1 v48 Ayle&Co 02/12 09:00 (jwIXatV5rUw, publication a7efed3d ; [fr] controle 22/11). Prochain envoi : nouvelles videos TheOne, sinon file B n°8.

- 01/12 14:47 : v62 (Biblique 02/12) ajoutee en brouillon (aucun envoi YouTube par cette tache).

- 02/12 09:08 : 3 envois programmes (quota du 02/12 utilise) : v62 Michee 7:8 TheOne 02/12 17:00 (PE1kcN42u_4 ; [fr] OK), Biblique v49 Esaie 40:31 Ayle&Co 03/12 03:00 (qU3t0B1YB6c, publication a4dd0162 ; [fr] controle 22/11), Storytime v50 42 000 $ Ayle&Co 03/12 09:00 (Cf2TpNQqiq0, publication 94ec2e08 ; [fr] controle 22/11). Prochain envoi : nouvelles videos TheOne, sinon file B n°10.
- 02/12 14:47 : v63 (Biblique 03/12) ajoutee en brouillon (aucun envoi YouTube par cette tache).

- 03/12 09:10 : 3 envois programmes (quota du 03/12 utilise) : v63 Ecclesiaste 3:11 TheOne 03/12 17:00 (FNYLT12WebQ ; [fr] OK 02/12), Biblique v51 Matthieu 6:34 Ayle&Co 04/12 03:00 (Jh8bnIYFclw, publication 46aed010 ; [fr] controle 24/11), Biblique v52 Josue 1:9 Ayle&Co 04/12 09:00 (nKiZ6RAH738, publication ddb56853 ; [fr] controle 25/11). Prochain envoi : nouvelles videos TheOne, sinon file B n°12.
- 03/12 14:47 : v64 (Biblique 04/12) ajoutee en brouillon (aucun envoi YouTube par cette tache).
- 04/12 14:47 : v65 (Biblique 05/12) ajoutee en brouillon (aucun envoi YouTube par cette tache).
- 04/12 18:35 (tache de 09:05 executee en retard, le creneau 17:00 du 04/12 etait deja passe : 2 envois au lieu de 3) : v64 Luc 17:17 TheOne 05/12 03:00 (9xLApxhkNnQ ; [fr] OK 03/12), v65 Genese 33:4 TheOne 05/12 09:00 (aCKRxtCYIBo ; [fr] OK 04/12). Prives jusqu'a l'heure. Prochain envoi : nouvelles videos TheOne, sinon file B n°12.
- 05/12 14:47 : v66 (Liam ep3), v67 (Biblique 06/12) et v68 (France n°2) ajoutees en brouillon (aucun envoi YouTube par cette tache).
- 05/12 09:07 : 3 envois Ayle&Co programmes (quota du 05/12 utilise ; 1re tentative refusee par YouTube « rateLimitExceeded », reussie au 2e essai automatique) : Histoire Vraie v53 Popov 05/12 17:00 (NcrfVqsLRzc, publication f553b315 ; [fr] controle 25/11), Biblique v54 Lamentations 3:22-23 06/12 03:00 (OkyT8ZBZq9M, publication 20dbb4be ; [fr] controle 28/11), Histoire Vraie v55 Mincemeat 06/12 09:00 (qpm_BrFtuWA, publication fe1d3b01 ; [fr] controle 28/11). Prochain envoi (dimanche) : France n°2 19:00, Liam ep3 lundi 05:55, puis lundi 09:00 (nouvelle video TheOne, sinon file B n°15).
- 06/12 09:10 : 3 envois TheOne programmes (quota du 06/12 utilise) : v68 We The People Weekly France n°2 06/12 19:00 (VA9nE_ZsyXg ; [fr] OK 05/12), v66 Liam ep3 07/12 05:55 (VwYxZFUPrSE ; [fr] OK 05/12), v67 Psaume 30:6 07/12 09:00 (9JPnEx1safY ; [fr] OK 05/12). Prives jusqu'a l'heure. Prochain envoi (lundi) : USA n°2 13:00, puis nouvelles videos TheOne, sinon file B n°15.

- 06/12 14:47 : v69 (USA n°2) et v70 (Biblique 07/12) ajoutees en brouillon (aucun envoi YouTube par cette tache).

- 07/12 09:06 : 3 envois programmes (quota du 07/12 utilise) : v69 We The People Weekly USA n°2 TheOne 07/12 13:00 (0sG8stWjeBg ; [en] OK 06/12), v70 Esaie 43:18-19 TheOne 08/12 03:00 (9F9U6WqczkY ; [fr] OK 06/12), We The People Weekly France n°1 v57 Ayle&Co 08/12 09:00 (l-pHKBAuq1o, publication a14e5e0d ; [fr] controle 29/11). Prives jusqu'a l'heure. Prochain envoi : nouvelles videos TheOne, sinon file B n°16.

- 08/12 09:10 : 3 envois Ayle&Co programmes (quota du 08/12 utilise ; aucune nouvelle video TheOne) : Liam ep2 v58 08/12 17:00 (DbjBuSy0sAE, publication ee6c02cb ; [fr] controle 29/11), Biblique v56 Abraham Genese 15:5 09/12 03:00 (Pq4lf-wFQMY, publication 8c5d8c83 ; [fr] controle 29/11), We The People Weekly USA n°1 v59 09/12 09:00 (R151nfRBCfA, publication f31f7aee ; [en] OK 30/11, theme 7). Prives jusqu'a l'heure. Prochain envoi : nouvelles videos TheOne, sinon file B n°19.

- 09/12 09:08 : 3 envois Ayle&Co programmes (quota du 09/12 utilise ; aucune nouvelle video TheOne) : Biblique v60 Psaume 46 09/12 17:00 (hTt3yJXd-RQ, publication 195a1395 ; [fr] OK 29/11), Biblique v61 Philippiens 4:13 10/12 03:00 (D4yWq3wUl08, publication 4bd0caf7 ; [fr] OK 30/11), Biblique v62 Michee 7:8 10/12 09:00 (KDcWXn-PRsE, publication 59e0a689 ; [fr] OK 01/12). Prives jusqu'a l'heure. Prochain envoi : nouvelles videos TheOne, sinon file B n°22.

- 10/12 09:08 : 3 envois Ayle&Co programmes (quota du 10/12 utilise ; aucune nouvelle video TheOne) : Biblique v63 Ecclesiaste 3:11 10/12 17:00 (seipF5LvWeY, publication a9db47a9 ; [fr] OK 02/12), Biblique v64 Luc 17:17 11/12 03:00 (En6YuJUHQv0, publication 27a35b22 ; [fr] OK 03/12), Biblique v65 Genese 33:4 11/12 09:00 (ZG8d6Nt-LP8, publication 95d7832e ; [fr] OK 04/12). Prives jusqu'a l'heure. Prochain envoi : nouvelles videos TheOne, sinon file B n°25.

- 12/12 09:08 : 3 envois Ayle&Co programmes (quota du 12/12 utilise ; aucune nouvelle video TheOne, pas de trace d'envoi le 11/12) : We The People Weekly France n°2 v68 12/12 17:00 (e3A5ChOeavU, publication 619beee8 ; [fr] OK 05/12), Liam ep3 v66 13/12 03:00 (lBUGu2KcJ7s, publication 5741ec71 ; [fr] OK 05/12), Biblique v67 Psaume 30:6 13/12 09:00 (pfGqhZPX7mQ, publication bc975244 ; [fr] OK 05/12). Prives jusqu'a l'heure. Prochain envoi : nouvelles videos TheOne, sinon file B n°28.

- 13/12 09:08 : 2 envois Ayle&Co programmes (quota du 13/12 : 2 sur 3 ; pas de France n°3 ni de Liam ep4 ce week-end, DECISION 09/12 ; file B epuisee, creneau lundi 09:00 non utilise) : We The People Weekly USA n°2 v69 13/12 19:00 (L8_7m7FKWUc, publication 0bc191af ; [en] OK 06/12, theme 7), Biblique v70 Esaie 43:18-19 14/12 05:55 (WVKh-lvSccg, publication 1155df1b ; [fr] OK 06/12). Prives jusqu'a l'heure. Prochain envoi : nouvelles videos TheOne (Liam ep4 mardi 15/12 05:55), sinon file B n°30.

- 14/12 09:07 : 0 envoi (quota du 14/12 non utilise) : pas de USA n°3 (DECISION 09/12), aucune nouvelle video TheOne, files A et B vides, aucun YouTube programme dans vidIQ. Creneaux 14/12 13:00, 15/12 03:00 et 09:00 libres. Liam ep4 (produit le 14/12 a 14:47, sortie prevue mardi 15/12 05:55) ne pourra partir sur YouTube qu'avec la tache du 15/12 09:05 (creneau 15/12 17:00 au plus tot).

- 15/12 07:30 (demande de Leans, session chat) : 3 envois TheOne programmes, publics a l'heure : v71 Liam ep4 15/12 09:00 (mo-VpCpq7l8), v73 Motivation 15/12 17:00 (ZEGsfzTzzgQ), v72 Biblique Galates 6:9 16/12 03:00 (xmHSDSTNJTw) ; [fr] OK 14/12.

- 15/12 14:47 (tache de production, DECISION 15/12) : 2 envois TheOne programmes (quota du 15/12 : 2 sur 3 ; seuls creneaux libres : 16/12 09:00 et le creneau special Liam jeudi 05:55, 15/12 17:00 et 16/12 03:00 deja pris) : v74 Liam ep5 TheOne 17/12 05:55 (0mjn5b0gHpw ; [fr] OK 15/12), v75 Matthieu 11:28 TheOne 16/12 09:00 (8zXWpF8_y0Q ; [fr] OK 15/12). Prives jusqu'a l'heure. v76 Histoire Vraie en attente (prochain creneau : 16/12 17:00).

- 16/12 15:10 (tache de production) : 2 envois TheOne programmes (quota du 16/12 : 2 sur 3 ; jeudi 03:00 non utilise : moins de 3 h avant Liam 05:55) : v76 Histoire Vraie casse d'Anvers TheOne 16/12 17:00 (publication 2810786a ; [fr] OK 15/12), v77 Habacuc 2:3 TheOne 17/12 09:00 (publication d327ef6c ; [fr] OK 16/12). Statut vidIQ « submitted » (0 tentative) a 15:15, id YouTube pas encore connu : verifier au prochain run (vidiq_social_post_status), ne pas renvoyer. v78 en attente (prochain creneau : 17/12 17:00).

- 17/12 15:20 (tache de production) : 3 envois TheOne programmes (quota du 17/12 utilise) : v78 Humour 1er vs 17 decembre 17/12 17:00 (veKwyN9ToVQ ; [fr] OK 16/12), v79 Psaume 103:2 18/12 03:00 (publication 2d908302 ; [fr] OK 17/12), v80 Kaizen 18/12 09:00 (publication 1995a39c ; [fr] OK 17/12). Statuts verifies : v76 TheOne = JgZVK3qOO00, v77 TheOne = j5vflatrDqs (envois du 16/12 confirmes).

- 18/12 17:50 (tache de production, coupee a 15:01 par la limite d'utilisation puis reprise a 17:22) : 2 envois TheOne programmes (quota du 18/12 : 2 sur 3 ; creneau 17:00 deja passe a la reprise, aucun autre creneau libre) : v81 Proverbes 15:1 19/12 03:00 (Pyzrfrr4jmc ; [fr] OK 18/12), v82 Histoire Vraie tour Eiffel 19/12 09:00 (ABvBnvBcNXo ; [fr] OK 18/12). Statuts verifies : v79 TheOne = kQgD9b1Oq6E, v80 TheOne = fF68UgQ4jaw.

- 19/12 16:00 (tache de production) : 3 envois TheOne programmes (quota du 19/12 utilise) : v83 Romains 13:12 20/12 03:00 (k1tojUc_L3A ; [fr] OK 19/12), v85 We The People Weekly France n°3 20/12 19:00 (TbGpuDvI2ro ; [fr] OK 19/12), v86 Liam ep6 21/12 05:55 (YE1iK1H49TI ; [fr] OK 19/12). Prives jusqu'a l'heure. Creneaux 19/12 17:00 et 20/12 09:00 laisses vides (quota garde pour France et Liam). Dimanche 20/12 : v84 a 17:00, USA lundi 13:00, Biblique du lundi 21/12 a 09:00.

- 20/12 15:35 (tache de production) : 3 envois TheOne programmes (quota du 20/12 utilise) : v84 Storytime 20/12 17:00 (P8mUkhV_idY ; [fr] OK 19/12), v87 Michee 5:1 21/12 09:00 (cXsMHtZ1n9M ; [fr] OK 20/12), v88 USA n°3 21/12 13:00 (N139pc1ovo0 ; [en] OK 20/12). Prives jusqu'a l'heure. Creneau 21/12 03:00 vide (quota).

- 21/12 15:25 (tache de production) : 3 envois TheOne programmes (quota du 21/12 utilise) : v89 Motivation 21/12 17:00 (jQVLPkIVGdQ ; [fr] OK), Ayle t'encourage ep1 24/12 20:00 (IoFUBohPm0o ; [fr] OK), v91 Genese 16 Agar 22/12 09:00 (Q6PUhEZjaMc ; [fr] OK 21/12). Prives jusqu'a l'heure. Creneau 22/12 03:00 vide (quota).

- 22/12 14:55-16:05 (tache de production) : 3 envois TheOne programmes (quota du 22/12 utilise) : v92 Humour cadeaux 22/12 17:00 (Ktzcbh-hwG8 ; [fr] OK 21/12 ; sujet de Noel, sorti avant le 24 comme prevu), v93 Matthieu 1:20 23/12 03:00 (KLISdVzy2Qc ; [fr] OK 22/12), v95 Liam ep7 24/12 05:55 (MlZqSeqovPQ ; [fr] OK 22/12). Prives jusqu'a l'heure. v94 Histoire Vraie et v90 attendent (quota).

- 23/12 15:10 (tache de production) : 2 envois TheOne programmes (quota du 23/12 : 2 sur 3 ; pas d'autre creneau libre : jeudi 03:00 a moins de 3 h de Liam 05:55) : v94 Histoire Vraie treve de Noel 1914 23/12 17:00 (jyldMM_Ev0Y ; [fr] OK 22/12), v96 Storytime « Perdue le soir de Noel » 24/12 09:00 (bSZtOf2eFSQ ; [fr] OK 23/12 ; video du jour et sujet de Noel, passe devant v90). Prives jusqu'a l'heure. v90 attend (prochain creneau : 24/12 17:00).

- 24/12 14:50-15:15 (tache de production) : 3 envois TheOne programmes (quota du 24/12 utilise) : v90 Chiffres en clair 1 24/12 17:00 (Q5pRZqhrItk ; [fr] OK 21/12), v97 2 Corinthiens 9:15 25/12 03:00 (HiPCsUZ_7u0 ; [fr] OK 24/12), v98 Wabi-sabi 25/12 09:00 (aMiTQZHeZrQ ; [fr] OK 24/12). Prives jusqu'a l'heure.

- 25/12 15:10 (tache de production) : 3 envois programmes (quota du 25/12 utilise) : Liam ep4 v71 Ayle&Co 25/12 17:00 (qAPS0OKdmr0, publication 83b0836c ; [fr] OK 14/12), Biblique v72 Galates 6:9 Ayle&Co 26/12 03:00 (zjHvaxoTqME, publication 0d6fe092 ; [fr] OK 14/12), v99 Histoire Vraie casse de Nice TheOne 26/12 09:00 (60t7Jo3GXwY ; [fr] OK 25/12). Prives jusqu'a l'heure.

- 26/12 15:12-15:35 (tache de production) : 3 envois TheOne programmes (quota du 26/12 utilise) : v102 Psaume 40:3 27/12 03:00 (i5IUt77mll4 ; [fr] OK 26/12), v100 Liam ep8 28/12 05:55 (sytAEVZkcOg ; [fr] OK 26/12), v101 We The People Weekly France n°4 27/12 19:00 (3jjpycs1DCY ; [fr] OK 26/12). Prives jusqu'a l'heure. Creneaux 26/12 17:00 et 27/12 09:00 laisses vides (quota garde pour Liam et France). v103 Motivation attend (prochain creneau : 27/12 17:00).

- 27/12 14:58-15:25 (tache de production) : 3 envois programmes (quota du 27/12 utilise) : v103 Motivation TheOne 27/12 17:00 (9zKIwnNpIwk ; [fr] OK 26/12), file B n°32 v73 Motivation Ayle&Co 28/12 09:00 (4rGDqaTBGOA, publication fd0abc05 ; [fr] OK 14/12), v104 We The People Weekly USA n°4 TheOne 28/12 13:00 (KtIOwjyVzzQ ; [en] OK 27/12). Creneau 28/12 03:00 laisse vide (moins de 3 h avant Liam 05:55). v105 attend (28/12 17:00).

- 28/12 15:05 (tache de production) : 3 envois TheOne programmes (quota du 28/12 utilise) : v105 Humour 28/12 17:00 (publication 97c68ca1 ; [fr] OK 27/12), v106 Proverbes 24:16 29/12 03:00 (publication b82fa5b0 ; [fr] OK 28/12), v107 Storytime 7 $ 29/12 09:00 (publication da6d23df ; [fr] OK 28/12). Ids YouTube : voir plus bas (IDS_28_12).

- 29/12 15:05-16:05 (tache de production) : 3 envois TheOne programmes (quota du 29/12 utilise) : v108 Esaie 41:10 30/12 03:00 (P4Dsq8BceRo ; [fr] OK 29/12), v109 Histoire Vraie evasion d'Alcatraz 30/12 09:00 (Rs9tFP5ntgs ; [fr] OK 29/12), v110 Liam ep9 31/12 05:55 (-xGWZuq2CL0 ; [fr] OK 29/12). Prives jusqu'a l'heure. Creneau 29/12 17:00 laisse vide (quota). Ids 28/12 (v105, v106, v107) : non reverifies.

- 30/12 14:55-15:10 (tache de production) : 3 envois programmes (quota du 30/12 utilise) : file B n°65 v105 Humour « moi le 24 vs le 28 » Ayle&Co 30/12 17:00 (publication 928f9b76 ; [fr] OK 27/12 ; passe avant n°33 car perime apres les fetes), Um cafe por favor (musique Pro, complete) TheOne 31/12 09:00 (publication ba135809 ; seule autre video disponible, aucun nouveau theme ce jour), Ayle t'encourage ep. 2 TheOne 31/12 20:00 (publication c25439eb ; [fr] OK 30/12). Creneau 31/12 03:00 non utilise (moins de 3 h avant Liam 05:55). Ids YouTube : v105 Ayle&Co AiDHfHb8Q5Q, Um cafe TheOne QcqjVteKTbE, Ayle ep2 TheOne a verifier au prochain run (submitted).

- 31/12 15:20 (tache de production) : 3 envois programmes (quota du 31/12 utilise) : file B n°33 v75 Matthieu 11:28 Ayle&Co 31/12 17:00 (publication dd936929, bloc Ayle&Co ajoute ; [fr] OK 15/12), v111 Philippiens 1:6 TheOne 01/01 03:00 (publication faac134d ; [fr] OK 31/12), v112 Shoganai TheOne 01/01 09:00 (publication 6391ad1b ; [fr] OK 31/12). Ids YouTube : v75 Ayle&Co fhMknZhYkSw, v111 TheOne Qhg4cm3Lfhg, v112 TheOne I37B_ishlpQ. « La vie, c'est quoi ca ? » (Pro) TheOne pas encore envoye (aucun envoi libre).

- 01/01 09:15 : 2 envois TheOne programmes (Ejay Newton FR 02/01 14:00, EN 02/01 18:30). Il reste 1 envoi pour le 01/01.
- 01/01 15:25 (tache de production) : 1 envoi (quota du 01/01 utilise) : file B n°34 v74 Liam ep5 Ayle&Co 01/01 17:00 (oQCIEzVmR6E, publication f9b98b0c ; texte nettoye : phrase IA et #ia retires, bloc Ayle&Co ajoute ; [fr] OK 15/12). v113 en tete de « A envoyer ». Samedi 02/01 : France n°5 (dim 19:00), Liam ep10 (lun 05:55), « Je ne le savais pas » complete (dim 21:00) = 3 envois dates ; v113 et Ayle&Co attendent le 03/01.

- 02/01 15:15-15:40 (tache de production) : 3 envois programmes (quota du 02/01 utilise) : « Je ne le savais pas » (Remix, complete) TheOne 03/01 21:00 (Pm4994EesxE, publication 9e1d3dc4), v116 France n°5 TheOne 03/01 19:00 (DvWcJT2vrNg, publication 842cfad5 ; [fr] OK 02/01), v117 Liam ep10 TheOne 04/01 05:55 (H-9E1Fpimbc, publication 3331bb20 ; [fr] OK 02/01). v113, v114, v115 en « A envoyer » ; Ayle&Co en attente (3 envois dates ce jour). Dimanche 03/01 (run de 14:47) : USA n°5 lundi 13:00 + 2 envois parmi v113 / v114 / v115 / Ayle&Co (1 reserve a Ayle&Co selon la regle du 31/12).

## A envoyer (envois faits par la tache de production de 14:47, voir PIPELINE.md « DECISION 15/12 »)
- v113 Histoire Vraie D.B. Cooper (post 8e3967b7-c727-4530-97a3-ae35cd64630a, publication TheOne 7960c559-ca92-4333-8a59-f9f0fa8bc6a2, brouillon sans publishAt ; [fr] OK 01/01) - sortie Instagram 02/01 10:00
- v114 Biblique Psaume 118:24 (post 88abcf00-7211-4602-b234-5b97a3abd567, publication TheOne a00d02f4-b84c-44ba-808d-79186363168f, brouillon sans publishAt ; [fr] OK 02/01) - sortie Instagram 03/01 05:00
- v115 Motivation « Tu attends lundi ? » (post a76d633d-22ed-4fbd-8e1f-19aca442b288, publication TheOne 3b12b57f-6a4b-4822-b7ca-8cce8d54198a, brouillon sans publishAt ; [fr] OK 02/01) - sortie Instagram 03/01 16:00 ; sujet « lundi » : perime vite, a envoyer avant le 05/01 ou a laisser sans date

## File A : retard TheOne
(vide)

## File B : Ayle&Co en differe (ordre de sortie sur TheOne)
- n°35 : v76 Histoire Vraie casse d'Anvers (post cda3690c, publication Ayle&Co 71e90663-812c-4127-96d1-fe54a20c07e1 ; [fr] OK 15/12) - apres sa sortie TheOne
- n°36 : v77 Biblique Habacuc 2:3 (post 1e7158fa, publication Ayle&Co 8b6b1cc1-3561-4a5a-8928-c2b8529d143e ; [fr] OK 16/12)
- n°37 : v78 Humour 1er vs 17 decembre (post 51e6bc12, publication Ayle&Co 78a8c49d-437e-4afc-a0e6-0a3db5f4fde7 ; [fr] OK 16/12) - apres sa sortie TheOne
- n°38 : v79 Biblique Psaume 103:2 (post 9e78d442, publication Ayle&Co c8ad6253-d2e0-4c11-b483-a7408f552457 ; [fr] OK 17/12)
- n°39 : v80 Kaizen (post a9bcbf65, publication Ayle&Co 12f551d8-89de-4d6c-ab12-28fd04af5fab ; [fr] OK 17/12)
- n°40 : v81 Biblique Proverbes 15:1 (post 6c757431, publication Ayle&Co 4feb9586-f0da-4819-b632-fde9295da08f ; [fr] OK 18/12)
- n°41 : v82 Histoire Vraie tour Eiffel (post 7e8404e2, publication Ayle&Co ee438423-d669-412f-8a21-b5f27fccebc5 ; [fr] OK 18/12)
- n°42 : v83 Biblique Romains 13:12 (post ea74c661, publication Ayle&Co d512505c-0cb3-4974-9e66-e79b430d5756 ; [fr] OK 19/12)
- n°43 : v85 France n°3 (post 9ae39ce8, publication Ayle&Co 48dec53b-1cd8-4f76-bffe-6ec0325d1321 ; [fr] OK 19/12)
- n°44 : v86 Liam ep6 (post 085213f1, publication Ayle&Co 394f6593-cbf7-4df0-b807-da545d66a789 ; [fr] OK 19/12)
- n°45 : v84 Storytime « Enlevez des jouets » (post 14d7c757, publication Ayle&Co c0a6b19a-e7f4-469f-bfd2-453e6f43f2fd ; [fr] OK 19/12) - apres sa sortie TheOne
- n°46 : v87 Biblique Michee 5:1 (post 2d6c18ff, publication Ayle&Co f24f3fab-9148-4309-947d-e7b591210e91 ; [fr] OK 20/12)
- n°47 : v88 USA n°3 (post 825c4522, publication Ayle&Co 50b9128f-9a39-48ab-a036-a14a060faf66 ; [en] OK 20/12)
- n°48 : v89 Motivation 1er janvier (post 956d6427, publication Ayle&Co 0936668e-b49b-4fe7-9102-e662ba3b998a ; [fr] OK 20/12) - apres sa sortie TheOne
- n°49 : Ayle t'encourage ep1 (post 698c11d4, publication Ayle&Co d6101120-8065-4c77-846d-66b545bd291b ; [fr] OK 21/12) - apres sa sortie TheOne (24/12 20:00)
- n°50 : v91 Biblique Genese 16 (post 9dc928d5, publication Ayle&Co f2215da7-25d1-40b9-965d-552358760784 ; [fr] OK 21/12)
- n°51 : v92 Humour cadeaux de Noel (post f91b0ee9, publication Ayle&Co b9a4bc65-ef1d-4414-9c31-0544be31df41 ; [fr] OK 21/12) - apres sa sortie TheOne ; perime apres Noel
- n°52 : v90 Chiffres en clair 1 (post e4fdf01f, publication Ayle&Co 0cc3dd57-2a35-4569-aad9-8b4a813805b7 ; [fr] OK 21/12) - apres sa sortie TheOne
- n°53 : v93 Biblique Matthieu 1:20 (post 5ead4399, publication Ayle&Co 92033e3b-b2dc-4286-9a93-649885322693 ; [fr] OK 22/12)
- n°54 : v95 Liam ep7 (post 9425cfab, publication Ayle&Co 1875b32c-762f-4b6f-83b5-6744134a229c ; [fr] OK 22/12) - apres sa sortie TheOne (24/12 05:55)
- n°55 : v94 Histoire Vraie treve de Noel 1914 (post 7aef323a, publication Ayle&Co 7229a66f-ddd6-4c4c-864b-389559c6eee0 ; [fr] OK 22/12) - apres sa sortie TheOne
- n°56 : v96 Storytime « Perdue le soir de Noel » (post 3fe7a291, publication Ayle&Co 0fe96fe2-6425-4ae3-aff2-b91861ac57bc ; [fr] OK 23/12) - apres sa sortie TheOne ; perime apres Noel
(Ajouter ici chaque nouvelle video, dans l'ordre de sortie sur TheOne.)
- n°57 : v97 Biblique 2 Corinthiens 9:15 (post 707bad28, publication Ayle&Co 4d521db9-7b5b-4b6d-b893-ceb9fd49cd87 ; [fr] OK 24/12) - apres sa sortie TheOne ; sujet de Noel
- n°58 : v98 Wabi-sabi (post bd343d2e, publication Ayle&Co 3ff27181-0c8d-4db2-8cd1-eb222ea6b6a0 ; [fr] OK 24/12) - apres sa sortie TheOne
- n°59 : v99 Histoire Vraie casse de Nice 1976 (post be2e6775, publication Ayle&Co 8edbca6b-ea22-4856-8452-58ccfdf68011 ; [fr] OK 25/12) - apres sa sortie TheOne
- n°60 : v102 Biblique Psaume 40:3 (post 7edba9cf, publication Ayle&Co 358c8c55-7a67-4d57-915d-141e9d6a9bd2 ; [fr] OK 26/12) - apres sa sortie TheOne
- n°61 : v101 France n°4 (post ffc46c0d, publication Ayle&Co 15badd6a-4779-4172-b6c4-360f52aa8f4e ; [fr] OK 26/12) - apres sa sortie TheOne ; perime apres janvier
- n°62 : v100 Liam ep8 (post 7cd4516e, publication Ayle&Co 036224b2-bc03-4b15-ba1f-99d8edfa207e ; [fr] OK 26/12) - apres sa sortie TheOne (28/12 05:55)
- n°63 : v103 Motivation resolutions (post feaae6e7, publication Ayle&Co aaa9067e-f6b6-4863-9d13-9c5bfaecbe2b ; [fr] OK 26/12) - apres sa sortie TheOne
- n°64 : v104 USA n°4 (post e635ebff, publication Ayle&Co 55bdd2da-eafe-4ca4-81c2-d3c85df31b00 ; [en] OK 27/12) - apres sa sortie TheOne (28/12 13:00) ; perime apres janvier
- n°66 : v106 Biblique Proverbes 24:16 (post a3be355c, publication Ayle&Co 8994a89f-e0e4-4574-a068-09523fc1a9d3 ; [fr] OK 28/12) - apres sa sortie TheOne
- n°67 : v107 Storytime 7 $ (post 99912fd4, publication Ayle&Co 8afe9ce6-e53e-4db3-a840-f75296184a32 ; [fr] OK 28/12) - apres sa sortie TheOne
- n°72 : v108 Biblique Esaie 41:10 (post ec924643, publication Ayle&Co 93c292ae-0ccd-41d9-a81e-cca202f81df8 ; [fr] OK 29/12) - apres sa sortie TheOne
- n°73 : v109 Histoire Vraie evasion d'Alcatraz (post 497a777d, publication Ayle&Co 9c2de5b9-2e43-4793-96b5-d060e5ce7258 ; [fr] OK 29/12) - apres sa sortie TheOne
- n°74 : v110 Liam ep9 (post 7083244a, publication Ayle&Co 0db3512f-174f-4ca5-ae91-c00035e20a42 ; [fr] OK 29/12) - apres sa sortie TheOne (31/12 05:55)
- n°75 : Ayle t'encourage ep2 (post ae171a21, publication Ayle&Co c4cf2013-fbb2-4d83-acea-074be34e063e ; [fr] OK 30/12) - apres sa sortie TheOne (31/12 20:00)
- n°76 : v111 Biblique Philippiens 1:6 (post 782d3c88, publication Ayle&Co b062958b-bcf3-4d72-9207-e68a4847dfbc ; [fr] OK 31/12 ; bloc Ayle&Co deja dans le texte) - apres sa sortie TheOne (01/01 03:00)
- n°77 : v112 Shoganai (post 5940e2e4, publication Ayle&Co dd6c7691-cf3c-49a5-a97a-c2ed611d35e9 ; [fr] OK 31/12 ; bloc deja dans le texte) - apres sa sortie TheOne (01/01 09:00)
- n°78 : v116 France n°5 (post eab53f21, publication Ayle&Co 6e3f1cd8-709c-4ae0-a602-7b1feca794fd ; [fr] OK 02/01 ; bloc deja dans le texte) - apres sa sortie TheOne (03/01 19:00) ; perime apres janvier
- n°79 : v117 Liam ep10 (post caa40c29, publication Ayle&Co 92643617-1a61-483a-9837-e536c054b520 ; [fr] OK 02/01 ; bloc deja dans le texte) - apres sa sortie TheOne (04/01 05:55)
- (v113, v114 et v115 : Ayle&Co 7890ea97 / 49a285bf / d09e85b8, a ajouter ici apres leur sortie TheOne)

## PRIORITAIRE : EJAY NEWTON 01 (Leans, 31/12 ; accord d'Ejay Newton confirme par Leans a 23:01, publication validee)
Envois RESERVES sur les 3 du jour, UNIQUEMENT la publication TheOne indiquee, revision courante. Instagram et TikTok deja programmes. FR et EN : envoyes le 01/01 vers 09:12 par la conversation principale ; si le tableau n'indique pas ENVOYE a 14:47, la tache les envoie (verifier d'abord vidiq_social_post_status, jamais deux fois).
| Langue | postId | Envoyer le | Public TheOne | Publication TheOne | Statut |
|---|---|---|---|---|---|
| FR | 6a2fa34b-869d-4dbf-bda2-0976a6cf2fb3 | 01/01 | sam 02/01 14:00 | 93b95ab1-b773-47cf-8ca4-8984c5e4808f | ENVOYE 01/01 09:15 |
| EN | 92f1037d-336d-4702-a557-48e7ebf6c1f2 | 01/01 | sam 02/01 18:30 | c5d51818-7918-40b2-bcd6-fd8e24c87159 | ENVOYE 01/01 09:15 |
| ES | 8a2099ae-c3e9-46fe-81a2-c49ff9d19d6e | 07/01 | ven 08/01 14:00 | 12adcda0-62ea-4f58-aef2-1184bc15c8a1 | a envoyer |
| PT | 7a42246e-1e48-4d2e-a4c1-5cee52b1f9b8 | 04 ou 05/01 | mer 06/01 14:00 | 9dbed035-cfb5-437d-938e-38f60e43fb99 | a envoyer |
| ZH | 6cd327de-5036-408b-b00b-e0fb931e7944 | 12/01 | mer 13/01 14:00 | 14c0a9d8-8d2c-4eff-9529-68559fb9b842 | a envoyer |
| JA | 79d62b99-7957-40e9-a26b-bedbc78c933f | 14/01 | ven 15/01 14:00 | d8de0486-9170-44b4-8a17-c2a36fb8f0f1 | a envoyer |
ATTENTION pour ES, PT, ZH, JA : quand une partie du post est deja programmee, l'heure YouTube s'efface (scheduledFor null, constate le 01/01) et la video sortirait TOUT DE SUITE. Toujours draft_get, puis draft_update de la destination YouTube TheOne (publishAt du tableau, privacyStatus public, titre, tags, containsSyntheticMedia true), verifier scheduledFor, PUIS publish avec la nouvelle revision.
Ayle&Co en differe (bas de la file B) : destination a ajouter au post (vidiq_social_post_draft_update, titre et tags dans series/ejaynewton/01_prier_longtemps/textes.md, texte passe dans outils/desc_ayleco.py), apres la sortie TheOne ; containsSyntheticMedia true sauf EN.

TITRES : toujours avec le nom et le hashtag a la fin (« || EJ NEWTON #ejaynewton »), voir PIPELINE.md.
MAJ 02/01 21:00 : PT passe AVANT ES (ordre des langues voulu par Guillaume). Medias et descriptions des 4 remplaces (sans l'ancien compte credite) : ne pas remettre les anciens fichiers.

## INVITES (Ejay 02 et 03, Sherridan Atkinson, Philip Mitchell) SUR YOUTUBE : EN DIFFERE, PRIORITE LA PLUS BASSE (02/01)
84 videos, 3 envois YouTube par jour : n'envoyer un invite QUE s'il reste un envoi libre apres toutes les videos de base et les musiques datees. Au plus 1 par jour.
- ORDRE : d'abord les COMPLETES en FR (ej02, ej03, sh01, ph01), puis EN, puis PT, puis ES, ZH, JA ; ENSUITE les shorts, meme ordre de langues. Jamais avant la sortie Instagram (champ « quand »).
- postId : planning/invites_calendrier.json. Titre, texte et tags : outils/invites/tout.json (pour ph01 utiliser « texte_youtube »).
- Procedure : vidiq_social_post_draft_update du post en AJOUTANT la destination YOUTUBE TheOne (title, text, tags, privacyStatus public, publishAt futur et libre, containsSyntheticMedia true, mais false pour EN), verifier scheduledFor, puis publish avec UNIQUEMENT cette publication. Ne JAMAIS publier en meme temps les brouillons TikTok sans date de ces posts (ES, ZH, JA).
- Complete d'Ejay 02 = 4 min 48 : pas un Short, ne pas mettre #shorts.
- Journal (cle, date) :

## PRIORITAIRE : « Je ne le savais pas » (Remix) SUR YOUTUBE (Leans, 30/12 17:07 : « tous sur Youtube Tiktok et Instagram, exceptionnellement »)
EXCEPTION a la regle « en differe » : ces 5 envois TheOne sont RESERVES sur les 3 du jour, a faire par la tache de production, le jour indique (les videos du jour de TheOne d'abord ; si les 3 sont pris, le lendemain matin). Pour chacun : draft_update (publishAt futur) puis publish avec la NOUVELLE revision et UNIQUEMENT la publication TheOne. Ensuite Ayle&Co en file B.
| Video | postId | Envoyer le | Public TheOne | TheOne | Ayle&Co (file B) |
|---|---|---|---|---|---|
| Complete 3:47 | 5e88aed2-9c22-488f-b41f-0676a0150e2d | ENVOYE 02/01 15:15 (Pm4994EesxE) | dim 03/01 21:00 | 9e1d3dc4-571e-46f4-b024-e87e2e653fd5 | aee8c6cd-4f4c-4799-9555-ecbad3008647 |
| Short maison de Dieu | 57510b92-735f-4cae-a883-13d79d1da351 | 05/01 | mar 05/01 21:00 | b9df4a76-2d47-4987-8dd7-e0f647b37981 | d665283f-5a9c-4964-91eb-cc2f44001532 |
| Short nouvelle annee | 23f483ba-7916-4263-b4b0-38e2b50b93a1 | 06/01 | jeu 07/01 13:30 | 75490f63-7bb2-4c69-b435-42481ed55deb | 279cab42-d667-4da2-a632-f2c4627cf28b |
| Short debut (une pierre sous la tete) | 49593a88-ba01-429f-a85d-4f4573557950 | 08/01 | sam 09/01 16:00 | e0aec55f-6f19-4b6b-9437-4b6bffa4068c | 4809d87e-86e2-48e9-a134-156a724d90d1 |
| Short echelle | 8748721a-1ecf-4e2c-90c2-aa65615fd161 | 10/01 | lun 11/01 18:30 | 707b3fae-b6fa-49bf-af84-40e842bf1eca | 22b54f81-d1e8-466b-9856-ba1c33ff58d0 |

## MUSIQUES PRO : brouillons PRETS, EN DIFFERE (Leans, 29/12 11:30)
La musique ne doit PAS gener les autres themes : envoyer une complete SEULEMENT quand les files A et B n'ont plus rien d'urgent ce jour-la et qu'il reste un envoi libre sur les 3. Aucun envoi reserve. Les dates TheOne ci-dessous sont les dates au plus tot : au moment de l'envoi, mettre un publishAt futur et libre avec vidiq_social_post_draft_update (publishAt + privacyStatus public), puis vidiq_social_post_publish(postId, NOUVELLE revision, publicationIds=[UNIQUEMENT la publication indiquee]). Instagram et TikTok sont geres a part. Si toujours rien d'envoye au bout de 7 jours, le signaler a Leans.
| Chanson | postId | TheOne (au plus tot) | Ayle&Co (file B, sans date : ajouter un publishAt avant l'envoi) |
|---|---|---|---|
| Um café, por favor | 33286a7b-6f11-4bb4-a0f7-93e8605cfab2 | ENVOYE 30/12 pour le 31/12 09:00 : ba135809-ddc5-4a0e-9b4d-6476e482e30b | 1749a832-6ed8-4da1-a1ed-2c8861cdec73 |
| La vie, c'est quoi ça ? (Pro) | 73c5ab5d-3145-4b0c-8ec4-b0977db1e842 | jeu 31/12 21:00 : d5a01a46-fc7d-43eb-868e-1a7e1b406cdf | 96a89c29-50a6-420e-b063-591fba52fd09 |
| Par toi je suis fort (Pro, 4 min 28, pas un Short) | 9fea11af-a7aa-42ca-8843-cdc049bcea75 | sam 02/01 21:00 : 72de8bbe-8813-4a08-9ca9-a822c90a87cb | 80756c2f-baaa-4630-8b05-a0c74a106b32 |
Dans la file B : apres le n°67, dans cet ordre (n°68 a n°71), chacune apres sa sortie TheOne.

### Musique : 1 short par chanson, EN DIFFERE (Leans 29/12 11:40, derniere decision : les shorts sont RETABLIS)
Memes consignes : seulement s'il reste un envoi libre apres les autres themes, sans date (publishAt a mettre a l'envoi), le short au moins 2 jours apres sa complete.
| Short | postId | TheOne | Ayle&Co |
|---|---|---|---|
| Um café (obrigado / obrigada) | a249ce11-0988-4332-8898-926ca71c9339 | e1568cf6-e2bb-4285-b413-d281e9c05369 | 9f9b7330-0111-44c5-8a0d-ef2d2a349f46 |
| La vie (« Viens, on doit parler ») | 3aae695f-1108-4669-b376-599863637b28 | e91b8837-6fbf-4134-a792-c6151790447f | b8e73a3f-3a68-41eb-865f-f95bd0acd7c2 |
| Par toi (refrain final) | 96df32ff-d263-46e3-aa38-8437bc6fa946 | f8ae16ea-deab-42c0-af96-5fa9cf2e7768 | f5ca69ef-a500-45e5-8b29-4b372803cfdf |
| Par toi (55 s, « je peux me relever », demande de Leans 29/12 14:28) | 6813fcb3-c23c-4e67-830c-eef87e11a1cb | e74f6d6b-adcd-43af-9393-cbba48e6f095 | 81c56529-eea8-4475-868d-4e9fda6f792f |
**PAR TOI EN PAUSE (29/12 apres-midi)** : ne rien envoyer (9fea11af, 96df32ff, 6813fcb3) tant que Leans n'a pas dit si YouTube passe a la version 4:14 (voir fin de planning/musique.md). La vie : medias remplaces par la version 2:27, brouillons prets (73c5ab5d, 3aae695f).
PAR TOI A DEUX SHORTS (exception voulue par Leans), au moins 2 jours d'ecart entre eux, celui de 55 s en premier. Medias des 3 brouillons Par toi remplaces le 29/12 14:45 (nouvelle affiche animee, fichiers *_v2.mp4) : ne plus utiliser full_pro.mp4 ni short_pro.mp4.
