> **AVANT CHAQUE ENVOI (Leans, 26/12)** : les brouillons deja crees peuvent contenir une phrase sur l'IA. Lire le brouillon (vidiq_social_post_draft_get), passer son texte dans `python3 outils/check_mentions.py`, retirer la phrase avec vidiq_social_post_draft_update si besoin, puis publier avec la NOUVELLE revision.

# File TikTok (decisions de Leans du 21/11 et du 22/11 09:36)
Regles :
- TOUT ce qui sort sur YouTube sort aussi sur TikTok (en retard, ce n'est pas grave).
- PAUSE TikTok du 22/11 au 24/11 inclus : aucune publication TikTok ces 3 jours.
- Du 25/11 au 27/11 : 12:00 et 19:00. DEPUIS LE 28/11 (decision de Leans le 27/11 21:32) : 2 videos par jour, a 05:00 et 11:00 (Europe/Paris), 6 h d'ecart, jamais de rafale, jamais de doublon. Exception le LUNDI : 05:00 et 13:00 (le creneau de 13:00 est reserve a la video americaine en anglais, theme « We The People Weekly »). Le DIMANCHE : 05:00, 11:00 et 19:00 (19:00 reserve a « We The People Weekly France »).
- PROGRAMMER EN AVANCE : chaque video produite recoit tout de suite le prochain creneau TikTok libre (ordre de production ; un episode de Liam passe devant les autres videos pas encore programmees), et sa destination TikTok est programmee immediatement (vidiq_social_post_draft_update avec publishAt, puis vidiq_social_post_publish). Noter le creneau ci-dessous.
- Controle de langue (outils/check_langue.py) avant chaque programmation.

## Creneaux programmes
- 25/11 12:00 : Elie, 1 Rois 19 (post e69937a6, publication 33fbfd29-0545-49ac-b451-501d636f365b) - PROGRAMME
- 25/11 19:00 : L'histoire de Liam, episode 1 (post baaa57d6, publication 24a2e9fe-1674-499d-a301-e6c1f9817292) - PROGRAMME
- 26/11 12:00 : Humour « connait le chemin » (post 1b6663ac, publication 96826ee0-9283-459a-a3ca-458e6b4454d1) - PROGRAMME
- 26/11 19:00 : Motivation « Personne ne viendra te sauver » (post 5208f621, publication 7b5ce6c6-aec1-446d-82f0-b5e1a9dd6744) - PROGRAMME

- 27/11 12:00 : Biblique v49 « Fatigue des lundi matin ? » (post 6d699bc6, publication 7b916f55-6f27-4e38-aa37-d428efd2cead) - PROGRAMME
- 27/11 19:00 : Storytime v50 « Il trouve 42 000 $ par terre » (post a99ac2af, publication 7095c05f-7fa7-4479-be95-3f7047669d13) - PROGRAMME

- 28/11 11:00 : Biblique v51 « Tu t'inquietes pour demain ? » (post 018059d1, publication 7b3c1556-2037-44c3-8a7c-523f0c8cbb0d) - PROGRAMME (deplace le 27/11 depuis 12:00)

- 29/11 05:00 : Biblique v52 « Tu as peur de ce qui t'attend ? » Josue 1:9 (post dde3f216, publication 73a443d3-28d0-4ed5-87bb-ebd8d28b3a9f) - PROGRAMME (deplace le 27/11 depuis 28/11 19:00)

- 29/11 11:00 : Histoire Vraie v53 « L'espion qui avait prevenu pour Pearl Harbor » (Kling, isAiGenerated) (post 146d8e14, publication 59c235ef-1d9d-4ee0-a3af-9bd2c81a5cfe) - PROGRAMME (deplace le 27/11 depuis 12:00)

- 29/11 19:00 : We The People Weekly France n°1 v57 (post e51f1df0, publication 15790756-4271-4ed4-a947-084c86da4a02) - PROGRAMME (28/11)

- 30/11 05:00 : Biblique v54 « Fatigue des le matin ? » Lamentations 3:22-23 (post a0374e7d, publication 9ac9d678-f8a9-4a2f-b2e6-73efcbf2d68d) - PROGRAMME (27/11)
- 01/12 05:00 : L'histoire de Liam, episode 2 v58 « Nous sommes plusieurs » (Kling, isAiGenerated) (post 1468102f, publication 70200e83-4bac-4657-a68e-25141df058cd) - PROGRAMME (28/11, apres la sortie Instagram du 30/11 05:55)
- 01/12 11:00 : Histoire Vraie v55 « Le cadavre qui a trompe Hitler » (Kling, isAiGenerated) (post bf30c5fa, publication 34144d83-e75a-4a66-b966-3f9f79e7bdec) - PROGRAMME (27/11)

- 02/12 05:00 : Biblique Kling v56 « Tu attends une promesse ? » Genese 15:5 (isAiGenerated) (post c7486554, publication 4f418c98-42b9-4684-a85a-4f7d2bc2f38e) - PROGRAMME (28/11)

- 30/11 13:00 : We The People Weekly USA n°1 v59 (anglais) (post 5d90448d, publication 1babf990-f069-4ed8-88f0-84701fc36435) - PROGRAMME (29/11, creneau reserve)
- 02/12 11:00 : Biblique v60 « Tu traverses une tempete ? » Psaume 46 (post 42eb90fc, publication 3178b603-08a3-43a2-ad79-f648795d30a8) - PROGRAMME (29/11)
- 03/12 05:00 : Biblique v61 « Tu penses que tu n'y arriveras pas ? » Philippiens 4:13 (post 5676dd0a, publication b817bffe-c4d3-450d-be17-875926971056) - PROGRAMME (30/11)
- 03/12 11:00 : Biblique v62 « Tu es retombe. Encore. » Michee 7:8 (post 906270af, publication 01c2f619-f178-4a7b-a964-183e69b3b728) - PROGRAMME (01/12)

- 04/12 05:00 : Biblique v63 « Tu as prie. Rien n'a bouge. » Ecclesiaste 3:11 (post 00b95ae6, publication 3993eb84-2425-463f-a6db-0e1c094fc0e5) - PROGRAMME (02/12)

- 04/12 11:00 : Biblique v64 « Dix gueris. Un seul dit merci. » Luc 17:17 (post e6392204, publication 64d109fc-5e87-4afe-a59b-27cd959cd548) - PROGRAMME (03/12)

- 05/12 05:00 : Biblique v65 « Il y a quelqu'un que tu evites. » Genese 33:4 (post f136e82f, publication 0d4bc1c2-0f9f-4ba2-a33a-d0ada26609ca) - PROGRAMME (04/12)

- 06/12 05:00 : Biblique v67 « Tu as pleure hier soir. » Psaume 30:6 (post 90490782, publication e72dd8ac-25f4-471c-abd2-86a79f351a10) - PROGRAMME (05/12)
- 06/12 19:00 : We The People Weekly France n°2 v68 « Budget 2027 : tes impots ne sont pas votes » (post 103b3e21, publication 4a0c6ebe-2d96-44cf-b712-c6fdb97793e0) - PROGRAMME (05/12, creneau reserve)
- 08/12 05:00 : L'histoire de Liam, episode 3 v66 « La lumiere qui parle » (Kling, isAiGenerated) (post 7e417b22, publication a9c00a7e-51e1-4b00-91fa-dc1eca50c9f4) - PROGRAMME (05/12, mardi 05:00 apres la sortie Instagram du 07/12 05:55)
- 05/12 11:00 et 06/12 11:00 : libres (rien en file a programmer).
- 07/12 05:00 : Biblique v70 « La semaine derniere t'a mis a terre. » Esaie 43:18-19 (post ad3e2082, publication ad4451ee-a241-41fb-adec-bdcd2a225450) - PROGRAMME (06/12)
- 07/12 13:00 : We The People Weekly USA n°2 v69 (anglais) (post c1738563, publication cdd21963-719e-47ea-a80e-c6e2e8d031b5) - PROGRAMME (06/12, creneau reserve)

- 15/12 05:00 : Biblique v72 « Tu es fatigue de bien faire pour rien. » Galates 6:9 (post d2ca46cb, publication a1ce9205-79fb-46f9-80e5-1a49a9c89359) - PROGRAMME (14/12)
- 15/12 11:00 : Motivation v73 « L'envie ne viendra pas. » (post 942da891, publication b25dad41-8911-40c8-917b-f751d4e7cd8d) - PROGRAMME (14/12)
- 16/12 05:00 : L'histoire de Liam, episode 4 v71 « Il connaissait deja les plans » (Kling, isAiGenerated) (post 4965ad2c, publication bcacd8ca-a34d-44e6-9c24-5bdbb57750da) - PROGRAMME (14/12, apres la sortie Instagram du mardi 15/12 05:55)

- 16/12 11:00 : Biblique v75 « Tu dis que ca va. Tu n'en peux plus. » Matthieu 11:28 (post 4cd65f72, publication f67d09dd-152d-4de1-aa15-b1fb330cfca2) - PROGRAMME (15/12)
- 17/12 05:00 : Histoire Vraie v76 « Le casse du siecle rate a cause d'un sandwich » (Kling, isAiGenerated) (post cda3690c, publication f474c4b7-d2ab-4356-b03e-13f17d934146) - PROGRAMME (15/12)
- 18/12 05:00 : L'histoire de Liam, episode 5 v74 « Nadia » (Kling, isAiGenerated) (post a220ce62, publication 98133202-02b0-4f31-9ee6-beef4077ddab) - PROGRAMME (15/12, creneau reserve, apres la sortie Instagram du jeudi 17/12 05:55)

- 17/12 11:00 : Biblique v77 « Tu as arrete de prier pour ca. » Habacuc 2:3 (post 1e7158fa, publication ff65fd5f-1a8c-4a35-933e-544ab2a5b325) - PROGRAMME (16/12)
- 18/12 11:00 : Humour v78 « Moi le 1er decembre vs moi le 17 » (post 51e6bc12, publication 8b4bc619-b9b8-4e6f-9023-f9c949f7b52a) - PROGRAMME (16/12, apres la sortie Instagram du 17/12 16:00)

- 19/12 05:00 : Biblique v79 « Tu comptes ce qui te manque. » Psaume 103:2 (post 9e78d442, publication 456aa9a9-5bfa-456e-975d-58272e88f8d8) - PROGRAMME (17/12)
- 19/12 11:00 : Concept japonais v80 « Kaizen » (post a9bcbf65, publication 4123ff0c-7814-41c3-9f01-238be05cad79) - PROGRAMME (17/12)
- Note 17/12 : v77 (17/12 11:00) en statut vidIQ « reconciliationRequired » (TikTok encore en traitement) : verifier sur le compte, ne pas republier.

- 20/12 05:00 : Biblique v81 « Repas de famille : ta replique est deja prete. » Proverbes 15:1 (post 6c757431, publication 98df3903-337c-4d12-8cea-98e18d4bc073) - PROGRAMME (18/12)
- 20/12 11:00 : Histoire Vraie v82 « Il a vendu la tour Eiffel » (post 7e8404e2, publication 2ae0218f-0b1e-4b80-aed7-46497c0821a4) - PROGRAMME (18/12)
- Note 18/12 : v77 Habacuc (17/12 11:00) en ECHEC definitif chez vidIQ (« TikTok never published the video », 5 tentatives) : jamais sortie, NON reprogrammee, decision de Leans attendue. v74 Liam ep5 (18/12 05:00) et v78 Humour (18/12 11:00) en « reconciliationRequired » : verifier sur le compte, ne pas republier.

- 20/12 19:00 : We The People Weekly France n°3 v85 « Budget 2027 » (post 9ae39ce8, publication a7b966ca-dd6c-44d4-a206-def0b5f42a75) - PROGRAMME (19/12, creneau reserve)
- 21/12 05:00 : L'histoire de Liam, episode 5 v74 « Nadia » (Kling, isAiGenerated) (post a220ce62, publication 2d479f1e-80d2-415f-9895-c620499329d6) - REPROGRAMME (19/12) : le 18/12 05:00 est en ECHEC definitif (« the creator's profile has no post since the attempt »), donc jamais sortie ; placee avant l'ep. 6.
- 22/12 05:00 : L'histoire de Liam, episode 6 v86 « Le bracelet » (Kling, isAiGenerated) (post 085213f1, publication acf45fe2-a3cc-4313-ad11-6c7bddcaa944) - PROGRAMME (19/12, creneau reserve)
- 22/12 11:00 : Biblique v83 « Il fait nuit en toi ? » Romains 13:12 (post ea74c661, publication 9a564e05-4746-4db0-9190-c37254357d69) - PROGRAMME (19/12)
- 23/12 05:00 : Storytime v84 « Enlevez des jouets » (post 14d7c757, publication 5ca447a4-6f89-438b-8671-06ab4bb680f6) - PROGRAMME (19/12)
- Note 19/12 : v78 Humour (18/12 11:00) aussi en ECHEC definitif (meme raison). v77 Habacuc et v78 Humour : jamais sorties sur TikTok, NON reprogrammees, decision de Leans attendue (v78 est datee du 17 decembre : perimee). v79 et v80 (19/12) sont bien sorties : panne limitee aux 17 et 18/12.

- 21/12 13:00 : We The People Weekly USA n°3 v88 (anglais) (post 825c4522, publication edd81184-431e-46c0-ba2c-533aa38ddf79) - PROGRAMME (20/12, creneau reserve)
- 23/12 11:00 : Biblique v87 « Tu te crois trop petit ? » Michee 5:1 (post 2d6c18ff, publication e2d98c7c-a6b6-444f-b867-cec3bb5e684d) - PROGRAMME (20/12)
- 24/12 05:00 : Motivation v89 « Tu attends le 1er janvier ? » (post 956d6427, publication c10370e5-e646-4b72-a400-f2fb15291f1c) - PROGRAMME (20/12)
- Note 20/12 : aucun echec TikTok les 19 et 20/12 (v79, v80, v81, v82 sorties).

- 24/12 11:00 : Humour v92 « Les cadeaux ? On a le temps. » (post f91b0ee9, publication 697d7698-31e3-4ef2-8fb6-e7df892f0de2) - PROGRAMME (21/12 ; avant v90/v91 car sujet de Noel)
- 25/12 11:00 : Biblique v91 Agar, Genese 16:8 (post 9dc928d5, publication 611ff647-e749-4e4a-b8be-a41a13400420) - PROGRAMME (21/12)
- 26/12 05:00 : Chiffres en clair 1 v90 « ecole » (post e4fdf01f, publication c1933e02-5f04-4c7f-9ff5-a75af3c05d57) - PROGRAMME (21/12)
- Note 21/12 : aucun echec TikTok le 21/12 (v74 Liam ep5 et v88 USA sorties).

- 25/12 05:00 : L'histoire de Liam, episode 7 v95 « Ejay » (Kling, isAiGenerated) (post 9425cfab, publication 07405b2f-a1c3-43b0-ae08-04833b8a1212) - PROGRAMME (22/12, creneau reserve, apres la sortie Instagram du jeudi 24/12 05:55)
- 26/12 11:00 : Histoire Vraie v94 « 1914 : ils ont arrete la guerre pour Noel » (post 7aef323a, publication e30b47dd-d062-49f4-ba32-e769256190ac) - PROGRAMME (22/12 ; sujet de Noel, passe avant v93)
- 27/12 05:00 : Biblique v93 « Tu as deja prevu ta sortie. » Matthieu 1:20 (post 5ead4399, publication 4853556d-373e-4077-b976-a3b580100139) - PROGRAMME (22/12)
- Note 22/12 : aucun echec TikTok (liste vidIQ du 22/12 au 26/12 : tout « scheduled »).

- 27/12 11:00 : Storytime v96 « Perdue le soir de Noel » (post 3fe7a291, publication 200d7c44-e6dd-4e78-8a56-3bded557efac) - PROGRAMME (23/12)
- Note 23/12 : aucun echec TikTok du 20/12 au 23/12.
- 28/12 05:00 : Biblique v97 « Rien pour toi sous le sapin ? » 2 Corinthiens 9:15 (post 707bad28, publication 6cbce96a-f159-4b25-bd2e-2a9b5ab6779e) - PROGRAMME (24/12)
- 29/12 11:00 : Concept japonais v98 « Wabi-sabi » (post bd343d2e, publication 324a89fb-0538-4081-98e2-0e2ef24bbe5d) - PROGRAMME (24/12)
- Note 24/12 : aucun echec TikTok du 21/12 au 24/12 (v89 et v92 sorties le 24/12).
- 30/12 05:00 : Histoire Vraie v99 « Ils ont vide une banque sans un coup de feu » (post be2e6775, publication 1ebcfb0d-a681-439e-987d-1878bed84983) - PROGRAMME (25/12)
- Note 25/12 : aucun echec TikTok du 24/12 au 25/12 (v95 Liam ep7 et v91 sorties le 25/12).

- 29/12 05:00 : L'histoire de Liam, episode 8 v100 « Le premier hopital » (Kling, isAiGenerated) (post 7cd4516e, publication b4557429-7474-408c-8bf4-c04c2540f5b4) - PROGRAMME (26/12, creneau reserve, apres la sortie Instagram du lundi 28/12 05:55)
- 27/12 19:00 : We The People Weekly France n°4 v101 « 1er janvier : ce qui va te couter plus » (post ffc46c0d, publication ad3291b2-6a52-4fe0-b3c5-06b7dcc88f58) - PROGRAMME (26/12, creneau reserve)
- 30/12 11:00 : Biblique v102 « Tu as fini l'annee au fond du trou ? » Psaume 40:3 (post 7edba9cf, publication a1e65ffd-00b2-427f-a6d0-62b21e3a9998) - PROGRAMME (26/12)
- 31/12 05:00 : Motivation v103 « Ta liste de 10 resolutions ? » (post feaae6e7, publication 675ffbdd-87e9-48b8-bc8b-b8362c4568f1) - PROGRAMME (26/12)
- Note 26/12 : aucun echec TikTok dans la liste vidIQ du 26/12 au 01/01 (tout « scheduled »). Les posts TikTok deja programmes avant le 26/12 (v93, v96, v97, v98, v99, musique) ont 6 hashtags avec #pourtoi : non modifies (reprogrammer un post TikTok programme le fait repartir), a decider par Leans.

- 28/12 13:00 : We The People Weekly USA n°4 v104 (anglais) (post e635ebff, publication 38fc7d03-a69b-4fc0-b3fa-86800982620d) - PROGRAMME (27/12, creneau reserve)
- 31/12 11:00 : Humour v105 « Moi le 24 vs moi le 28 » (post ce4a1779, publication ab5e8be1-b4e5-478c-8223-0a93fea1e895) - PROGRAMME (27/12)
- Note 27/12 : aucun echec TikTok (v93 et v96 sorties le 27/12 ; liste vidIQ jusqu'au 01/01 : tout « scheduled »).

- Note 28/12 : v104 USA n°4 (28/12 13:00) en « reconciliationRequired » (« TikTok is still processing the post ») a 15:00 : verifier au prochain run, ne pas republier.
- 01/01 11:00 : Biblique v106 « Tu es tombe combien de fois cette annee ? » Proverbes 24:16 (post a3be355c, publication 79dbd727-8655-43a1-a6b7-97d00c549d1b) - PROGRAMME (28/12)
- 02/01 05:00 : Storytime v107 « 7 $ pour un inconnu » (post 99912fd4, publication 455c8c89-5460-4b10-80a3-3c863efd3cc1) - PROGRAMME (28/12)

- Note 29/12 : v104 USA n°4 (28/12 13:00) en ECHEC definitif (« TikTok never published the video ») : jamais sorti sur TikTok, NON reprogramme (recap date de la semaine du 21-27/12, perime), decision de Leans.
- 02/01 11:00 : Biblique v108 « Tu as peur de 2027 ? » Esaie 41:10 (post ec924643, publication 22680c67-cd8b-4c88-8d80-e6d5066195f7) - PROGRAMME (29/12)
- 03/01 05:00 : Histoire Vraie v109 « Evasion d'Alcatraz » (post 497a777d, publication 53f094cc-2130-43d6-aee0-c7c29c7d8cdb) - PROGRAMME (29/12)
- 01/01 05:00 : L'histoire de Liam, episode 9 v110 « Les noces » (Kling, isAiGenerated) (post 7083244a, publication 607cd3d0-54c6-43ba-8929-955cd2c5fee3) - PROGRAMME (29/12, creneau reserve, apres la sortie Instagram du jeudi 31/12 05:55)

- 31/12 20:00 : Ayle t'encourage ep. 2 « Cette annee t'a pris quelque chose » (Kling, isAiGenerated) (post ae171a21, publication 5633adb8-1bf9-4d13-86a3-e21305f7f777) - PROGRAMME (30/12, creneau reserve)
- Note 30/12 : aucun echec TikTok dans la liste vidIQ du 30/12 au 01/01 (tout « scheduled »).

- 03/01 11:00 : Biblique v111 « Tu ressors la meme liste ? » Philippiens 1:6 (post 782d3c88, publication 77a5173b-9a05-4d31-a16b-f6895b0dd4aa) - PROGRAMME (31/12)
- 04/01 05:00 : Concept japonais v112 « Shoganai » (post 5940e2e4, publication 0b2f54a0-7e33-42cc-82ca-bb56e37cebcd) - PROGRAMME (31/12)
- Note 31/12 : aucun echec TikTok dans la liste vidIQ du 31/12 au 02/01 (tout « scheduled »).

- 05/01 11:00 : Histoire Vraie v113 « D.B. Cooper » (post 8e3967b7, publication 48880f29-58b4-401e-a289-96c14c7fdfdb) - PROGRAMME (01/01)
- Note 01/01 : aucun echec TikTok du 29/12 au 01/01.

- 06/01 05:00 : Biblique v114 « Premier dimanche, deja fatigue ? » Psaume 118:24 (post 88abcf00, publication d2a077b5-5152-4a15-8060-5e79766075fb) - PROGRAMME (02/01)
- 06/01 11:00 : Motivation v115 « Tu attends lundi ? » (post a76d633d, publication f2de78c4-457d-48d3-b606-3c3e4944c1aa) - PROGRAMME (02/01, aucun avertissement pacing)
- 03/01 19:00 : We The People Weekly France n°5 v116 (post eab53f21, publication 7d3ab4dc-fb44-4f67-a101-d478b22712ea) - PROGRAMME (02/01, creneau reserve)
- 05/01 05:00 : L'histoire de Liam, episode 10 v117 « Le nom » (Kling, isAiGenerated) (post caa40c29, publication 9825fcb3-07a4-456e-858b-676f68f3672f) - PROGRAMME (02/01, creneau reserve, apres la sortie Instagram du lundi 04/01 05:55)
- Note 02/01 : aucun echec TikTok dans la liste vidIQ du 02/01 au 06/01 (Ejay FR sorti le 02/01 14:00).

## Creneaux reserves / prochain creneau libre
- 24/12 20:00 : Ayle t'encourage ep. 1 PROGRAMME (post 698c11d4, publication 384cb5ef-8e10-4fa5-8815-baef6bb4972a, 20/12) ; 28/12 13:00 : USA n°4 PROGRAMME ; 25/12 05:00 : Liam ep. 7 PROGRAMME ; 27/12 19:00 : France n°4 PROGRAMME ; 29/12 05:00 : Liam ep. 8 PROGRAMME ; 31/12 20:00 : Ayle t'encourage ep. 2 PROGRAMME (30/12) ; 01/01 05:00 : Liam ep. 9 PROGRAMME (29/12) ; 04/01 13:00 : reserve USA n°5 ; 05/01 05:00 : Liam ep. 10 PROGRAMME (02/01) ; 03/01 19:00 : France n°5 PROGRAMME (02/01).
- 08/12 au 14/12 : creneaux non utilises (credits ElevenLabs epuises jusqu'au 14/12).
- PROCHAIN CRENEAU LIBRE (02/01) : 07/01 05:00, puis 07/01 11:00, 08/01 11:00, ... (07/01 20:00 reserve Ayle t'encourage ep. 3 ; 08/01 05:00 reserve Liam ep. 11 ; 10/01 19:00 reserve France n°6 ; 11/01 13:00 reserve USA n°6 ; 12/01 05:00 reserve Liam ep. 12)
- Retard TikTok (02/01) : v114 03/01 05:00 -> 06/01 05:00 (3 jours), v115 03/01 16:00 -> 06/01 11:00 (2,8 jours) ; France n°5 et Liam ep. 10 a l'heure (creneaux reserves).
- Retard TikTok (01/01) : v113 02/01 10:00 -> 05/01 11:00 (3 jours).
- Retard TikTok (31/12) : v111 01/01 -> 03/01 (2,25 jours), v112 01/01 16:00 -> 04/01 05:00 (2,5 jours).
- Retard TikTok (30/12) : aucun (Ayle t'encourage ep. 2 a l'heure, creneau reserve). File libre en avance de 3 jours.
- Retard TikTok (29/12) : v108 30/12 -> 02/01 (3 jours), v109 30/12 -> 03/01 (3 jours) ; Liam ep. 9 a l'heure (creneau reserve).
- Retard TikTok (28/12) : v106 29/12 -> 01/01 (3 jours), v107 29/12 -> 02/01 (3,5 jours). (28/12 13:00 USA, 31/12 20:00 Ayle t'encourage ep. 2, 01/01 05:00 Liam ep. 9 et 03/01 19:00 France restent reserves).
- Retard TikTok (27/12) : v105 28/12 -> 31/12 (3 jours) ; USA n°4 a l'heure (creneau reserve).
- Retard TikTok (26/12) : v102 27/12 -> 30/12 (3 jours), v103 27/12 -> 31/12 (4 jours) ; Liam ep. 8 et France n°4 a l'heure (creneaux reserves).
- Retard TikTok (25/12) : v99 26/12 -> 30/12 (4 jours).
- Retard TikTok (24/12) : v97 25/12 -> 28/12 (3 jours), v98 25/12 -> 29/12 (4 jours). Avant : 1 a 4 jours (v95 Liam : 24/12 -> 25/12 ; v94 : 23/12 -> 26/12 ; v93 : 23/12 -> 27/12 ; v96 : 24/12 -> 27/12, 3 jours).
- Musique PROGRAMMEE (29/12 12:15) : 30/12 21:00 (33286a7b), 01/01 18:30 (cbfb2698), 02/01 21:00 (b59e87e3), 03/01 21:00 (5e88aed2), 05/01 21:00 (97081c75), 09/01 16:00 (49593a88), plus les shorts « Un enfant nous est né » 29/12 et 01/01 21:00.
- Musique PROGRAMMEE (29/12 apres-midi) : 04/01 18:30 (2a74bd6a), 06/01 18:30 (e219bd2d), 07/01 21:00 (38815a60), 08/01 18:30 (d08af2b7), 10/01 14:00 (0827e331), 12/01 21:00 (0ee3d901).
- Musique PROGRAMMEE (30/12 17:30) : 07/01 13:30 (23f483ba), 11/01 18:30 (8748721a) ; 03/01 21:00, 05/01 21:00, 09/01 16:00 remplaces par la version Remix.
- Ejay Newton 01 PROGRAMME (31/12, Instagram @laterreduprince + TikTok) : FR 02/01 14:00 (6a2fa34b), EN 02/01 18:30 (92f1037d), PT 06/01 14:00 (7a42246e), ES 08/01 14:00 (8a2099ae) (Instagram seulement ; TikTok retire pour ES, PT, ZH, JA le 02/01), ZH 13/01 14:00 (6cd327de), JA 15/01 14:00 (79d62b99). Creneaux PRIS.
- VIDEOS INVITEES : 4 TIKTOK PAR JOUR MAXIMUM, tout compris, jusqu'au 10/02 (Guillaume, 02/01 20:20) ; ensuite 3 par jour. FR, EN et PT seulement ; ES, ZH, JA : Instagram seulement, leurs brouillons TikTok sans date ne doivent PAS etre publies. Creneaux deja PRIS : 04/01 12:00, 05/01 12:15, 06/01 12:15, 08/01 12:15, 08/01 22:15, 09/01 22:15, 10/01 22:15, 11/01 22:15, 12/01 17:15, 13/01 17:15, 15/01 11:00, 15/01 17:15, 16/01 12:15, 17/01 22:15, 18/01 17:15, 19/01 12:15, 19/01 22:15, 20/01 17:15, 22/01 12:15, 22/01 22:15, 23/01 17:15, 24/01 12:15, 25/01 22:15, 26/01 17:15, 27/01 12:15, 28/01 22:15, 29/01 12:15, 29/01 17:15, 30/01 22:15, 31/01 17:15, 01/02 12:15, 02/02 17:15, 02/02 22:15, 03/02 12:15, 05/02 17:15, 05/02 22:15, 06/02 12:15, 07/02 22:15, 08/02 17:15, 09/02 12:15, 09/02 22:15, 10/02 17:15. Avant d'ajouter une video : compter TOUTES les videos TikTok du jour (base, musique, invites, creneaux reserves) ; si 4, prendre le prochain jour libre. Ecart d'au moins 1 h.
