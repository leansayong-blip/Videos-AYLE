# Pipeline VYLE / Ayle&Co : production et publication quotidiennes

Ce dépôt sert à héberger les vidéos finies (vidIQ les importe par l'URL raw GitHub) et à garder la méthode de production.
Toutes les réponses à Leans : en français, direct, sans compliments, apostrophes droites.

## Règles absolues
- Ne JAMAIS dépenser de crédits (ElevenLabs, vidIQ) sans avoir vérifié qu'on peut récupérer et utiliser le résultat.
- Images : Unsplash uniquement (0 crédit vidIQ), sauf Storytime où une recherche vidIQ find_broll est permise de temps en temps (voir Gestion des crédits). Pas de logo de marque visible, pas de personnage protégé, pas de personne identifiable dans une situation négative.
- Voix : ElevenLabs `creative_generate_speech`, modèle eleven_v4, **generations_count 1**, une seule prise. Jamais de nouvelle tentative en cas d'échec : on saute la vidéo et on le signale.
- Musique : composée localement (numpy/scipy), JAMAIS forte (volume 0.2 à 0.25 + sidechain sur la voix), loudnorm -14 LUFS.
- **Aucun bruit de transition (whoosh, riser).**
- Logo Ayle&Co (`outils/logo/ayleco_overlay.png`) en haut à gauche, overlay=36:120, fondu d'entrée 0.3 s.
- Mode créateur vidéo expérimenté : accroche forte dans les 2 premières secondes, Ken Burns, fondus xfade, étalonnage, sous-titres lisibles (InterDisplay Bold, contour noir, mots clés en jaune), fin avec phrase forte.
- Storytime : histoires vraies trouvées sur Reddit ou dans l'actualité, réécrites ENTIÈREMENT avec nos mots. Dans la description, on écrit seulement « Inspiré d'une histoire vraie » (jamais le nom du site, du forum ou du subreddit, ni de lien source). Jamais de personne privée identifiable.
- Biblique : récit raconté avec nos mots + leçon. Citations Louis Segond 1910 (exception Siracide : voir « BIBLIQUE : QUALITÉ »). Tout le canon est permis, voir la section « BIBLIQUE : QUALITÉ ».

## Thèmes et voix
| Thème | Voix | Durée | Crédits estimés |
|---|---|---|---|
| Storytime | Bass `wQjKP9DkO6pDLKdaqFn6` | 45 s | 750 |
| Motivation | Bass | 30 s | 300 |
| Humour hommes/femmes | Agathe `SptHT9PQ49isQvxFm28t` | 30 s | 300 |
| Biblique | Bass | 33 s | 350 |

Rotation : voir `config.json` (3 vidéos par jour, option A). **Chaque jour : 1 vidéo Biblique obligatoire (05:00) + 2 vidéos en rotation Motivation / Humour / Storytime (10:00, 16:00).** **La production se fait la veille** : la tâche de 14h47 prépare les vidéos du lendemain, publiées à 05:00, 10:00 et 16:00 (heure de Paris) ; la rotation et le planning utilisés sont ceux du jour de publication. Si `planning/semaine-AAAA-SNN.md` existe (validé le dimanche avec Leans), il prime sur la rotation.

## Gestion des crédits (chaque jour, avant de produire)
Objectif fixé par Leans (15/11/2026) : **tenir 3 vidéos par jour jusqu'au renouvellement ElevenLabs ET utiliser tous les crédits avant ce renouvellement** (aucun crédit perdu, aucun jour sans vidéo).
1. `account_get_usage` (ElevenLabs) : restants = character_limit - character_count ; renouvellement = next_character_count_reset_unix ; J = nombre de jours de publication restants avant le renouvellement (en comptant demain).
2. Budget du jour = restants / J.
   - Coûts de référence : Biblique ≈ 350, Motivation ≈ 300, Humour ≈ 300, Storytime 45 s ≈ 750.
   - Si le budget est INFÉRIEUR au coût des 3 vidéos prévues : garder 3 vidéos mais raccourcir les textes (Storytime 35 s ≈ 580, autres 25 s ≈ 250) ; si ce n'est toujours pas assez, remplacer la Storytime par une Motivation. Ne jamais descendre sous 3 vidéos tant que c'est possible.
   - Si le budget DÉPASSE le coût des 3 vidéos d'au moins 300 crédits : ajouter une 4e vidéo ce jour-là (thème suivant de la rotation, publiée à 19:00), pour ne pas laisser de crédits inutilisés.
   - Le dernier jour de production avant le renouvellement : utiliser tout le reste (vidéos supplémentaires si besoin), en gardant seulement de quoi produire la dernière vidéo correctement.
3. Indiquer dans la notification du jour : crédits restants, budget du jour, et si on est en avance ou en retard sur l'objectif.
4. vidIQ : outils gratuits (video_upload, social_post_*). find_broll (1 crédit) autorisé UNIQUEMENT pour les Storytime, de temps en temps (1 recherche max par vidéo, vérifier que le mp4 Pexels se télécharge avant de l'utiliser). Tous les autres thèmes : Unsplash uniquement.

## Étapes de production (par vidéo)
1. Écrire le script (texte voix, 2-3 phrases d'accroche à l'écran, titre).
2. Photos : **d'abord la banque** (`python3 outils/banque.py chercher "mot1,mot2"`, voir section Économie de tokens). Ne chercher sur Unsplash que ce qui manque : `search_photos` (portrait, **per_page 4**), `download_asset` pour chacune (obligatoire), télécharger `images.unsplash.com/...&w=2160`, puis **ajouter chaque nouvelle photo à la banque** (`banque.py ajouter`). Copier les photos de la vidéo avec `banque.py preparer`, noter l'usage avec `banque.py utiliser`, crédits avec `banque.py credits`.
3. Voix : `creative_generate_speech` (1 prise), puis `creative_get_flow_run_status` pour le content_url (elevenlabsusercontent.com), télécharger le mp3.
4. Caler les sous-titres : `ffmpeg silencedetect` puis transcription locale par segment (`outils/asr_segments.py`, modèle sherpa-onnx whisper-base téléchargé depuis github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-whisper-base.tar.bz2).
5. Montage : adapter un modèle de `outils/modeles/` (storytime_build.py est le plus récent : scènes, sous-titres, logo, musique, mixage). Vérifier 4 à 6 images clés avant le rendu complet. Encoder crf 23-24, maxrate 8M.
6. Copier le mp4 final dans ce dépôt (`vNN_titre.mp4`), commit, push.

## Publication
1. `vidiq_video_upload` avec l'URL `https://raw.githubusercontent.com/leansayong-blip/Videos-AYLE/main/<fichier>.mp4`.
2. `vidiq_social_post_draft_create` : une publication par vidéo, destinations selon `config.json` (respecter les thèmes par compte), YouTube : titre accrocheur + `#shorts`, privacyStatus public, description (accroche, question pour commentaires, abonnement, crédits photographes ; pour une storytime : « Inspiré d'une histoire vraie »), tags selon la section « Descriptions et hashtags » ci-dessous. publishAt = heures de `config.json`.
3. TikTok : seulement si `config.json` → `tiktok` contient privacyLevel, allowComment, musicUsageConfirmed choisis par Leans. Sinon ne pas inclure TikTok et le rappeler.
4. JAMAIS de publication sur Aylecreate ni 1minute augabon.
5. Leans a donné son accord permanent pour publier automatiquement (14/11/2026) : `vidiq_social_post_publish` sur chaque brouillon.

## Après publication
- Mettre à jour l'artifact « Business VYLE » (https://claude.ai/artifact/DuWnGLg2FTGMhaexAdbmrZ) : videos.json (nouvelle ligne : id, titre, theme, date, duree_s, voix, credits, statut, note, apercu 180x320 en data:image/jpeg;base64, liens de publication), dataset clip_vNN (base64 d'une version allégée), en respectant la règle d'édition (stamp edit avant chaque modification).
- Notifier Leans (PushNotification + SendUserMessage) : vidéos publiées, comptes, heures, crédits restants.

## Formats qui marchent (retours de Leans)
- 14/11/2026 : le format « Moi à 18h vs moi à 2h du matin » (contraste résolution / réalité, étiquettes de jour ou d'heure, voix Agathe, chute drôle) a bien fonctionné.
  → Pour l'Humour, utiliser ce format **environ 1 fois sur 2**, en alternant la cible :
    - **version femmes** : situations vécues par les femmes (« Moi le lundi vs moi le vendredi », « Moi avant le date vs moi après », « Moi au début du mois vs moi le 28 »…), avec des **photos Unsplash de femmes** (non identifiables dans une situation gênante, pas de marque visible).
    - **version hommes** : même principe côté hommes, photos d'hommes.
  → Varier les contrastes (heures, jours, avant/après, attente/réalité) pour ne pas répéter la même vidéo. Toujours finir sur une question qui pousse à identifier quelqu'un en commentaire.

## Couverture (miniature) — OBLIGATOIRE (demande de Leans, 15/11/2026)
Instagram (et souvent TikTok) prend la **toute première image** de la vidéo comme couverture ; l'outil vidIQ ne permet pas de choisir une autre image. Donc :
- **Jamais d'ouverture au noir** : supprimer tout `fade=in` au début de la vidéo finale (pas de fondu depuis le noir sur la 1re seconde).
- **Les 0,5 premières secondes = la couverture** : la meilleure photo de la vidéo, bien éclairée, avec le **titre accrocheur en très gros** (InterDisplay ExtraBold, 90-110 px, contour noir, 1 ou 2 mots clés en jaune), centré dans la zone sûre (entre y=500 et y=1300, pour ne pas être coupé dans la grille Instagram 3:4 ni sous les boutons) + logo Ayle&Co. Puis la vidéo enchaîne normalement (le titre peut rester et se fondre dans l'accroche).
- Vérifier la frame 0 (`ffmpeg -ss 0 -frames:v 1`) avant de publier : elle doit être lisible, belle et donner envie de cliquer. Si elle est noire ou vide, corriger avant publication.


## Économie de tokens Claude (demande de Leans, 15/11/2026) : utiliser le moins possible
Les crédits Claude de Leans sont limités. Chaque run doit être aussi léger que possible, sans baisser la qualité des vidéos.
1. **Banque de photos** (`banque/index.json` + `banque/photos/<id>.jpg`, outil `outils/banque.py`) :
   - Toujours chercher d'abord dans la banque. Réutiliser une photo est permis si elle n'a pas servi depuis 14 jours (marquée `ok`), jamais deux fois dans la même vidéo.
   - Objectif : au plus **3 nouvelles recherches Unsplash par vidéo**, `per_page` 4 (les réponses Unsplash sont très lourdes). Une recherche = un concept court.
   - Toute photo téléchargée entre dans la banque avec photographe, thème, description de ce qu'on voit et tags en français. Les photos marquées `couverture` sont bien éclairées et servent de première image.
   - Pas de sous-agent pour les photos (trop coûteux) : faire les recherches soi-même, en parallèle.
2. **Montage** : toujours `outils/modeles/generic_build.py` + un fichier cfg par vidéo (exemples dans `outils/modeles/cfg_2026-11-16/`). Ne pas relire les autres modèles. Vérification visuelle : une seule planche de 6 images par vidéo (hstack en 270x480) + la frame 0.
3. **Voix** : `estimate_only` inutile (coût = nombre de caractères du texte, environ 1 crédit par caractère) ; compter les caractères en local.
4. **Artifact Business VYLE** : ne pas relire les instructions du type ni la page. Procédure fixe :
   - lire `datasets/videos` (pour sa version et l'url du blob) puis `Artifact read path=<id du blob>` pour récupérer videos.json (liste de lignes) ;
   - ajouter les lignes (apercu = `data:image/jpeg;base64,...` 180x320), uploader le nouveau videos.json avec `Artifact publish asset:true` ;
   - clips : fichier texte = **base64 brut du mp4 sans préfixe** (360x640, crf 32, aac 64k), un upload par fichier ;
   - un seul `ArtifactData batch` : update `datasets/videos` (source.url, edit, updated, if_version) + set `datasets/clip_vNN` (title, description, fixed:true, source {format:text, kind:file, name, url}, edit, updated).
5. **Ne pas appeler** `list_triggers` (réponse énorme) ni lire des fichiers ou outils inutiles. Statut vidIQ : un seul `social_post_status` par publication, après la publication.
6. Messages à Leans courts.


## Discrétion sur la méthode (demande de Leans, 16/11/2026)
Dans les titres, descriptions, légendes, hashtags et commentaires : **ne jamais citer** les outils ou sources utilisés (ElevenLabs, Reddit ou un subreddit, Upworthy, vidIQ, Claude, etc.). Storytime : écrire seulement « Inspiré d'une histoire vraie ». Les noms des photographes restent crédités (courtoisie), sans citer la banque d'images si Leans le demande. Ne pas toucher aux réglages « contenu IA » des plateformes.

**REGLE ABSOLUE (Leans, rappel du 26/12) : aucune phrase sur l'IA dans les titres, descriptions, légendes, commentaires et vidéos.** Interdits : « rédigé avec l'aide de l'IA », « musique et image créées avec l'aide de l'IA », « contenu en partie généré par IA », « personnage généré par IA », et toute variante, dans toutes les langues, pour TOUTES les séries et les musiques. Ne jamais recopier une ancienne légende qui en contient une. L'information passe seulement par le réglage de la plateforme (isAiGenerated, containsSyntheticMedia), qui reste activé quand il est requis. Le mot IA reste permis quand c'est le SUJET de la vidéo (ex. Liam).
Avant CHAQUE publication ou reprogrammation : passer le texte dans `python3 outils/check_mentions.py fichier.txt` ; s'il refuse, corriger.


## Descriptions et hashtags (demande de Leans, 16/11/2026 : maximiser la portée, hashtags pertinents)
**26/12 : TikTok limite aussi à 5 hashtags (capture de Leans). MAXIMUM 5 hashtags sur toutes les plateformes, #ayleco compris ; supprimer #pourtoi en premier.**
Constat 2026 : Instagram limite les posts et Reels à **5 hashtags maximum** ; YouTube ignore tous les hashtags au-delà de 15 ; sur TikTok et Shorts, la pertinence compte plus que le nombre. Les mots-clés dans le texte comptent autant que les hashtags (Instagram et TikTok fonctionnent comme des moteurs de recherche).
- **Toutes plateformes** : 1re ligne = accroche (vue avant « plus »), avec le mot-clé principal du sujet ; puis une question qui pousse à commenter ; 1 phrase d'appel à s'abonner. Hashtags à la fin, tous liés au contenu. Pas de #viral ; #fyp seulement sur TikTok (1 maximum).
- **YouTube Shorts** : titre ≤ 70 caractères, accroche + mot-clé, `#shorts` en fin de titre. Description : accroche (2 lignes), question, abonnement, crédits photographes, puis **3 à 5 hashtags** (les 3 premiers s'affichent au-dessus du titre : #shorts + 1 de niche + #ayleco). Champ tags (invisible) : 10 à 12 mots-clés (larges + niche + expressions longues).
- **Instagram (@laterreduprince, @aytenseigne)** : légende courte, **5 hashtags maximum** : 3 de niche du thème, 1 large, #ayleco.
- **TikTok** : légende courte avec mots-clés, **4 à 6 hashtags** : 2 à 3 de niche du thème, 1 à 2 larges, #ayleco (+ #fyp ou #pourtoi en option).
- **Banques par thème** (piocher, ne pas tout mettre) :
  - Biblique : #bible #foi #jesus #dieu #chretien #versetdujour #priere #histoirebiblique #parolededieu
  - Storytime : #histoirevraie #storytime #histoire #inspiration #leconsdevie #gentillesse #karma
  - Motivation : #motivation #discipline #mindset #developpementpersonnel #reussite #perseverance #motivationfr
  - Humour femmes : #humour #humourfemme #relatable #copines #drole
  - Humour hommes : #humour #humourhomme #relatable #couple #drole
- Varier les hashtags d'une vidéo à l'autre (ne pas copier-coller exactement le même bloc), garder #ayleco en marque fixe.

## Thème 5 : « Série Histoire Vraie » (ajouté le 17/11/2026)
- Fréquence : 2 par semaine (mercredi et samedi, créneau 10:00, à la place du Motivation/Humour/Storytime ce jour-là). Publication partout (même comptes que les autres thèmes ; @aytenseigne inclus).
- Contenu : histoires vraies de style thriller (espionnage, affaires criminelles documentées, business, trading, parcours comme Jensen Huang). Faits documentés uniquement, sans dialogues ni intentions inventés pour des personnes réelles.
- Durée : ~90 s. Voix Bass, ton posé et tendu. Budget ≈ 1500 crédits ElevenLabs par vidéo : ajuster les autres vidéos du jour pour tenir le budget.
- Ouverture obligatoire : « Bonjour, nous sommes de retour avec votre série Histoire Vraie. » (à varier légèrement, ex. « Bienvenue dans un nouvel épisode de Série Histoire Vraie »), puis accroche choc.
- Structure : intro de série, accroche, mise en place, basculement, chute et conséquence, question en commentaire.
- Visuels : JAMAIS de photos de personnes réelles. Images Unsplash sombres et cinématographiques + noms, dates et chiffres en texte à l'écran (style dossier déclassifié). Logo Ayle&Co en haut à gauche, première image titrée (règle couverture).
- Description : « Histoire vraie » sans citer de source ni d'outil. Hashtags : #histoirevraie #seriehistoirevraie #thriller #espionnage #business #trading #histoire #ayleco (max 5 Instagram, 4-6 TikTok, 3-5 YouTube + tags cachés).
- Épisodes prévus : Aldrich Ames, Robert Hanssen, Jensen Huang, Nick Leeson (Barings), Jordan Belfort.

## Thème 6 (à partir de janvier 2027) : histoire politique du Gabon (demande de Leans, 17/11/2026)
- Contenu : histoire politique du Gabon, hommes politiques, événements importants. Format ~60 s, faits documentés et sourcés (recherche web), ton neutre et factuel, pas d'opinion partisane ni de dialogues inventés. Visuels : Unsplash (aucune photo de personne réelle), noms/dates en texte à l'écran.
- Ne pas démarrer avant janvier : point avec Leans début janvier 2027 (fréquence, jours, voix, comptes) avant de lancer.

## Varier le fond sonore (demande de Leans, 18/11/2026)
- **Changer SOUVENT** la musique de fond (Leans, 18/11/2026 : « change souvent ») : jamais la même deux vidéos de suite. Styles demandés : piano émotionnel, trap (808 doux, hi-hats discrets), R&B (accords chauds, rythme lent), thriller (sombre, tendu), plus pad/cordes douces. Choix par thème : Série Histoire Vraie = thriller ; Biblique = piano émotionnel ou pad doux ; Motivation = trap ou piano qui monte ; Humour = R&B/trap léger ; Storytime = piano émotionnel ou thriller léger. Tout est composé en local (numpy), 0 crédit. Varier la progression d'accords, le tempo (BPM), le timbre (piano, pad, cordes douces) et l'ambiance selon le thème (Série Histoire Vraie : sombre et tendu ; Biblique : doux et lumineux ; Humour : léger ; Motivation : montée progressive).
- Le volume reste TOUJOURS bas (jamais fort), sans whoosh ni bruit de transition.
- Si Leans voulait dire le fond visuel (style des images), alterner aussi de temps en temps les ambiances d'images (étalonnage chaud/froid, noir et blanc, plans larges/serrés).

## Videos Chimera (decision de Leans le 20/11/2026)
- 2 videos Chimera par semaine : 1 Biblique + 1 Histoire Vraie (style CIA/Ames et autres sujets vraiment instructifs). Les clips IA (connecteur ElevenLabs Chimera, creative_generate_video) sont melanges aux photos Unsplash, la voix Bass reste la meme.
- Cout mesure le 20/11 : 1 clip ltx-v2-fast = 1 454 credits (modele le moins cher) ; Seedance 2.5 flash = 9 163 credits (a ne pas utiliser). Une video classique = 250 a 350 credits (Histoire Vraie 90 s = 1 170).
- Toujours faire creative_generate_video avec estimate_only=true avant de lancer, et annoncer le cout a Leans. Maximum 2 clips ltx-v2-fast par video, le reste en photos Unsplash.
- Le budget credits ne suffit pas pour 2 Chimera/semaine + 3 videos/jour : le point du dimanche recalcule et ajuste (moins de videos classiques ou option d'abonnement superieur).
- Publication : tous les comptes habituels ; la video Proverbes du 20/11 est publiee partout SAUF @aytenseigne (demande de Leans).
- Videos Chimera (demande de Leans le 20/11) : mettre SOUVENT des personnes qui parlent face a la camera (presentateur/narrateur genere par IA, jamais le visage d'une personne reelle ni d'une personnalite), en alternance avec les photos Unsplash et les clips d'ambiance. Modeles pour la parole face camera : veo-3.1 (dialogue), creatify-aurora ou bytedance-omnihuman-v1.5 (image + voix Bass), heygen-avatar. Toujours estimer le cout (estimate_only) avant de lancer et le dire a Leans. Cocher l'option « contenu genere par IA » a la publication quand un personnage genere parle (TikTok isAiGenerated, YouTube).

## PAUSE Chimera jusqu'au 14/12/2026 (decision de Leans le 20/11/2026)
- Plus aucune video Chimera (clips IA, presentateur parlant) avant le point du 14/12 sur l'augmentation de l'abonnement. Production habituelle uniquement (3 videos/jour, voix + Unsplash).
- Derniere video Chimera autorisee : Histoire Vraie Leeson/Barings (presentateur IA, creatify-aurora 7 636 credits : image 190 + voix intro 149 + voix recit 754 + clip 7 636).
- Couts mesures : creatify-aurora 8,5 s = 7 636 ; omnihuman-v1.5 = 9 631 ; image presentateur 190. Sortie aurora 1280x704 (recadrage 9:16 centre, un peu flou).
- Persona definitive (meme visage a chaque fois) : a definir apres le 14/12.
- Ordre du jour du point du 14/12 : (1) Kling AI en direct (clips d'ambiance + Avatar photo->video parlante ; entree < moitie du Starter Higgsfield, 1er mois 6,99 $) - prix a reverifier le jour meme ; (2) comparer avec HeyGen/Hedra pour le presentateur recurrent ; (3) budget mensuel max de Leans ; (4) GPU de Leans pour WanGP local. Higgsfield ecarte : illimite non accessible via MCP/CLI, credits qui expirent.
- Choix de Leans (20/11) pour le 14/12 : OPTION 1 = Kling Standard (660 credits/mois), 3 videos Kling/semaine (Biblique + Histoire Vraie, ~13/mois), 8 s de clips Kling en 720p (2 x 4 s, 48 credits/video, ~624/mois), reste en Unsplash ; production habituelle inchangee (3/jour). Leans laisse Claude optimiser. A confirmer au point du 14/12.
- 20/11 23h : Leans a PRIS l'abonnement Kling Standard (6,99 $ le 1er mois puis 8,80 $/mois, 660 credits/mois). Pas de connecteur Kling dans claude.ai : recuperation des clips a definir (navigateur sur son PC ou depot manuel dans un dossier). Clips Kling autorises des maintenant (option 1 : 3/semaine, Biblique + Histoire Vraie, ~8 s en 720p). Chimera reste en pause.

## Videos Kling (decision de Leans le 20/11/2026, 23h)
- 4 videos Kling + Unsplash par semaine, produites et programmees d'avance chaque SAMEDI 11:23 par la tache « VYLE samedi : videos Kling de la semaine » (sur le PC de Leans, navigateur integre de l'app Claude, compte Kling de Leans) : dimanche 05:00 Biblique, mercredi 10:00 Serie Histoire Vraie, jeudi 05:00 Biblique, samedi 10:00 Serie Histoire Vraie.
- Les taches de 14:47 et 23:00 ne produisent que les creneaux vides (Unsplash seul) ; elles ne touchent pas aux creneaux deja programmes.
- Style : tres professionnel, scenes bibliques et scenes d'histoire, personnages qui parlent face camera au debut avec synchronisation labiale, sous-titres au mot pres. Look demande par Leans : le STYLE visuel des trailers de jeux video en monde ouvert recents (facon GTA 6) : rendu de jeu semi-realiste, lumiere de fin d'apres-midi chaude, couleurs saturees, neons, palmiers et ville cotiere ensoleillee, ralentis, cadrages de trailer, grain cinema. On copie l'ambiance, jamais le contenu protege : aucun logo, nom, personnage, lieu precis, interface ni police du jeu, et « GTA » n'apparait jamais dans les textes publies. Histoire Vraie : jamais le visage d'une personne reelle (narrateur fictif).
- Budget Kling : 660 credits/mois pour ~17 videos, ~38 credits par video (~6 s en 720p). Ne jamais acheter de credits.

## Methode Kling via le connecteur officiel (20/11/2026, remplace le pilotage par navigateur)
- Connecteur « kling_ia » (https://kling.ai/mcp) branche sur le compte Kling de Leans : il consomme les credits de l'abonnement Standard (660/mois). Ne jamais acheter de credits.
- Videos Kling + Unsplash : 4 par semaine, produites la VEILLE par la tache de 14:47 (comme les autres) : dimanche 05:00 Biblique, mercredi 10:00 Serie Histoire Vraie, jeudi 05:00 Biblique, samedi 10:00 Serie Histoire Vraie.
- Personnage qui parle : omni_ref_video, modele kling-video-v4_0, 720p, 9:16, duree 5 s, audio_1 = phrase du personnage (voix ElevenLabs, fichier PADDE a 5,0-5,3 s car Kling exige 4,9 s minimum) publiee d'abord dans le depot (kling/audio/…mp3) pour avoir une URL publique raw.githubusercontent.com. Cout mesure : 50 credits Kling pour 5 s (10 credits/s). Budget : 660/mois = ~13 clips parlants de 5 s -> si le mois est serre, alterner avec un plan d'ambiance sans parole (kling-video-v4_0_flash, moins cher, a mesurer).
- Telechargement : les domaines Kling et storage.googleapis.com sont bloques depuis la session. Methode qui marche : vidiq_video_upload(url du clip Kling, urlWithoutWatermark) -> videoUrl vidIQ, puis montage FINAL dans vidIQ avec vidiq_compose (format vertical, captions none) : scene 1 = clip Kling (keepNativeAudio true, duree 5), scene 2 = partie Unsplash rendue localement par generic_build (sans COVER, voix + musique + sous-titres, poussee dans kling/parts/ puis importee dans vidIQ, keepNativeAudio true). Overlays compose : logo (raw GitHub outils/logo/ayleco_overlay.png, x 0.033 y 0.0625 w 0.359 h 0.099) pendant le clip Kling, titre accrocheur 0-1,6 s (premiere image titree), sous-titre de la phrase du personnage + reference. Cout vidIQ ~1 credit / 4 s. Le videoUrl du compose sert directement a la publication (vidiq_video_upload sur ce videoUrl si besoin d'un uploadId).
- Style des clips Kling : look trailer de jeu video en monde ouvert (voir plus haut), jamais de visage de personne reelle pour l'Histoire Vraie (narrateur ou temoin fictif). Marquer contenu IA (uniquement par le réglage de la plateforme : isAiGenerated / containsSyntheticMedia ; JAMAIS de phrase dans la description).

## RYTHME 2 VIDEOS PAR JOUR jusqu'au 14/12/2026 (decision de Leans le 20/11, 23:55)
- A partir du LUNDI 23/11 (le dimanche 22/11 garde 3 videos) : 2 videos par jour pour tenir le budget ElevenLabs (~13 400 credits restants le 20/11 au soir).
  - 05:00 : Biblique (Kling le dimanche et le jeudi, Unsplash les autres jours).
  - Mercredi et samedi : 10:00 Serie Histoire Vraie (Kling), pas de video a 16:00.
  - Autres jours : 16:00 une video en rotation (Humour / Motivation / Storytime, alterner).
- Formats courts (~15 s, ~220 credits) sauf Histoire Vraie (~45 s, ~750) et Biblique Kling (~300). Budget cible ~4 300 credits ElevenLabs par semaine.
- Envois YouTube : 4 par jour (2 videos x 2 chaines) pour un quota vidIQ de 3 -> la 2e chaine de la video du soir peut passer le lendemain apres 09:00.
- Posture demandee par Leans : employe expert en creation video, critique et exigeant sur la qualite (accroche des 2 premieres secondes, rythme, synchronisation, lisibilite), sans complaisance.

## REGLE ABSOLUE AUDIO EN FRANCAIS (21/11/2026, 00:10 - incident v44/v45)
- Incident : le clip Kling (omni_ref_video) ne reprend PAS l'audio fourni en audio_1 : il genere sa propre parole, dans une langue inventee (detectee coreen/chinois). La v45 Apocalypse est sortie ainsi sur TikTok et @laterreduprince (a supprimer par Leans), la v44 Elie etait programmee ainsi (corrigee avant sortie).
- Desormais, pour TOUT clip Kling : on remplace la piste son du clip par la voix ElevenLabs francaise (dans vidiq_compose : scene Kling avec keepNativeAudio false et la voix en voiceover, ou remplacement local avec ffmpeg). Jamais l'audio natif d'un clip Kling.
- Avant CHAQUE publication (toutes les videos, pas seulement Kling) : lancer `python3 outils/check_langue.py <video.mp4>` (detection automatique de langue, fenetres de 8 s). Toutes les fenetres avec voix doivent sortir [fr] ; seules les fins purement musicales ([Music]) sont tolerees. Sinon : NE PAS publier, corriger d'abord. Ne jamais utiliser asr_segments.py pour ce controle (il force le francais et masque le probleme).
- Ne jamais publier les brouillons YouTube du post 23b45f81-222d-4b82-ab8b-c3cf999b133f (ancienne v45 non francaise). La v45 corrigee est le post 7c11eedb-a26f-4093-a290-d8666049ec97 (YouTube TheOne et Ayle&Co a rattraper apres 09:00).

## KLING : PLUS JAMAIS DE PERSONNAGE QUI PARLE (decision de Leans le 21/11, 00:17)
- Les clips Kling ne montrent plus de personnage qui parle face camera (aucune synchronisation labiale). Uniquement des PLANS DE SCENE : une ou plusieurs personnes dans leur environnement, ville animee avec des gens, amis en train de jouer, foule, paysage avec personnages, gestes, regards, marche... selon le theme (Biblique : scenes de l'epoque, personnages bibliques en action ; Histoire Vraie : reconstitution d'ambiance sans visage de personne reelle).
- Mouvements de camera de createur expert : travelling, plan large d'etablissement puis serre, et ZOOM QUI RENTRE sur un visage de face (bouche fermee) pour servir de transition vers la partie suivante. Style trailer de jeu video en monde ouvert (voir plus haut). Toujours "no talking, mouth closed, no text, no logo, no UI" dans le prompt.
- omni_ref_video kling-video-v4_0 : SANS audio_1, enable_audio false. Le son du clip n'est jamais utilise : la narration ElevenLabs francaise + la musique couvrent toute la video (dans vidiq_compose : keepNativeAudio false sur la scene Kling, voix en voiceover, ou montage local).
- Budget : 10 credits/s. 510 credits restants le 21/11 pour ~13 videos Kling jusqu'au 14/12 -> 1 clip de 5 s par video (50 credits) par defaut ; tester une fois kling-video-v4_0_flash (moins cher) sur un plan simple et noter le cout reel ici.
- Toujours le controle outils/check_langue.py avant publication.

## SERIE HISTOIRE VRAIE : SOURCES D'IDEES (demande de Leans le 21/11, 00:31)
- Source d'inspiration ajoutee : https://www.history.co.uk/ (rubriques Articles, Editor's Picks, anniversaires du mois, espionnage, Seconde Guerre mondiale, explorations, mysteres). A consulter (WebFetch) a chaque Histoire Vraie pour trouver un sujet, EN PLUS des sujets deja faits ou demandes : espions CIA / FBI (ex. Hanssen), finance (Leeson / Barings), parcours de personnalites (ex. Trump, J.K. Rowling et ses refus)...
- Idees reperees le 21/11 : Dusko Popov (l'espion qui a inspire James Bond), Tenzing Norgay (Everest 1953), Bletchley Park et ses decrypteuses, l'epave intacte la plus ancienne du monde, l'avion d'Amelia Earhart, les predictions de fin du monde qui ne se sont pas realisees, Mother Shipton.
- Regles : s'inspirer du SUJET seulement, verifier les faits sur au moins une autre source fiable, ecrire le texte avec nos propres mots (jamais copier ni paraphraser de pres un article), ne jamais citer le site ni aucune source dans les textes publies. Pour une personnalite politique vivante : faits verifiables et neutres, aucun avis. Jamais le visage d'une personne reelle dans les plans Kling (scenes d'ambiance, silhouettes, de dos).

## TIKTOK : 1 VIDEO PAR JOUR A 18:00 (decision de Leans le 21/11, 19:47)
- Constat du 21/11 : les 10 videos TikTok publiees les 20-21/11 font 1 a 4 vues (compte inactif depuis mars 2025, puis rafale de 6 videos le 20/11 malgre les avertissements « too_close » de vidIQ). TikTok ne les pousse pas dans le fil Pour toi.
- Regle : du 22/11 au 28/11 inclus, UNE SEULE video par jour sur TikTok, toujours a 18:00 (Europe/Paris), choisie parmi les videos du jour (priorite : video Kling, sinon la plus forte). Les autres videos du jour sortent sur Instagram et YouTube seulement. Instagram et YouTube gardent le rythme normal.
- Le 29/11 : comparer les vues TikTok (vidiq_tiktok_profile_videos @collabo777) ; si la moyenne depasse 100 vues, passer a 2 par jour (12:00 et 18:00), sinon rester a 1 et en parler a Leans.
- Toujours, sur toutes les plateformes : jamais de video en plus hors planning, jamais de rafale, jamais de republication ou doublon, au moins 6 h entre deux posts TikTok. Si vidIQ renvoie un avertissement pacing « too_close », NE PAS publier a cette heure : prendre l'heure suggeree ou le creneau suivant.
- MISE A JOUR 21/11 21:22 (option 2 choisie par Leans) : TOUT ce qui sort sur YouTube doit aussi sortir sur TikTok, via la file d'attente planning/tiktok_file.md (1/jour a 18:00 jusqu'au 28/11, puis 2/jour a 12:00 et 19:00 des le 29/11). Le bilan du 29/11 sert seulement a ajuster les heures, pas a abandonner des videos.
- Brouillons TikTok mis de cote le 21/11 (desormais dans la file planning/tiktok_file.md) : Humour « connait le chemin » (post 1b6663ac-32b5-4669-8ee5-cb6e84b8cc6e) et Motivation « Personne ne viendra te sauver » (post 5208f621-3acd-48e4-9ea9-e69e20f0ab3e) ; ils peuvent servir de reserve TikTok les jours sans video.

## SERIE « L'HISTOIRE DE LIAM » (decision de Leans le 21/11, 23:01)
- Tout est dans series/liam/README.md (lire en entier) et dans la bible Claude Docs dont le lien y figure (scripts des episodes 1 a 3).
- Jusqu'au 14/12 : 1 episode par semaine, le lundi 05:55 (Leans, 24/11 16:28 ; avant : 03:33) sur TOUS les comptes (Instagram @laterreduprince + @aytenseigne, YouTube 2 chaines ; TikTok 18:00 le meme jour, prioritaire sur la file TikTok). La tache de 14:47 du SAMEDI produit l'episode du lundi (depuis le 24/11).
- Point du 14/12 : passer a 2 episodes/semaine (lundi et jeudi), budget ElevenLabs/Kling (forfait superieur), bilan des vues de la serie.

## POINT DU DIMANCHE 22/11 TRAITE EN AVANCE (Leans, 21/11 23:13 : « gardons cela, faisons comme tu dis et gere »)
- Planning de la semaine du 22 au 29/11 valide tel quel.
- YouTube : on garde les 2 chaines et le vidIQ gratuit (3 envois/jour). Ordre de priorite des envois YouTube chaque jour apres 09:00 : 1) episode de Liam, 2) video Kling du jour, 3) Serie Histoire Vraie, 4) Biblique, 5) rotation 16:00 ; une video sort sur TheOne avant Ayle&Co ; le retard est accepte. Pas d'abonnement payant sans accord explicite de Leans (a rediscuter au point du 14/12).
- Budget jusqu'au 14/12 : priorites deja ecrites (Liam et Biblique d'abord, 16:00 supprimee en premier si les credits ElevenLabs manquent ; Kling : Liam prioritaire).

## YOUTUBE : THEONE PRIORITAIRE (decision de Leans le 21/11, 23:18 ; remplace l'ordre de priorite du point du 22/11)
- Les 3 envois YouTube quotidiens servent d'abord TheOne (videos du jour, puis retard TheOne), et seulement ensuite Ayle&Co, qui recoit toutes les videos de TheOne en differe. Fichier de suivi : planning/youtube_file.md (files A et B). Ex. : lundi 3 videos -> 3 sur TheOne, 0 sur Ayle&Co ; jour a 2 videos -> 2 sur TheOne + 1 envoi de rattrapage.
- Les publications vers Ayle&Co ne sont plus programmees avec la video du jour : elles restent dans la file B.

## TIKTOK : PAUSE 3 JOURS PUIS 2/JOUR PROGRAMMES EN AVANCE (decision de Leans le 22/11, 09:36 ; remplace les regles TikTok precedentes)
- Pause TikTok du 22/11 au 24/11 inclus. A partir du 25/11 : 2 videos par jour a 12:00 et 19:00.
- Tout ce qui sort sur YouTube sort sur TikTok, en retard si besoin. Chaque video recoit son creneau TikTok des sa production et est programmee tout de suite (planning/tiktok_file.md).

## Methode Liam validee le 22/11 (episode 1)
- References Kling : les decoupes de personnages/ ont un ratio < 0,4 (refuse par omni_ref_video) -> utiliser les versions completees en largeur de series/liam/personnages/kling_ref/<nom>_portrait_pad.jpg et <nom>_pied_pad.jpg (ratio 0,5, fond gris d'origine). Creer la version _pad pour chaque nouveau personnage.
- Montage : base locale complete (generic_build : photos, voix, musique, sous-titres, logo) avec une image provisoire a l'emplacement du clip Kling, puis vidiq_compose avec UNE scene (la base, keepNativeAudio true) et le clip Kling en overlay video plein cadre (muet) a l'emplacement prevu, + overlays image des sous-titres PNG (clips/cNN.png de generic_build, pousses dans kling/parts/) et du logo pendant le clip. Telecharger le rendu (assets.vidiq.com est accessible), reencoder crf 23, check_langue, puis publier ce fichier depuis GitHub.

## YOUTUBE : JAMAIS PLUSIEURS VIDEOS A LA MEME HEURE (remarque de Leans le 24/11, 15:21)
- Constat : le 24/11, la tache de 14:47 a envoye 3 videos sur TheOne en meme temps (14:52), sans publishAt. Interdit.
- Les envois YouTube sont faits UNIQUEMENT par la tache « VYLE envois YouTube 09:05 » (chaque jour 09:05, apres la remise a zero du quota). La tache de production de 14:47 ne fait plus aucun envoi YouTube : elle cree les destinations YouTube en brouillon et les ajoute a planning/youtube_file.md (section « A envoyer »).
- Creneaux YouTube fixes (Europe/Paris), choisis par Leans le 24/11 15:59 : 03:00, 09:00, 17:00. Le quota se remet a zero a 09:00, donc la tache de 09:05 envoie chaque jour 3 videos programmees : 17:00 le jour meme, 03:00 et 09:00 le lendemain. Chaque envoi recoit un publishAt dans le futur sur un creneau different (privacyStatus public) ; jamais d'envoi sans publishAt, jamais deux videos sur le meme creneau, au moins 3 h d'ecart, TheOne et Ayle&Co compris.
- Ordre d'attribution des 3 creneaux (17:00 du jour, puis 03:00 et 09:00 du lendemain) : episode de Liam : la tache de 09:05 du DIMANCHE le programme pour le LUNDI 05:55 ; ce jour-la les 3 envois sont dimanche 17:00, lundi 05:55 (Liam) et lundi 09:00 (pas de 03:00 le lundi) ; puis videos du jour TheOne, puis file A (retard TheOne), puis file B (Ayle&Co).

## TIKTOK : 05:00 ET 11:00 (decision de Leans le 27/11 21:32)
- Depuis le 28/11 : 2 videos TikTok par jour, a 05:00 et 11:00 (Europe/Paris). Le LUNDI : 05:00 et 13:00 (13:00 = video americaine). Reste inchange : tout ce qui sort sur YouTube sort sur TikTok, programme en avance via planning/tiktok_file.md, jamais de doublon, jamais de rafale.

## RATTRAPAGE DU 27/11
- Les taches automatiques n'ont pas tourne les 26/11 et 27/11 (limite d'utilisation atteinte) : aucune video produite pour le 26, 27 et 28/11, aucun envoi YouTube le 26 et le 27.
- 27/11 (soir, demande de Leans) : 3 envois Ayle&Co de la file B a 22:00 (Apocalypse 21:4), 23:00 (Elie 1 Rois 19), 23:45 (Humour « connait le chemin »). Exception ponctuelle aux creneaux 03:00/09:00/17:00.

## THEME 7 : « WE THE PEOPLE WEEKLY » (video americaine du lundi, decision de Leans le 27/11 21:32)
- Chaque LUNDI a 13:00 Paris (7:00 cote Est), a partir du lundi 30/11, sur TOUS les comptes actuels : Instagram @laterreduprince et @aytenseigne (theme instructif), TikTok (lundi 13:00), YouTube TheOne (la tache de 09:05 du lundi l'envoie pour 13:00 le jour meme), Ayle&Co en differe. Jamais Aylecreate ni 1minute augabon.
- Format : 1 min 30, EN ANGLAIS (voix off anglaise americaine ElevenLabs, sous-titres en anglais), photos Unsplash UNIQUEMENT (pas de Kling, pas de visage de personnalite politique identifiable en gros plan ; Capitole, Cour supreme, drapeau, foule, documents, etc.), logo, musique douce.
- Contenu : recapitulatif de la semaine aux Etats-Unis sur ce qui est en discussion ou vient d'etre decide : projets de loi au Congres, amendements, decisions et audiences de la Cour supreme et des cours federales, decrets presidentiels, lois d'Etat marquantes. 4 a 6 sujets, chacun : ce que c'est, ou ca en est, ce que ca change concretement pour l'Americain moyen. Accroche forte en 2 s, appel final (follow / like / commente ton avis).
- Angle (demande de Leans) : public cible americain attache a la Constitution et aux libertes individuelles. Choisir et prioriser les sujets qui interessent ce public (Constitution et Bill of Rights, deuxieme amendement, liberte d'expression et de religion, droits des parents, frontieres et immigration, impots et depenses publiques, droits des Etats, securite) et utiliser son vocabulaire (« your rights », « taxpayers », « the Constitution »). NE JAMAIS nommer un parti comme cible, ne jamais ecrire « Republicans » pour designer le public, pas de consigne de vote.
- Exactitude obligatoire : chaque fait verifie le jour meme par recherche web dans au moins 2 sources fiables (congress.gov, supremecourt.gov, federalregister.gov, whitehouse.gov, sites d'Etats, grands medias) ; dates, numeros de lois et votes exacts ; aucune invention, aucune rumeur, ne pas presenter un projet comme une loi adoptee ; ne jamais citer les sources ni les outils dans la video ou la description (regle de discretion), mais les noter dans planning/<date>.md.
- REGLE AUDIO : exception a la regle « tout en francais » pour CE theme seulement : `python3 outils/check_langue.py` doit donner [en] sur toutes les fenetres avec voix. Toutes les autres videos restent 100 % en francais.
- Production : par la tache de 14:47 du DIMANCHE (pour le lundi 13:00), apres recherche des actualites de la semaine.
- VOIX ANGLAISE RETENUE (29/11, a garder) : Reid - Corporate Training & E-Learning, voice_id `wrHdxd5OU8KhX2yo1gWt` (americain, calme, posé). ~1 190 credits pour 72 s.
- Description et hashtags en anglais : #wethepeople #constitution #congress #supremecourt #news (3 a 5 selon la plateforme), titre YouTube <= 70 caracteres avec #shorts.

## THEME 8 : « WE THE PEOPLE WEEKLY FRANCE » (video francaise du dimanche soir, decision de Leans le 27/11 21:44)
- Chaque DIMANCHE a 19:00 Paris, a partir du dimanche 29/11, sur TOUS les comptes (Leans, 27/11 22:09 : @laterreduprince inclus) : Instagram @laterreduprince ET @aytenseigne, TikTok (dimanche 19:00, creneau en plus de 05:00 et 11:00), YouTube TheOne (la tache de 09:05 du dimanche l'envoie pour 19:00 le jour meme), Ayle&Co en differe. Jamais Aylecreate ni 1minute augabon.
- Format : 1 min 30, EN FRANCAIS (voix Bass), photos Unsplash UNIQUEMENT (Assemblee nationale, Senat, Conseil constitutionnel, Elysee, Matignon, rues, foules, documents ; pas de gros plan de personnalite politique identifiable), logo, musique douce.
- Contenu : ce qui se passe en France et ce qui est en discussion : projets et propositions de loi a l'Assemblee et au Senat, budget, decrets, decisions du Conseil constitutionnel et du Conseil d'Etat, grandes reformes et mesures qui changent la vie quotidienne (impots, travail, logement, sante, securite, ecole). 4 a 6 sujets : ce que c'est, ou ca en est, ce que ca change concretement. Accroche forte en 2 s, appel final (abonne-toi, like, donne ton avis en commentaire).
- Ton : factuel et equilibre (aucune orientation demandee par Leans pour la France) ; pas de consigne de vote, pas d'attaque personnelle.
- Exactitude obligatoire : chaque fait verifie par recherche web dans au moins 2 sources fiables (assemblee-nationale.fr, senat.fr, legifrance.gouv.fr, vie-publique.fr, conseil-constitutionnel.fr, grands medias) ; ne jamais presenter un projet comme une loi adoptee ; ne jamais citer les sources ni les outils dans la video ou la description, mais les noter dans planning/<dimanche>.md.
- Controle de langue : [fr].
- Production : par la tache de 14:47 du SAMEDI (avec les videos du dimanche et l'episode de Liam), actualites de la semaine jusqu'au samedi.
- YouTube le dimanche : la tache de 09:05 du dimanche envoie dimanche 19:00 (France), lundi 05:55 (Liam), lundi 09:00 (pas de 17:00 ce dimanche-la).
- Budget ElevenLabs : ~1 300 credits par edition ; priorite derriere Liam et la video americaine, devant la rotation 16:00.

## NOTES TECHNIQUES DU 28/11
- generic_build.py accepte maintenant une scene video : si src/<nom>.mp4 existe, la scene est le clip (sans son, etalonne, sous-titres et logo par-dessus). Clip Kling : seg 4,6 + fondu 0,4 = 5 s. Plus besoin d'overlay compose : vidIQ ne sert qu'a recuperer le clip (vidiq_video_upload de l'URL Kling, puis compose 1 scene 5 s = 2 credits, telechargement assets.vidiq.com).
- La session n'a que 2 CPU et 8 Go : ne JAMAIS lancer deux rendus generic_build longs en parallele (OOM du rendu France le 28/11). Une video de 75 s prend ~12 min de rendu final.
- check_langue.py : passer la duree en 2e argument pour les videos de plus de 60 s (ex. 85).

## NOTES DU 29/11
- Instagram : vidIQ refuse 05:00 pour la Biblique le lundi (pacing « too_close » avec Liam 05:55 sur @laterreduprince) -> Biblique du lundi a 06:55.
- Bilan TikTok du 29/11 (@collabo777) : Liam ep1 47,1 K vues ; autres videos depuis le 25/11 : 173 a 608 vues (moyenne ~310). Seuil de 100 vues depasse.
- outils/modeles/cfg_2026-11-30/mkcaps.py : decoupe automatique des sous-titres a partir des segments (videos longues).

## DECISION DU 29/11 (Leans) : ECONOMIE DE CREDITS JUSQU'AU 14/12
- ElevenLabs : il reste ~4 200 credits (reset le 14/12). On REDUIT les formats 45 s : privilegier les formats courts (~15-30 s, ~220-300 credits). Histoire Vraie et Liam gardent leur duree necessaire.
- Kling (210 credits, ~48 credits par video) : UNIQUEMENT Serie Histoire Vraie et L'histoire de Liam. Plus de Kling pour le Biblique (Unsplash a la place).
- Ne jamais depasser les credits restants ; si un budget manque, sauter la video et le signaler a Leans.

## PRECISIONS DU 29/11 (Leans) : mode economie jusqu'au 14/12 puis retour normal
- Jusqu'au 14/12 : Histoires Vraies ~60 s (~500 credits ElevenLabs) au lieu de 90 s ; videos du quotidien = brouillons deja produits/programmes en priorite, nouvelles videos seulement si les credits le permettent ; Kling : priorite Liam (ep3 07/12, ep4 14/12), puis Histoire Vraie, le reste en Unsplash.
- A partir du 14/12 (reset ElevenLabs) : RETOUR AU RYTHME HABITUEL (2 videos/jour, formats 45 s, Kling 4/semaine selon credits). Point avec Leans le 14/12 pour confirmer.

## KLING : ARBITRAGE DES CREDITS JUSQU'AU 20/12 ET APRES (decision de Leans le 30/11 22:12)
- Solde Kling reel au 30/11 : 210 credits (forfait Standard, renouvellement le 20/12, allocation habituelle 660/mois). 1 clip de 5 s = 50 credits.
- RESERVE jusqu'au 20/12 : Liam ep. 3 (07/12), ep. 4 (14/12), ep. 5 (jeudi 17/12) = 150 credits. Reste libre : 60 = UN seul autre clip avant le 20/12 (Serie Histoire Vraie). Tous les autres creneaux Kling prevus (Biblique dimanche/jeudi, Histoire Vraie) passent en Unsplash seul jusqu'au 20/12 : ne pas generer d'essai, ne jamais depasser la reserve de Liam.
- A PARTIR DU 20/12 (apres renouvellement) : verifier le solde avec query_membership_and_credits, puis ordre de priorite : 1) Liam (2 clips par semaine), 2) Serie Histoire Vraie (1 clip par video, mercredi et samedi), 3) Biblique Kling seulement s'il reste des credits. Nombre de clips Histoire Vraie du mois = (solde - besoin de Liam jusqu'au renouvellement suivant) / 50, arrondi vers le bas. Les videos Histoire Vraie sans clip restent en Unsplash seul.
- Regles Kling inchangees : aucun personnage qui parle, enable_audio false, aucun visage d'une personne reelle pour l'Histoire Vraie (scenes d'epoque, objets, lieux, silhouettes de dos), pas de generation d'essai.

## RYTHME A PARTIR DU 14/12 ET ORDRE DE PRIORITE (decision de Leans le 30/11 22:12 : « on fait comme cela »)
- Liam : 2 episodes par semaine, LUNDI et JEUDI 05:55, sur tous les comptes (memes regles que le lundi). Le jeudi est produit le MARDI (tache de 14:47, car la tache YouTube de 09:05 du mercredi doit l'avoir) et envoye par la tache de 09:05 du MERCREDI : mercredi 17:00, jeudi 05:55 (Liam), jeudi 09:00 (pas de 03:00 jeudi). Le lundi reste produit le samedi. Instagram : la Biblique du jeudi passe a 06:55 sur @laterreduprince (pacing « too_close » avec Liam 05:55, comme le lundi). TikTok : l'episode du jeudi prend le creneau du vendredi 05:00 (jamais avant sa sortie Instagram). ep. 4 = lundi 14/12, ep. 5 = jeudi 17/12, puis dans l'ordre de la bible (series/liam/README.md et bible Claude Docs).
- Le reste du rythme est inchange : Biblique 05:00 chaque jour ; Histoire Vraie mercredi et samedi 10:00 ; rotation 16:00 les autres jours ; theme 7 lundi 13:00 ; theme 8 dimanche 19:00 ; TikTok 05:00 et 11:00 (+ lundi 13:00, dimanche 19:00) ; YouTube 3 envois par jour maximum.
- ElevenLabs se remet a zero le 14/12 (~40 000 credits). Ordre de priorite si les credits manquent : 1) Liam (~1 200 par episode), 2) theme 7 (~1 300), 3) theme 8 (~1 300), 4) Biblique 05:00, 5) Histoire Vraie, 6) rotation 16:00 (supprimee en premier). Estimation : ~9 000 credits par semaine, donc limite ; verifier account_get_usage chaque jour.
- Prompts des taches « VYLE production quotidienne » et « VYLE envois YouTube 09:05 » mis a jour le 30/11 pour ce rythme (premier jeudi : ep. 5 le 17/12, produit le mardi 15/12, envoye le mercredi 16/12).

## BIBLIQUE : QUALITE (demande de Leans le 30/11 22:12 : toucher l'ame et le coeur, pousser a changer)
Objectif : une video Biblique doit faire ressentir quelque chose et donner un pas concret a faire aujourd'hui, pas decorer un verset.
- Sources : tout le canon. Rotation sur la semaine : 1 Psaume, 1 recit de l'Ancien Testament, 1 prophete (Esaie, Jeremie, Michee, Habacuc...), 1 sagesse (Proverbes, Ecclesiaste, Job, SIRACIDE), 1 Evangile, 1 epitre (Romains, Philippiens, Jacques, Hebreux, 2 Corinthiens, 1 Pierre...), 1 libre. Ne jamais reprendre un verset deja utilise depuis 60 jours (deja pris : Esaie 40:31, Matthieu 6:34, Josue 1:9, Lamentations 3:22-23, Psaume 23, Apocalypse 21:4, 2 Corinthiens 11:14, plus les recits David, Joseph, Daniel, Moise, Jonas, Noe, Jericho, Pierre, Elie, fils prodigue, tempete calmee, Proverbes 3 « confie-toi », Genese 15:5 (29/11), Psaume 46 (30/11), Philippiens 4:13 (01/12), Michee 7:8 (02/12), Ecclesiaste 3:11 (03/12), Luc 17:17 (04/12), Genese 33:4 Jacob et Esau (05/12), Psaume 30:6 (06/12), Jean 1:9 (Liam ep3, 07/12)).
- Pistes de passages (references a verifier avant usage) : Ps 27, Ps 34:19, Ps 126:5, Esaie 41:10 et 43:1-2, Jeremie 29:11, Michee 7:8, Habacuc 2:3, Proverbes 4:23 et 24:16, Ecclesiaste 3:1 et 9:10, Job 8:7, Romains 5:3-4, 8:28 et 12:2, Philippiens 3:13-14, 4:13, Galates 6:9, 2 Corinthiens 4:16-18 et 5:17, Hebreux 12:1-2, Jacques 1:2-4, 1 Pierre 5:7, Matthieu 11:28, Jean 16:33 ; Siracide 2:1-6 (l'epreuve), 6:14-16 (l'ami fidele), 11:21-22 (faire confiance et travailler).
- Verification des citations : Louis Segond 1910 verifie mot a mot par recherche web, comme avant. SIRACIDE : absent de la Segond 1910 (livre deuterocanonique). Citer la traduction Crampon (domaine public) UNIQUEMENT si le texte exact est verifie sur une source fiable ; sinon paraphraser sans guillemets (« le Siracide dit que... »). Dire « le livre du Siracide » a l'oral, jamais plus d'un Siracide par 10 jours.
- Structure de 33 s (~85 mots) : 1) 0 a 2 s : nommer ce que la personne pense ou cache sans le dire (« Tu fais semblant d'aller bien. »), jamais une formule generique ; 2) le verset en une phrase, avec la reference dite a voix haute ; 3) le retournement : ce que ca change pour AUJOURD'HUI, avec un geste concret (« Ce soir, avant de dormir, dis ceci a voix haute... ») ; 4) une phrase de fin qui nomme une identite ou un defi (« Tu n'es pas en retard. Tu es en chemin. »), puis une question precise en commentaire, variee d'une video a l'autre (pas toujours « Ecris Amen »).
- Ecriture : tutoiement, phrases courtes, un detail concret (un lieu, une heure, un geste), une seule idee par video, aucune formule toute faite (« Dieu t'aime, crois en toi »). Ponctuation pour le rythme : points, virgules, un silence apres la phrase cle. Voix Bass lue plus lentement sur la phrase du verset.
- Image et son : une image par phrase, expressive et sobre (pas de sourires de banque d'images), premiere image titree, sous-titres mot a mot, mot cle en jaune, musique douce de piano ou nappe qui monte au retournement.
- Controle avant publication (toutes videos) : relire le script comme un spectateur qui scrolle. Si l'accroche ne fait pas arreter le pouce, ou si la fin n'appelle pas un commentaire, reecrire avant de generer la voix (1 seule prise de voix).

## QUALITE DE TOUTES LES VIDEOS (decision de Leans le 30/11 22:12 : « ameliore toutes les videos »)
- Accroche : 2 propositions par script, garder la plus forte ; elle parle d'un probleme ou d'une emotion reconnaissable, pas d'une generalite.
- Une idee, un detail precis (chiffre, lieu, objet), un retournement, une fin qui boucle ou qui lance un commentaire.
- Storytime et Humour : situation tres reconnaissable, chute dans les 5 dernieres secondes, question de commentaire precise. Motivation : un geste a faire aujourd'hui. Histoire Vraie : accroche choc, un fait verifie par minute, chute documentee.
- Montage : cadrage lisible a l'ecran du telephone, images changeant toutes les 2 a 3 s, sous-titres synchronises, mixage voix devant musique, controle de langue.
- Chaque message du soir : en une ligne, ce qui a ete ameliore et ce qu'on ameliorerait ensuite.

## BIBLIQUE : TON, JOUR ET SOURCES (precisions de Leans le 30/11 22:29, a suivre avec « BIBLIQUE : QUALITE »)
- Sources : Ancien Testament, Nouveau Testament, Siracide, Proverbes (et Psaumes, Ecclesiaste, Job, prophetes). Alterner pour ne jamais enchainer deux fois le meme type de source.
- Ton : celui d'un pasteur et d'un prophete, expert en creation. Impactant, emouvant, qui change une vie, parfois defiant : il interpelle, il bouscule la tiedeur et l'excuse, puis il releve. Autorite tendre : verite d'abord, consolation ensuite, appel a agir a la fin. Pas de ton de coach motivationnel, pas de cliche, pas de culpabilisation cruelle.
- Limite prophetique : parler AU NOM DE L'ECRITURE (« la Parole dit », « Dieu a promis dans ce verset ») ; ne jamais inventer de promesse, de revelation ni de prediction personnelle (« Dieu va te donner un travail / un mari / de l'argent ») ; ne pas culpabiliser les gens malades, endeuilles ou en detresse. Un defi vise l'action (pardonner, reprendre, se lever, remercier), jamais la honte.
- Adapte au jour de publication (choisir le verset ET l'angle) :
  - Lundi : reprendre, se lever, premier pas. Mardi : persevérer quand c'est dur. Mercredi : milieu de semaine, fatigue, ne pas lacher. Jeudi : patience et confiance en attendant. Vendredi : gratitude, finir ce qui est commence. Samedi : repos, pardon, famille, reconcilier. Dimanche : louange, nouveau depart, s'offrir a Dieu.
  - Dates particulieres : la periode de l'Avent (decembre : attente, lumiere, esperance), le 24 et 25/12 (naissance du Christ), le 31/12 et le 01/01 (bilan, nouveau depart). Le calendrier s'ecrit dans planning/<jour>.md.
- Variete du ton sur la semaine : 3 videos emouvantes (consolation, relevement), 2 defiantes (reveil, passage a l'action), 2 d'esperance et de promesse.
- Siracide et Proverbes : sagesse pratique (amitie, parole, travail, orgueil, patience). Verifier le texte avant guillemets (Segond 1910 pour les Proverbes ; Siracide selon la regle de « BIBLIQUE : QUALITE »).

## SOUS-TITRES ANIMES REMOTION (test valide 30/11)

Principe : ffmpeg construit le fond SANS sous-titres, Remotion rend UNIQUEMENT un calque transparent (mots qui poppent un par un, mots cles jaunes #FFE45E, carte "dossier" machine a ecrire, titre de couverture en cascade), puis ffmpeg compose le calque, ajoute logo (overlay=36:120) et audio. Projet : outils/remotion/ (src/Overlay.tsx, data.exemple.json = format des donnees).

Installation dans une session neuve : cd outils/remotion && npm install ; Chrome systeme : --browser-executable=/usr/bin/google-chrome.
Rendu calque : npx remotion render Overlay out/overlay.webm --codec=vp8 --image-format=png --pixel-format=yuva420p --concurrency=2 --browser-executable=/usr/bin/google-chrome
Composition : decodeur libvpx pour lire l'alpha (-c:v libvpx -i overlay.webm), puis overlay.

Mesures : calque de 49 s rendu en 448 s (concurrency 2), pic memoire 653 Mo. Ne JAMAIS lancer deux rendus lourds en parallele (session 2 CPU / 8 Go).

Perimetre d'application (budget temps de la tache de production) :
- Remotion : Liam, Histoire Vraie, Biblique 05:00, themes 7 et 8.
- ffmpeg classique conserve : rotation 16:00 (et tout format si le temps de la session manque).
Regles inchangees : logo, couverture, pas de whoosh, zone de securite (sous-titres y~1360, accroches y~1690).
A ameliorer : timing mot par mot reel via Whisper (le test interpole par longueur de mots dans les phrases existantes).

## POINT DU 14/12 : SUJETS A DISCUTER (ajout 02/12)
- Video Roblox : idee inspiree du reel alex.openart.ai "Claude + Shorts = $753/day" (capture : references/roblox-idee-claude-shorts-753j.jpg). A discuter : format, angle, compte, quota Kling/ElevenLabs apres reset 14/12.
- Programmation des posts : evaluer un outil complementaire a vidIQ (voir reponse du 02/12 : Whisper pour timing mots, analytics vidIQ pour heures, Postiz en secours si quota YouTube bloque).
- Postiz (02/12, demande de Leans) : a discuter pour publier sur d'autres comptes que Leans va creer (nouveaux comptes a lister le 14/12 : plateformes, noms, series).
- Video Roblox, suite (02/12) : reel complet enregistre (references/roblox-idee-openart-mcp-reel.mp4, 25 s). Contenu : connecteur personnalise OpenArt MCP (https://mcp.openart.ai/mcp) ajoute dans Claude, generation de videos jusqu'a 5 min "vibe direct", exemples de Shorts Roblox avec vues. Le chiffre "$753/day" n'est pas prouve (reel promotionnel, "comment mcp" pour obtenir le prompt). A verifier le 14/12 : prix OpenArt, qualite, droits, rentabilite reelle d'une chaine Roblox.
- Video Roblox, options a comparer le 14/12 : (a) Kling clips 5-10 s (50 credits / 5 s, ~300 credits pour 30 s, ~1 video/mois), (b) images generees animees + sous-titres Remotion (moins cher), (c) OpenArt MCP (prix a verifier). A verifier aussi : droits Roblox et monetisation YouTube.

## DECISION 04/12 : DUREES REDUITES FRANCE ET USA (credits ElevenLabs) - PRIME SUR LE PROMPT DE PRODUCTION
Decision de Leans (04/12 19:18, option 3). Cause : 3 252 credits ElevenLabs restants, remise a zero le 14/12 a 12:23, besoins ~7 400.
- Video France (dimanche 19:00) et video USA (lundi 13:00) : ~1 min au lieu de 1 min 30 (~850 et ~790 credits) jusqu'au 14/12. Le prompt de production dit encore "1 min 30" : cette decision prime.
- Liam reste a 1 min 30 (~1 230). Ordre inchange : Liam > USA > France > Biblique > Histoire Vraie > rotation.
- Calcul pour samedi 05/12 et dimanche 06/12 : Liam ep3 1 230 + France 850 + USA 790 = 2 870 sur 3 252 -> reste ~380 : une seule Biblique courte (06/12) possible. Histoire Vraie et rotation : sautees. Biblique du 07/12 au 13/12 : sautee si moins de 234 credits disponibles (verifier account_get_usage).
- Semaine du 12-13/12 : les besoins (Liam ep4 + France + USA ~2 870) depassent ce qui restera : a decider avec Leans avant (credits a acheter ou autre reduction). Prevenir Leans dans le message de la tache du 05/12.

## RUBRIQUE HEBDOMADAIRE : CONCEPTS JAPONAIS (decision de Leans du 06/12)
Inspiration : carrousel du compte reussitebrutale (7 concepts : kaizen, wabi-sabi, shoganai, enryo, choshin, ma, shinrin-yoku). Captures non conservees : ne JAMAIS copier ses textes, ses visuels, son titre ni son angle « un psychologue japonais affirme » (non verifie, ne pas reprendre).
- Rythme : 1 video par semaine, le VENDREDI a 16:00 (creneau de rotation 16:00, a la place de Humour/Motivation/Storytime ce jour-la), a partir du vendredi 18/12 (rotation 16:00 sautee jusqu'au 14/12 pour cause de credits). Format court (~15 s, ~220 credits), Instagram + TikTok + YouTube selon les files habituelles.
- Un concept par video, dans cet ordre : kaizen, wabi-sabi, shoganai (shikata ga nai), ma, shinrin-yoku, choshin, enryo ; puis d'autres (ikigai, gaman, mono no aware, etc.) sans repeter avant 60 jours.
- Texte 100 % original, en francais, ton direct : accroche qui nomme un vecu concret (ex. « tu veux tout regler aujourd'hui »), le mot japonais + sa traduction, 1 geste simple a faire ce soir, question finale en commentaire.
- Exactitude obligatoire : verifier chaque definition dans au moins 2 sources fiables avant d'ecrire (le carrousel simplifie ou deforme certains termes, notamment enryo = reserve/retenue, et shoganai = « on n'y peut rien »). Ne rien inventer, ne pas presenter un concept comme une methode medicale. Shinrin-yoku : terme forge en 1982 par l'agence forestiere japonaise (a reverifier avant publication).
- Aucun personnage reel, photos Unsplash uniquement (paysages, nature, calligraphie generique), pas de kanji recopies sans verification, musique douce, regles habituelles (logo, couverture titree, controle de langue [fr]).
- Le prompt de production (rotation « Humour / Motivation / Storytime ») n'a pas ete modifie : cette section prime pour le vendredi.

## COMPTE INSTAGRAM @ayraconte : UNIQUEMENT L'HISTOIRE DE LIAM (decision de Leans le 06/12/2026) - PRIME SUR TOUT CE QUI PRECEDE
- @aytenseigne a ete renomme @ayraconte (meme compte, platformAccountId 29718777424372484).
- Desormais, @ayraconte ne recoit QUE les episodes de « L'histoire de Liam » (Liam Manasse). Plus de Storytime, Humour, Instructif, Serie Histoire Vraie, We The People Weekly (USA et France), Biblique ni Motivation sur ce compte.
- Toute mention de @aytenseigne ailleurs dans ce fichier (themes, hashtags, themes 7 et 8, rythme) doit etre lue comme @ayraconte, avec cette restriction. Ne pas creer de destination @ayraconte pour une autre video que Liam.

## DECISION 09/12 12:11 : SEMAINE 12-14/12 SANS ACHAT DE CREDITS (Leans : « Gere ») - PRIME SUR LE PROMPT DE PRODUCTION
Contexte : ElevenLabs 92 credits, remise a zero le 14/12 ~12:23. Aucun achat n'est fait (Leans n'a pas choisi d'acheter).
- Samedi 12/12 et dimanche 13/12 : NE PAS produire Liam ep. 4, France n°3 ni USA n°3 (credits insuffisants). Ne rien depenser en ElevenLabs/Kling. Ne publier que ce qui est deja en file (YouTube file B, TikTok file).
- Lundi 14/12 : la tache de 14:47 verifie account_get_usage (apres la remise a zero de 12:23). Si les credits sont revenus, elle produit Liam ep. 4 (publication MARDI 15/12 05:55 sur tous les comptes, a la place du lundi) puis ep. 5 produit mardi 15/12 pour JEUDI 17/12 05:55. Ensuite rythme normal lundi/jeudi.
- France n°3 et USA n°3 : reportes (pas de rattrapage la meme semaine). La reprise des themes 7 et 8 se decide au point du 14/12 avec le budget de credits.
- Biblique 05:00 reprend a partir du 15/12 (budget a rediscuter le 14/12).
- Si Leans achete des credits ElevenLabs avant samedi 12/12 : annuler cette decision et revenir au planning normal (ep. 4 lundi 14/12 05:55).

## LIAM : PRONONCIATION D'EJAY (decision de Leans du 13/12)
Le personnage Ejay Baptiste (ex-Elias) se prononce « i-djé ». Texte affiche et description : « Ejay ». Texte de narration envoye a ElevenLabs : « Idjé ». Controler a l'ecoute avant publication.

## NOTES DU 14/12
- ElevenLabs remis a zero le 14/12 : forfait de 30 092 credits (et non 40 000). Couts mesures eleven_v4 : ~0,5 credit par caractere (v71 1 216 car. = 608 ; v72 383 car. = 192 ; v73 272 car. = 136). La generation renvoie maintenant les temps de chaque mot pour les textes courts (sous-titres sans ASR).
- References Kling _pad de Victor creees (series/liam/personnages/kling_ref/victor_*_pad.jpg).
- Liam ep. 4 (Le prototype) : script ecrit a partir de la ligne de la bible (pas de script detaille pour les ep. 4 a 11) ; le texte complet est dans planning/2026-12-15.md et outils/modeles/cfg_2026-12-14/v71.py.


## DECISION 15/12 07:25 : TOUT PROGRAMMER EN MEME TEMPS, PLUS DE TACHE 09:05 (Leans : « Fait toujours toutes les programmations en meme temps desormais. Plus 9h » puis « Gere ») - PRIME SUR LES PROMPTS
- La tache « VYLE envois YouTube 09:05 » est DESACTIVEE. La tache de production (14:47) programme tout d'un coup pour chaque video qu'elle produit : Instagram, TikTok ET YouTube.
- YouTube : la production fait elle-meme les envois (vidiq_social_post_draft_update avec publishAt futur + privacyStatus public, puis vidiq_social_post_publish du seul publicationId de la chaine concernee). Quota vidIQ gratuit : 3 envois par jour, remise a zero 09:00 Paris ; la production de 14:47 est dans la journee de quota courante. Au plus 3 envois par run, un seul par creneau, jamais sans publishAt.
- Creneaux YouTube : prochains libres parmi 17:00 (aujourd'hui), 03:00 et 09:00 (lendemain), plus les creneaux speciaux deja fixes (Liam lundi et jeudi 05:55, France dimanche 19:00, USA lundi 13:00). Ordre : Liam, France, USA, Biblique/Histoire Vraie du jour, rotation, puis file TheOne puis file B (Ayle&Co). TheOne avant Ayle&Co ; jamais deux fois la meme video sur la meme chaine. Verifier vidiq_social_post_list avant d'envoyer.
- Si le quota empeche d'envoyer toutes les videos : le reste attend le run du lendemain (file planning/youtube_file.md).
- Fait le 15/12 07:30 : v71 Liam ep4 (15/12 09:00), v73 Motivation (15/12 17:00), v72 Biblique (16/12 03:00) envoyes sur TheOne depuis le chat.

## NOTES DU 15/12 (tache de production)
- References Kling _pad de Nadia creees (series/liam/personnages/kling_ref/nadia_*_pad.jpg, fond gris uni, ratio 0,5). Clip ep. 5 conforme (meme visage, bouche fermee).
- Kling : 10 credits restants au 15/12 apres ep. 5 (Liam) et l'Histoire Vraie du 16/12 (casse d'Anvers). Plus aucun clip possible avant le renouvellement du 20/12 : l'Histoire Vraie du samedi 19/12 se fait en Unsplash seul.
- ElevenLabs : 27 734 credits restants au 15/12 16:30 (cout mesure ~0,5 credit/caractere : ep. 5 721, Biblique 175, Histoire Vraie 62 s 526).
- YouTube : la tache de 14:47 n'a eu que 2 creneaux libres (16/12 09:00 et le creneau special Liam) ; la 3e video (v76) attend le 16/12 17:00 en tete de « A envoyer ».
- Le modele ASR sherpa-onnx n'est plus present dans une session neuve : le telecharger dans /home/claude/asr (pas dans le depot) avant asr_segments.py / check_langue.py, et pip install sherpa-onnx soundfile.

## NOTES DU 17/12 (tache de production)
- Rubrique concepts japonais lancee : v80 kaizen (vendredi 18/12 16:00). Prochain : wabi-sabi le vendredi 25/12 (verifier la definition dans 2 sources).
- ElevenLabs : 26 980 credits restants au 17/12 15:20 (v79 259, v80 148). Remise a zero ~14/01.
- File B Ayle&Co : 10 videos en attente (n°30 a 39) ; elle ne se vide pas tant que TheOne prend les 3 envois quotidiens (2 a 3 nouvelles videos par jour).

## NOTES DU 18/12 (tache de production)
- Tache coupee a 15:01 (limite d'utilisation hebdomadaire), reprise a 17:22 : voix et photos deja payees recuperees dans /home/claude/work ; seul le creneau YouTube 17:00 a ete perdu.
- vidIQ : « scheduledFor » d'une destination YouTube s'affiche null dans draft_get et apres la modification d'une autre destination. Par securite, refaire un draft_update YouTube avec publishAt juste avant de publier, et publier la revision renvoyee.
- generic_build : un grain « noise=alls=7 » produit un fichier de ~80 Mo pour 78 s. Reencoder (crf 25, maxrate 4500k -> 44 Mo) avant de pousser (limite GitHub 100 Mo).
- Versets utilises en plus (regle des 60 jours) : Esaie 43:18-19 (07/12), Galates 6:9 (15/12), Matthieu 11:28 (16/12), Habacuc 2:3 (17/12), Luc 8:17 (Liam ep5, 17/12), Psaume 103:2 (18/12), Proverbes 15:1 (19/12).
- Credits au 18/12 : ElevenLabs 26 066 ; Kling 76 (reserves a Liam ep. 6, produit le samedi 19/12).

## NOTES DU 19/12 (tache de production)
- generic_build.py : le rendu se fait maintenant en 2 temps (base xfade sans texte, puis textes et logo par tranches de 15 s). L'ancien rendu en une passe etait tue par manque de memoire a 70 s (30 scenes + 55 textes). Une video de 85 s prend ~4 min. Rien a changer dans les cfg. Pour les guillemets, coller avec « ~ » (« «~texte~» ») pour eviter un guillemet seul a la ligne.
- Photos : verifier aussi les PELUCHES, jouets et emballages (personnages et marques proteges).
- Kling : 26 credits au 19/12 (renouvellement le 20/12 : verifier le solde avant l'Histoire Vraie du mercredi 23/12). Ne pas faire poser un objet « au premier plan » par un personnage vu au fond : le modele ajoute une 3e main.
- TikTok : echecs definitifs le 17/12 11:00, 18/12 05:00 et 18/12 11:00 (v77, v74, v78). A chaque run, verifier les statuts « failed » ; un episode de Liam en echec est reprogramme avant l'episode suivant.
- Versets utilises en plus (regle des 60 jours) : Romains 13:12 (20/12), Matthieu 25:13 (Liam ep6, 21/12).
- ElevenLabs : 24 032 credits restants au 19/12.

## DECISION 19/12 21:02 : NOUVELLE SERIE « AYLE T'ENCOURAGE » (PRIME SUR LE RESTE EN CAS DE CONFLIT)
Validee par Leans le 19/12/2026. Le nom de la serie est exactement « Ayle t'encourage » (rien d'autre dans le titre de serie).
- Rythme : 1 video par JEUDI a 20:00 (Europe/Paris), premiere le jeudi 24/12/2026. Produite le MERCREDI par la tache 14:47 (en plus du reste). Instagram @laterreduprince ET @ayraconte a 20:00, TikTok creneau 20:00 du jeudi RESERVE dans planning/tiktok_file.md, YouTube TheOne programme jeudi 20:00 (creneau special, comme Liam 05:55 ; jamais deux videos sur le meme creneau). Jamais Aylecreate ni 1minute augabon.
- Duree : 10 secondes, format vertical 9:16, voix off francaise (Bass, ElevenLabs) ~25 mots maximum, clip Kling de 3 s, SANS personnage qui parle (aucune synchro labiale, son du clip jamais utilise), controle outils/check_langue.py ([fr]).
- Personnage : toujours Liam Manasse (references visage ET silhouette de series/liam/personnages/ : image_1 portrait + image_2 pied, « exactly the same face, body shape, height and proportions as the reference images »). Liam est a l'image presque tout le temps, TOUJOURS face camera, sous plusieurs ANGLES (face, trois quarts, profil, gros plan) : 4 images fixes Kling (text/image_to_image avec references) lentement animees (zoom, leger mouvement) + 1 clip Kling de 3 s (Liam face camera, regard direct, expression touchante), + 1 ou 2 photos Unsplash intercalees qui ILLUSTRENT la phrase dite (champ qui bourgeonne, aube apres tempete, chemin ouvert...). Le DECOR change a chaque episode (Paris, Budapest, ciel, volcan, restaurant, maison, montagne, plage...) et les HABITS aussi (jamais deux fois la meme tenue d'affilee ; decrire la tenue dans chaque prompt). Verifier visage et carrure sur chaque plan ; si ca derive, remplacer le plan par une photo Unsplash et ne pas le publier.
- Structure : 0-3 s clip Kling Liam face camera + accroche courte dite par la voix (« Ecoute-moi bien »...) ; 3-10 s encouragement ; dernieres 1,5 s signature « Ayle t'encourage » + motif musical de 3 notes TOUJOURS le meme. Sous-titres mot a mot, mot fort en jaune, premiere image titree, logo.
- Texte : encouragements, declarations prophetiques, declarations de delivrance fondes sur la Bible et les Proverbes, PARAPHRASES (ne pas citer de verset, ne pas evoquer la reference). Promesses generales (force, paix, esperance, relevement) ; jamais de promesse precise (guerison, argent, resultat date). Une idee par episode, une phrase finale a retenir. Ne jamais reprendre la meme idee deux semaines de suite. Exemples valides : « Tu n'es pas en retard. Dieu travaille deja sur ta saison. Tiens bon, ca arrive. » ; « Ce qui t'a blesse ne decidera pas de ta fin. Releve-toi, tu es fait pour plus. » ; « Peur, je te dis de partir. Cette semaine, tu marches libre. »
- Musique : une melodie COMPOSEE EN LOCAL a chaque episode (0 credit), style qui change selon le message (piano emotionnel consolation, pad lumineux esperance, cordes qui montent delivrance, guitare douce paix), jamais deux fois le meme style d'affilee, volume 0.2 a 0.25 + sidechain sur la voix, loudnorm -14 LUFS.
- Credits Kling : environ 36 par episode (3 s de clip) + images (~1 credit l'unite). Priorite Kling : Liam d'abord, puis Ayle t'encourage, puis Histoire Vraie. Plus de clip Kling pour les Histoires Vraies tant que le solde du mois ne couvre pas Liam + Ayle t'encourage. Standard = 660 credits/mois, renouvellement le 20 de chaque mois, PAS de report. Au 19/12 21:00 : 36 credits restants (le solde sera remis a 660 le 20/12). Verifier le solde avec query_membership_and_credits avant chaque production, ne jamais lancer de generation d'essai, ne pas relancer en cas d'echec (faire l'episode en Unsplash + images deja obtenues et le noter). Alerter Leans quand il reste moins de 100 credits.
- Marque IA : contenu Kling = isAiGenerated sur TikTok / etiquette IA sur Instagram et YouTube.
- Journal : planning/ayle_encourage.md (date, theme, texte, decor, tenue, style de musique, creneaux, id de publication).

## NOTES DU 20/12 (tache de production)
- Kling renouvele : 686 credits. Besoins jusqu'au 20/01 : Liam ~9 episodes x 50 = 450, Ayle t'encourage ~5 x 36 = 180, soit ~630. Reste ~56 = UN seul clip Histoire Vraie d'ici le 20/01.
- ElevenLabs : 22 815 credits restants (remise a zero ~14/01), soit ~900 par jour.
- Versets utilises en plus (regle des 60 jours) : Michee 5:1 (21/12).
- generic_build.py : ~1 min de rendu par tranche de 15 s, ~6 min pour 90 s. Ne pas enchainer deux rendus avec « while pgrep -f <nom> » : la commande se trouve elle-meme et attend sans fin. Mettre les rendus dans un seul script.
- Video USA : si un texte peut etre signe entre la production et la sortie, dire « As of Sunday ».
- File B Ayle&Co : 19 videos en attente (n°30 a 48) ; elle grossit d'environ 3 par jour et ne se vide pas avec 3 envois YouTube par jour.

## DECISION 20/12 19:15 : NOUVELLE SERIE « CHIFFRES EN CLAIR »
- Nom exact : « Chiffres en clair ». Signature de fin : « Tu paies. Autant savoir où ça va. »
- Format : analyse chiffrée de l'actualité économique et des finances publiques françaises, 100 % photos Unsplash (aucun Kling), AVEC voix off française (Bass) (décision Leans 20/12 19:19), photos Unsplash uniquement, musique locale discrète, vidéo verticale d'environ 1 min (environ 900 crédits ElevenLabs), 8 à 9 scènes.
- Structure : accroche « Analyse : ... », une idée et un chiffre clé par scène (chiffre en gras, jaune), conclusion équilibrée, signature. Photos sans visage identifiable.
- Règles : chaque chiffre vérifié dans au moins 2 sources fiables (INSEE, Cour des comptes, OCDE, ministères, presse reconnue). Ton équilibré : ce que demandent les uns, ce que répondent les autres, ce que disent les chiffres. Ne jamais copier le texte, les images ni le logo d'autres comptes. Sources notées dans planning/chiffres_en_clair.md, pas dans la vidéo.
- Créneau : un mardi sur deux à 05:00 Paris (décision Leans 20/12 19:19 : la rotation 16:00 garde sa voix, donc Chiffres en clair toutes les 2 semaines), en plus de la vidéo France du dimanche. Premier épisode : mardi 22/12 à 05:00 si les chiffres sont vérifiés, sinon mardi 29/12. Les suivants : +14 jours à chaque fois. Si les crédits ElevenLabs le permettent après le 14/01, proposer à Leans de passer chaque semaine. Sujet ep1 : budget de l'Éducation nationale 2027 (mouvement lycéen). Vérifier que le créneau 05:00 du mardi est libre dans planning/tiktok_file.md et youtube_file.md.
- Aucun Kling. Priorité ElevenLabs après Liam, Biblique, Ayle t'encourage, thème 7, thème 8.

- Rappel 20/12 19:19 : TOUTES les séries gardent leur voix off (Biblique, Liam, Ayle t'encourage, Histoire Vraie, USA, France, rotation 16:00, Chiffres en clair). Chaque lundi : relever le solde ElevenLabs et Kling et envoyer une ligne à Leans (« ça tient » ou « il faut couper X »).

## DECISION 20/12 19:20 : TOUT AVEC VOIX, DUREES DE VOIX REDUITES JUSQU'AU 14/01
- Leans : toutes les séries gardent la voix off ; si besoin, réduire la durée des vidéos.
- Budget : ~22 800 crédits ElevenLabs le 20/12, remise à zéro le 14/01 -> ~910 crédits par jour maximum. Base de calcul : ~15 crédits par seconde de voix (Bass).
- Durées de VOIX maximales (la vidéo peut durer 1 à 2 s de plus avec musique et signature) :
  - Biblique : 4 fois par semaine à 05:00 (décision Leans 20/12 19:23), mardi, mercredi, vendredi et dimanche ; durée habituelle ~33 s (~350), ne jamais raccourcir
  - Liam (lundi et jeudi 05:55) : 1 min 30 TOUJOURS, ne jamais raccourcir (~1 230, mesuré) (décision Leans 20/12 19:21)
  - Ayle t'encourage (jeudi 20:00) : 10 s (~150)
  - Histoire Vraie (mercredi et samedi 10:00) : durée habituelle ~45 s (~750), ne jamais raccourcir (décision Leans 20/12 19:22)
  - USA (lundi 13:00) : 25 s (~375)
  - France (dimanche 19:00) : 25 s (~375)
  - Rotation 16:00 (Humour / Motivation / Storytime) et concepts japonais du vendredi : 10 s (~150)
  - Chiffres en clair (un mardi sur deux 05:00) : 30 s (~450) (décision Leans 20/12 19:21)
- Si tout sort : ~8 100 crédits par semaine (~1 160 par jour), soit plus que les ~910 disponibles. Leans (20/12 19:22) : gérer en NE PUBLIANT PAS certaines vidéos, sans raccourcir Liam, Biblique ni Histoire Vraie.
- Vidéos sautées tant que le solde est juste, dans cet ordre : 1) rotation 16:00 (lundi, mardi, dimanche) et concepts japonais du vendredi ; 2) si ça ne suffit pas : une Histoire Vraie de temps en temps (garder le samedi). Ne jamais sauter Liam, Ayle t'encourage, USA, France, Chiffres en clair, ni les 4 Biblique. Calcul chaque jour avant de produire : solde restant / jours avant le 14 ; produire seulement ce qui rentre, puis noter dans le planning du jour la vidéo sautée.
- Avec la Biblique à 4 par semaine : ~7 050 par semaine si tout sort ; sans la rotation 16:00 : ~6 450 (~920/jour), à la limite ; une Histoire Vraie sautée de temps en temps suffit. Ecrire le texte à la bonne longueur AVANT de générer la voix (compter ~2,5 mots par seconde) ; ne jamais régénérer une voix pour raccourcir.
- Chaque lundi : vérifier account_get_usage. Si le solde passe sous (jours restants avant le 14 x 890), appliquer l'ordre des vidéos sautées ci-dessus et prévenir Leans. Si le solde est confortable, remettre d'abord la deuxième Histoire Vraie, puis la rotation 16:00. Si le solde est au-dessus, rien à changer.
- Après le 14/01 : refaire le calcul avec le nouveau solde et proposer à Leans de rallonger (Biblique, Histoire Vraie, Chiffres en clair chaque semaine).

## DECISION 20/12 19:25 : TOUT SORT JUSQU'A EPUISEMENT DES CREDITS ELEVENLABS (OPTION C)
- Cette section remplace les règles « vidéos sautées » et « durées réduites » des sections du 20/12 19:20 à 19:24 (sauf Liam 1 min 30, Chiffres en clair 30 s un mardi sur deux, Biblique 4 fois par semaine : mardi, mercredi, vendredi, dimanche).
- Tout sort avec voix et durée habituelle : Biblique ~33 s, Histoire Vraie ~45 s, rotation 16:00 (lundi, mardi, dimanche) et concepts japonais (vendredi) durée habituelle, USA et France durée habituelle, Ayle t'encourage 10 s. On ne saute rien et on ne raccourcit rien.
- Estimation : ~1 000 crédits par jour pour ~920 disponibles : crédits épuisés vers le 8-9 janvier 2027 (remise à zéro le 14/01 vers 12h).
- Chaque jour avant de produire : account_get_usage. Si le solde ne couvre pas une vidéo, ne pas la produire (jamais de voix coupée en plein milieu), passer à la suivante plus courte si elle rentre. Avec les derniers crédits, priorité : Liam > Biblique > Ayle t'encourage > Chiffres en clair > USA > France > Histoire Vraie > rotation.
- Prévenir Leans quand le solde passe sous 5 000 crédits, puis le jour où plus aucune vidéo parlée ne peut sortir. Ne jamais acheter de crédits.

## THEME 9 : « Y'A EU QUOI DANS LE MAPANE TODAY ? » (récap Gabon du samedi, décision de Leans le 20/12 19:47)
- Nom exact de la série : « Y'a eu quoi dans le Mapane today ? » (Leans a écrit « Y-a eu quoi dans le Mapane today ? »). Drapeau 🇬🇦 dans le titre et la première image.
- Chaque SAMEDI à 19:00 Paris (même heure à Libreville), à partir du samedi 26/12/2026 (Leans : « tout de suite »). Instagram @laterreduprince (PAS @ayraconte, réservé à Liam et Ayle t'encourage), TikTok samedi 19:00 (créneau à réserver dans planning/tiktok_file.md), YouTube TheOne samedi 19:00 (créneau spécial), Ayle&Co en différé. JAMAIS Aylecreate ni 1minute augabon.
- Format : 1 min 30, en français, voix Bass, photos Unsplash uniquement (Libreville, bord de mer, routes, marchés, drapeau, documents ; aucun gros plan de personnalité politique identifiable, aucune photo de scène réelle), logo, musique douce. Contrôle de langue [fr].
- Contenu (Leans 20/12 19:50 : « c'est mieux histoire Gabon ») : UNIQUEMENT l'histoire politique du Gabon, PAS de récap de l'actualité de la semaine. Un épisode par semaine, dans l'ordre chronologique : période coloniale et marche vers l'indépendance, indépendance 1960, Léon Mba, coup d'Etat de 1964, Omar Bongo, parti unique (PDG), conférence nationale 1990, multipartisme, élections 1993 à 2016, 2009, crise de 2016, 2023 et transition, élection de 2025, etc. Inclure les faits marquants de chaque période (événements, crises, grandes décisions). Faits documentés, ton neutre, dates et noms à l'écran. Accroche forte en 2 s (« En 1964, le Gabon a eu un président pendant 2 jours... »), appel final (abonne-toi pour la suite).
- Images : JAMAIS de vraie photo de personnalité récupérée sur le web, JAMAIS de visage de personne réelle généré (Kling ou autre). Réalisme par : lieux réels Unsplash (Libreville, bord de mer, bâtiments, routes), cartes, drapeau, documents, noms et dates en gros à l'écran, rendu archive (noir et blanc, grain) pour la partie histoire. Si Leans fournit lui-même des photos dont il a le droit (licence, crédit), les placer à l'emplacement prévu.
- Pas de récap d'actualité ni de faits divers de la semaine. Pour les faits historiques : aucun nom de simple particulier ; présomption d'innocence pour les affaires non jugées ; pas de détails choquants.
- Exactitude : chaque fait vérifié dans au moins 2 sources fiables (presse gabonaise reconnue, communiqués officiels, AGP, grands médias internationaux) ; ne jamais présenter un projet comme adopté ; sources notées dans planning/<samedi>.md, jamais dans la vidéo ni la description. Ton factuel et équilibré, pas de consigne de vote, pas d'attaque personnelle.
- Production : par la tâche de 14:47 du VENDREDI. Noter dans planning/mapane.md le numéro et le sujet de chaque épisode pour suivre la chronologie. La tâche de 09:05 n'existe plus : tout est programmé au moment de la production (décision du 15/12).
- Budget : ~1 300 crédits ElevenLabs par édition ; la série sort comme les autres (option C, décision 20/12 19:25), les crédits seront épuisés plus tôt (vers le 6-7 janvier). Priorité avec les derniers crédits : après Chiffres en clair, avant USA.
- Le thème 6 (histoire politique du Gabon) est désormais INCLUS dans cette série (partie 2) : ne pas le lancer séparément.

## BIBLIQUE : EXIGENCE DE QUALITE (décision Leans 20/12 19:50)
- 4 Biblique par semaine (mardi, mercredi, vendredi, dimanche 05:00). Chacune doit être IMPACTANTE et LIFE CHANGING : un seul message fort par vidéo, qui touche une vraie situation (peur, solitude, échec, deuil, dette, attente, culpabilité, colère, addiction), et qui laisse une parole qu'on retient et qu'on a envie d'envoyer à quelqu'un.
- Structure : accroche en 2 s qui parle directement au spectateur (« Si tu lis ça à 5h du matin... ») ; le passage biblique raconté simplement et fidèlement ; le retournement (ce que Dieu fait ou dit) ; une application concrète pour aujourd'hui ; une phrase finale courte et forte.
- Interdit : banalités, phrases génériques de motivation, promesses précises (« tu seras guéri », « tu vas recevoir de l'argent »), ajouts au texte biblique.
- Avant de générer la voix : relire le texte et se demander « est-ce que quelqu'un va s'arrêter de scroller et repartir changé ? ». Si non, réécrire. Varier les livres (règle des 60 jours) et la musique.
- MAPANE ep1 (20/12 19:53, validé par Leans) : produit le VENDREDI 25/12 par la tâche 14:47, sujet « L'indépendance (1960) ». NE PAS le programmer tout de suite : l'envoyer à Leans en aperçu (SendUserFile + message), puis programmer samedi 26/12 19:00 seulement après sa validation. Structure validée : accroche 0-3 s, contexte ~20 s, moment clé ~40 s (dates et noms en gros), conséquences ~20 s, fin ~7 s « La semaine prochaine : ... » + abonne-toi. Musique douce et un peu dramatique. Episodes suivants programmés directement sans aperçu, sauf demande de Leans.

## DECISION 20/12 19:57 : SERIE GABON REPORTEE A MARS 2027
- « Y'a eu quoi dans le Mapane today ? » (thème 9) est ANNULEE pour l'instant : NE PAS produire l'épisode du 26/12 ni les suivants, ne réserver aucun créneau samedi 19:00. Reprise prévue vers mars 2027, après un point avec Leans. Le plan des épisodes reste dans planning/mapane.md.

## DECISION 20/12 19:59 : AYLE T'ENCOURAGE 2 FOIS PAR SEMAINE
- Jeudi 20:00 ET samedi 20:00 (samedi libéré par le report de la série Gabon ; quota YouTube OK : samedi = Histoire Vraie + Ayle t'encourage). Mêmes comptes et règles que le jeudi. Le samedi est produit le vendredi par la tâche 14:47.
- Kling (solde ~650 le 20/12, renouvellement le 20/01) : Liam reste prioritaire (~50 par épisode, ~450 jusqu'au 20/01). Episode du JEUDI = 3 images Kling (6) + clip Kling 3 s (30). Episode du SAMEDI = 3 images Kling (6) SANS clip : plans fixes animés (zoom lent) + Unsplash. Plus aucun clip Kling pour Histoire Vraie jusqu'au 20/01. Si le solde passe sous 100 : Ayle t'encourage sans clip les deux jours, et prévenir Leans.
- ElevenLabs : ~62 crédits par épisode (10 s), négligeable.
- Chaque épisode : nouveau décor, nouvelle tenue, nouveau message (jamais deux fois le même thème dans le mois), noter dans planning/ayle_encourage.md.
- ANNULE 20/12 20:00 (Leans : « oublie, je me suis trompé ») : Ayle t'encourage reste 1 fois par semaine, JEUDI 20:00 uniquement. Pas d'épisode le samedi. La section « 2 FOIS PAR SEMAINE » ci-dessus ne s'applique pas (sauf la règle : nouveau décor, tenue et message à chaque épisode).

## AYLE T'ENCOURAGE : EP1 PROGRAMME + NOUVELLES REGLES DE STYLE (Leans 20/12 20:04)
- Ep1 validé (« Ok bien »). Post 698c11d4-2d4a-47fb-8466-cf91d3b9c0e2 : Instagram @laterreduprince (18cdcda1) + @ayraconte (13aa0721) + TikTok (384cb5ef) PROGRAMMES jeudi 24/12 20:00. YouTube TheOne (publicationId b10eeaf6-cc56-4a5a-bfaf-744eafb11644, publishAt 24/12 20:00) NON ENVOYE : quota vidIQ du 20/12 épuisé. A PUBLIER par la tâche 14:47 du 21/12 (après 09:00 Paris) avec vidiq_social_post_publish(postId, publicationIds=[b10eeaf6...]), en priorité dans les 3 envois du jour. YouTube Ayle&Co (d6101120-8065-4c77-846d-66b545bd291b) : brouillon, file B, en différé après la sortie TheOne.
- STYLE A PARTIR DE L'EP2 (Leans) : PAS de photo statique de Liam. Faire des plans de vue stylés, en photographe expert : plans en mouvement, contre-plongée, plongée, plan large dans le décor, plan de dos face au paysage, travelling latéral, mains et détails (montre, manteau, pas), silhouette en contre-jour, reflets (vitre, eau), profondeur de champ. Face caméra RARE : au maximum un court moment par épisode (par exemple la dernière phrase), le reste en plans variés.
- Budget Kling pour tenir le style (~200 crédits pour Ayle t'encourage jusqu'au 20/01, Liam prioritaire) : UN clip Kling de 5 s par épisode (~50 crédits) avec prefer_multi_shots (plusieurs angles dans le même clip : plan large, plan de dos, détail, contre-plongée), prompt « no speaking, mouth closed », enable_audio false. Plus d'images Kling fixes. Compléter avec Unsplash en mouvement (zoom et panoramique) qui illustre la phrase. Vérifier la morphologie de Liam (1,82 m, mince athlétique, cicatrice au sourcil) sur chaque angle ; couper les plans qui dérivent.

## NOTES DU 21/12 (tache de production)
- Mardi avec Chiffres en clair : Chiffres en clair a 05:00, Biblique a 06:55 (deux posts Instagram ne peuvent pas partir a 05:00). Les autres mardis, Biblique a 05:00.
- Premier episode de Chiffres en clair : v90 (planning/chiffres_en_clair.md). Prochain : mardi 05/01, produit le lundi 04/01.
- Versets utilises en plus (regle des 60 jours) : Genese 16:8 (22/12).
- Photos de manifestations : lire les pancartes (insultes, slogans etrangers) et flouter.
- Credits (point du lundi) : ElevenLabs 21 935 (seuil de 24 jours x 890 = 21 360 : ca tient de justesse) ; Kling 650.
- Ayle t'encourage ep. 1 est entierement programme (Instagram, TikTok, YouTube TheOne) : ne pas produire d'episode le mercredi 23/12.

## MUSIQUES AYLE &CO (Leans 21/12 20:08)
- Leans envoie à chaque fois : le fichier m4a + les paroles. Pour chaque titre :
  1. Ecouter le titre (ambiance, tempo, langue fr/pt) et lire les paroles.
  2. Créer UNE image Kling très belle qui correspond à la musique (kling-image-v4_0, 9:16, 2k, ~2 crédits ; 2 essais maximum). Aucun visage de personne réelle ; pas de personnage reconnaissable d'une oeuvre ; Liam seulement si Leans le demande.
  3. Affiche 9:16 : l'image + titre de la chanson + « Ayle &Co » + logo, typographie soignée. Sert aussi de miniature YouTube (custom thumbnail seulement si la chaîne est vérifiée).
  4. Vidéo 9:16 : affiche animée (zoom lent, lumière, ondes audio discrètes) + paroles synchronisées à l'écran (mot clé en jaune), son = le m4a de Leans sans modification. Contrôle de langue non obligatoire (musique), mais vérifier que les paroles affichées correspondent au chant.
  5. Durée : chanson ≤ 3 min -> la chanson entière partout (Short, Reel, TikTok). Plus de 3 min -> chanson entière en vidéo normale sur YouTube Ayle&Co + extrait de 30 à 60 s (refrain) sur TikTok, Instagram et Short.
  6. Envoyer l'aperçu (vidéo + affiche) à Leans avant de programmer, au moins pour les premiers titres.
- Comptes : YouTube Ayle&Co (chaîne musique) en priorité, TikTok, Instagram @laterreduprince. Pas @ayraconte. Respecter le quota YouTube (3 par jour au total).
- Coût : ~2 à 4 crédits Kling par titre, 0 ElevenLabs, publication gratuite.
- A confirmer avec Leans : droits commerciaux Suno (abonnement payant au moment de la création), jour et heure de sortie.

## MUSIQUE « PAR TOI JE SUIS FORT » (21/12) - YOUTUBE A ENVOYER
- Instagram @laterreduprince + TikTok PROGRAMMES : complète 21/12 21:00 (post 843fc476), short 1 refrain 21/12 22:40 (post be267792), short 2 refrain final 21/12 23:40 (post 12c00967).
- YouTube Ayle&Co NON ENVOYE (quota vidIQ du 21/12 épuisé). A publier par la tâche 14:47 avec vidiq_social_post_publish(postId, publicationIds=[...]) dans cet ordre, en respectant 3 envois YouTube par jour au total :
  1. (priorité absolue si pas encore fait) Ayle t'encourage ep1 TheOne : post 698c11d4, publication b10eeaf6-cc56-4a5a-bfaf-744eafb11644 (doit sortir avant le 24/12 20:00).
  2. Chanson complète : post 843fc476-5502-4838-ab56-67218dd4fbad, publication 6842e4dd-56b2-4733-906e-407fb62fd11d (avec miniature affiche).
  3. Short 1 : post be267792-1a15-4104-81e1-d4a49615a833, publication bd94bac4-b816-4740-89d6-95d7089ebd6d.
  4. Short 2 : post 12c00967-e21b-4a7f-96b8-72b443944aed, publication 1404e130-c6a6-4e6c-901d-0b14884e4805.
  Pour ces brouillons sans publishAt : publication immédiate à l'envoi (ou ajouter un publishAt futur avec draft_update avant de publier).
- Fichiers : series/musique/par_toi_je_suis_fort/ (full.mp4, short1.mp4, short2.mp4, poster.jpg, build.py, render.sh). Le m4a de Suno contient les paroles calées (piste mov_text) : les extraire avec ffmpeg -map 0:s:0.

## MUSIQUE « LA VIE, C'EST QUOI ÇA ? » (21/12) - trap humour
- Instagram @laterreduprince + TikTok PROGRAMMES : complète mar 22/12 21:00 (post 030cbf4d), short 1 intro + refrain mer 23/12 21:00 (post db1adc9c), short 2 sketch « juste cinq minutes » + drop sam 26/12 21:00 (post 4f078feb).
- YouTube Ayle&Co NON ENVOYE (à ajouter à la file, APRES les 4 de « Par toi je suis fort ») : complète e26bc444-2b98-4c7c-97a7-911fb8054b7f (post 030cbf4d-096a-4be4-93a4-904db7992e3d, miniature affiche), short 1 babbf793-d40e-463e-bd34-87269a72ea65 (post db1adc9c-8125-4c50-acc7-430e8dd264d1), short 2 7e87c306-6a44-4ed3-8f3a-f3920b45fb98 (post 4f078feb-6681-4ab1-99f2-474602f95a0b).
- Règle images musique : JAMAIS de logo de marque réelle (la 1re image Kling montrait des boîtes Jordan et des Adidas : refaite). Toujours écrire « no brand logos » dans le prompt et vérifier l'image.
- Règle sortie musique (Leans 21/12) : étaler sur la semaine, jours différents, 21:00 ; complète d'abord puis les 2 shorts.

## DECISION 21/12 21:27 : MUSIQUES SUNO JAMAIS SUR YOUTUBE
- Leans : les musiques Suno (plan gratuit = usage non commercial) ne doivent JAMAIS être publiées sur YouTube (ni TheOne, ni Ayle&Co). Seulement TikTok et Instagram @laterreduprince.
- ANNULE la file YouTube des musiques : NE JAMAIS publier les destinations YouTube suivantes (elles restent en brouillon) : 6842e4dd-56b2-4733-906e-407fb62fd11d, bd94bac4-b816-4740-89d6-95d7089ebd6d, 1404e130-c6a6-4e6c-901d-0b14884e4805 (Par toi je suis fort) ; e26bc444-2b98-4c7c-97a7-911fb8054b7f, babbf793-d40e-463e-bd34-87269a72ea65, 7e87c306-6a44-4ed3-8f3a-f3920b45fb98 (La vie, c'est quoi ça ?). Quand on publie un de ces posts, toujours passer publicationIds sans ces ID.
- La file YouTube du 22/12 ne contient donc que : Ayle t'encourage ep1 TheOne (post 698c11d4, publication b10eeaf6-cc56-4a5a-bfaf-744eafb11644) si pas encore envoyé.

## DECISION 21/12 21:28 : 2 MUSIQUES PAR SEMAINE, FAITES ENTIEREMENT PAR CLAUDE (Suno gratuit, sans monétisation)
- DIMANCHE 21:00 : chant biblique (louange ou trap louange, comme « Par toi je suis fort »), basé chaque fois sur UN ou PLUSIEURS versets précis (noter les références dans planning/musique.md ; paroles fidèles au sens du texte, sans citer mot à mot une traduction protégée).
- MERCREDI 21:00 : série langues, en rotation chaque semaine : « Apprends le portugais en chantant », puis « Apprends l'anglais en chantant », puis « Apprends le japonais en chantant ». Chanson bilingue français + langue cible, une situation concrète par chanson (au restaurant, se présenter, demander son chemin, à l'aéroport, au travail...) : phrase en français puis la même dans la langue, répétée dans le refrain. Phrases justes et naturelles (vérifier grammaire et prononciation ; pour le japonais, afficher kana + romaji + français à l'écran).
- Claude fait TOUT : écrit les paroles, crée la chanson avec le connecteur Suno (audio-create, mode custom : lyrics + style + title, 1 seul appel = 2 versions, choisir la meilleure avec audio-analysis), récupère le son, les paroles calées (audio-lyrics-alignment), l'image, l'affiche, la vidéo complète + 2 shorts de 35 s (meilleurs passages), programme sur TikTok et Instagram @laterreduprince. JAMAIS YouTube, jamais @ayraconte, jamais de monétisation.
- Production : la veille (samedi pour le dimanche, mardi pour le mercredi) par la tâche 14:47 si le connecteur Suno y est disponible ; sinon prévenir Leans.
- Sorties : complète le jour J 21:00 ; short 1 J+1 21:00 ; short 2 J+2 21:00 (éviter un jour où une autre musique sort).
- Images : chant biblique = 1 image Kling (2 crédits, « no brand logos, no text ») ; série langues = photo Unsplash du lieu de la situation.
- Budget Suno gratuit : 100 crédits par mois (~10 créations de 2 versions). 2 chansons par semaine = ~9 créations par mois : UN SEUL essai par chanson, pas de régénération sauf accord de Leans. Vérifier account-usage avant chaque création.
- BLOCAGE A RESOUDRE : le son des chansons est sur cdn1.suno.ai, bloqué par le réseau de l'espace de travail. Options : (1) Leans ajoute cdn1.suno.ai aux domaines autorisés (claude.ai > Paramètres > Capacités) ; (2) via son ordinateur (device_bash) s'il est allumé ; (3) audio-download (2 téléchargements par mois seulement, demander à Leans avant). Ne pas passer par vidiq_compose (~40 crédits vidIQ par chanson).
- Premiers : dimanche 27/12 (chant biblique), mercredi 30/12 (Apprends le portugais en chantant).
- (21/12 21:30) Nom exact de la série du dimanche : « Mélodies Divines by Ayle&Co » (Leans 21/12 21:31) : sur l'affiche, le titre de la chanson puis « Mélodies Divines by Ayle&Co ». Leans VALIDE CHAQUE CHANSON avant publication (surtout Mélodies Divines) : 1) lui envoyer les paroles avant de créer sur Suno ; 2) après création, lui envoyer l'aperçu (vidéo complète + shorts) ; ne programmer qu'après son accord. Produire donc au moins 2 jours avant la sortie (vendredi pour le dimanche, lundi pour le mercredi) pour laisser le temps de valider.
- (21/12 21:31) Chaque fois qu'une validation de Leans est nécessaire (paroles, aperçu de chanson, aperçu de série), lui envoyer une NOTIFICATION PUSH (PushNotification, ou SendUserMessage + notifications push de la tâche) en plus du message, avec ce qu'il doit valider.
- (21/12 21:32) Leans REFUSE que ses chansons soient publiées (publiques) sur son profil Suno. Ne jamais utiliser audio-settings visibility public. Récupération du son : Claude crée la chanson sur Suno (après validation des paroles), envoie à Leans le lien song_url des 2 versions + une notification ; Leans choisit, télécharge la version dans l'app Suno et l'envoie en m4a dans le chat. audio-download (2 téléchargements par mois en gratuit) seulement en secours, avec son accord à chaque fois.
- (21/12 21:33) Validé par Leans : Claude CHOISIT lui-même la meilleure des 2 versions Suno (audio-analysis + audio-listen : voix, justesse, refrain). Son : les 2 premières chansons de chaque mois via audio-download (les 2 téléchargements gratuits, confirm:true autorisé pour ces 2-là) ; les suivantes, envoyer à Leans le song_url de la version choisie + notification push, il renvoie le fichier depuis l'app Suno. Puis aperçu à valider avant programmation.
- (22/12 11:11) Leans : les shorts des musiques plaisent. TOUJOURS 2 shorts de 35 s par chanson, BIEN CHOISIS : (1) utiliser audio-analysis (sections : le label qui revient = refrain ; downbeats) et les paroles calées ; (2) short 1 = le refrain le plus accrocheur, short 2 = un autre moment fort (pont, drop, refrain final, phrase culte), jamais deux fois le même passage ; (3) commencer sur un temps fort ou une phrase choc dans la première seconde (pas d'intro lente), finir sur la fin d'une phrase chantée, fondu de sortie court ; (4) la phrase la plus forte du passage en texte de légende.
- (22/12 11:21) Leans aime le style de cover de « La vie, c'est quoi ça ? » : GARDER CE STYLE pour toutes les covers de musique. Modèle : series/musique/la_vie_cest_quoi_ca/poster.jpg + build.py. Image Kling en style animation 3D stylisée, colorée, scène qui raconte la chanson avec des détails (objets symboliques), personnage expressif, éclairage contrasté (néons ou lumière dorée selon l'ambiance), grand espace vide en haut pour le titre, aucun logo de marque ni texte dans l'image. Mise en page : logo Ayle&Co en haut, titre en majuscules Inter ExtraBold blanc + 2e ligne en couleur (jaune ou or), « AYLE &CO » espacé dessous, mention de style en bas (ex. « TRAP HUMOUR », « MÉLODIES DIVINES BY AYLE&CO »), paroles à l'écran sur bandeau semi-transparent. Pour les chants bibliques : même style 3D mais lumière dorée, scène biblique ou d'espérance, sans représenter le visage de Jésus.

## NOTES DU 22/12 (tache de production)
- References Kling _pad d'Ejay creees (series/liam/personnages/kling_ref/ejay_portrait_pad.jpg et ejay_pied_pad.jpg, a partir de elias_*). Clip ep. 7 conforme (meme visage, bouche fermee, multi-plans : large / mains / visage).
- Clip Kling multi-plans : un plan de moins de 1 s ne tient pas une scene de 3 s (tpad ne prolonge que de 2 s : la base s'arretait a 15 s). Ralentir le plan (setpts x2,5 + minterpolate, -t AVANT -i) ou raccourcir la scene.
- Couvertures : verifier aussi les enseignes lumineuses de marque dans les photos de ville la nuit (recadrage par le haut, ancre "t").
- YouTube : v92 (Noel, a sortir avant le 24) envoye a 22/12 17:00 avant l'Histoire Vraie du jour, qui passe au 23/12 17:00 (exception de date, l'ordre de priorite reste valable).
- Versets utilises en plus (regle des 60 jours) : Matthieu 1:20 (23/12), Esaie 56:10 (Liam ep7, 24/12).
- Credits au 22/12 16:10 : ElevenLabs 20 554 (seuil 23 jours x 890 = 20 470 : ca tient, de justesse) ; Kling 596 (Liam ~8 x 50 = 400 + Ayle t'encourage ~4 x 50 = 200 jusqu'au 20/01 : il manque ~4 credits, aucun clip Histoire Vraie).

## NOTES DU 23/12 (tache de production)
- v96 Storytime (jeudi 24/12 16:00) : rotation Storytime (apres v89 Motivation et v92 Humour). Credits ElevenLabs 20 236 au 23/12 15:00 (seuil 22 jours x 890 = 19 580 : ca tient). Kling non utilise (596).
- YouTube : seulement 2 creneaux libres (23/12 17:00 et 24/12 09:00) ; v96 (video du jour, sujet de Noel) passe devant v90, qui sort au plus tot le 24/12 17:00.
- generic_build : les temps de CAPS et FINS sont les temps de la VOIX (VO est ajoute par le script) ; les temps des scenes (T) et des HOOKS sont les temps de la video.

## NOTES DU 24/12 (tache de production)
- Connecteur Unsplash en panne (503) tout le run ; unsplash.com et api.unsplash.com bloques par le reseau (seul images.unsplash.com passe) et WebFetch refuse unsplash.com. v97 et v98 faites avec la banque (regle des 14 jours assouplie a 6 jours). Si ca recommence : banque d'abord, et prevenir Leans (il peut ajouter unsplash.com aux domaines autorises).
- Versets utilises en plus (regle des 60 jours) : 2 Corinthiens 9:15 (25/12). Concept japonais suivant : shoganai (shikata ga nai) le vendredi 01/01.
- Credits au 24/12 : ElevenLabs ~19 774 (seuil 21 jours x 890 = 18 690 : ca tient) ; Kling 596.
- TikTok : etiquettes de marque sur les objets anciens (machines a ecrire : Underwood, Royal...) a flouter.

## NOTES DU 25/12 (tache de production)
- Samedi = pas de Biblique (4 par semaine : mardi, mercredi, vendredi, dimanche). Seule video du samedi 26/12 : Histoire Vraie v99 (casse de Nice 1976), Unsplash seul (banque).
- Connecteur Unsplash encore en panne (503) tout le run : v99 faite avec la banque (regle des 14 jours assouplie). La banque manque de sujets precis (pas de manoir, d'Enigma, de journal, de billets en francs) : le sujet Bletchley Park (faits deja verifies, voir planning/2026-12-26.md) attend le retour d'Unsplash.
- Melodies Divines n°1 (dimanche 27/12) : paroles dans planning/musique.md, en attente de validation de Leans ; rien n'est cree sur Suno avant son accord.
- Artifact Business VYLE : c'est maintenant un artifact type « Data » (slug 6882b15b-23bb-4459-8a15-ab07069cb4da), journal = document datasets/videos -> blob videos.json (taille > 1 Mo avec les apercus base64, trop lourd a relire a chaque run). Non mis a jour depuis le 22/12. A decider avec Leans : alleger (sans apercus) ou abandonner la mise a jour quotidienne.
- Credits au 25/12 : ElevenLabs ~19 360 (seuil 20 jours x 890 = 17 800 : ca tient) ; Kling 596 (non utilise).

## LIAM EP. 9 = « LES NOCES » (idee de Leans, 26/12 02:12)
- Avant TOUT episode de Liam : lire series/liam/FILM.md (direction dramatique, consignes ep. 8).
- Jeudi 31/12 05:55 : utiliser le script series/liam/scripts/ep09_les_noces.md (il remplace et integre l'ep. 9 « Mara » de la bible). Ep. 8 (lundi 28/12) inchange : « Le premier hopital ». Ep. 10 « Le nom » : le dix-neuvieme invite, sans nom, donne son nom : Azael. Si Leans demande une modification du script, elle prevaut.

## LIAM : EXIGENCE DE SCENARIO ET DE MISE EN SCENE (Leans, 26/12 02:15), pour TOUS les episodes
- Avant d'ecrire : relire les textes reels des 3 derniers episodes (outils/modeles/cfg_*/v*.py, CAPS) et les notes de continuite. Verifier : qui sait quoi, tu/vous, dates et heures, objets, nombres, lieux.
- Realisme : chaque evenement a une cause possible dans le monde de la serie (comment l'information arrive, comment une preuve disparait). Aucune facilite.
- Scenario : une scene, un enjeu, un retournement au milieu, un detail qui prepare un episode futur, une derniere image forte. Montrer au lieu d'expliquer ; dialogues courts.
- Mise en scene : ecrire un decoupage (plan par plan : cadre, lumiere, mouvement, son) avant de chercher les images ; une palette de couleurs par lieu ; un vrai silence au moment cle.
- Ranger chaque script dans series/liam/scripts/epNN_titre.md (narration, coherence, decoupage).
- Ep. 8 (28/12) : finir le soir ou le monde entier fete le robot qui a sauve l'enfant (raccord avec l'ep. 9).

## LIAM : FUTUR FILM (Leans, 26/12 02:16)
- La serie sera readaptee en vrai film a la fin. A chaque episode : ecrire le script complet dans series/liam/scripts/, ajouter la ligne du tableau de series/liam/FILM.md, et verifier les elements « a payer » avant d'ecrire. Ne jamais laisser un mystere sans reponse prevue.

## KLING : BUDGET JUSQU'AU 20/01 (accord de Leans, 31/12 20:57) - PRIME SUR LES CALCULS PRECEDENTS
- Solde 412 le 31/12. Liam ep. 10 a 14 : 5 x 64 (clip 50 + 7 images) = 320. Ayle t'encourage : ep. 3 (jeudi 07/01) en 5 IMAGES KLING SANS CLIP = 10 ; ep. 4 (jeudi 14/01) avec clip = 50. Covers des 10 chansons = 20. Total 400, marge 12 : aucun second essai de clip.
- Ayle t'encourage ep. 3 : images d'Ayle animees au montage (zoom lent, parallaxe, 2 a 3 s par plan), photos Unsplash entre elles, jamais une image fixe d'Ayle.
- Liam ep. 15 (jeudi 21/01) : generer les images et le clip le MERCREDI 20/01, apres le renouvellement (verifier le solde avant), pas le mardi 19.

## LIAM : NOUVEAUX PERSONNAGES, PREVENIR ET RAPPELER LEANS (31/12 20:56)
- Chaque run de production : lire series/liam/PERSONNAGES_A_CREER.md et suivre sa regle (prevenir Leans avec un prompt pret, rappel quotidien tant que c'est EN ATTENTE, plan de secours Kling a l'heure de produire).

## LIAM : L'EP. 9 EST LE MODELE (Leans, 31/12 20:53 : « plus dynamique, plus cinematographique, plus clair, plus d'images Kling illustrant clairement les propos, continue comme ca ») - TOUS les episodes suivants
- Recette : 1 clip Kling 5 s en 3 plans + images Kling + photos Unsplash (ou la banque). Chaque phrase importante a SON image, qui montre exactement ce qui est dit ; un plan toutes les 2 a 3 s ; mots et chiffres cles en grand a l'ecran ; un silence complet au moment cle.
- Images Kling : 6 a 7 par episode (au lieu de 5) si le solde le permet ; jamais moins de 5. Verifier query_membership_and_credits avant.
- EP. 10 (lundi 04/01, produit samedi 02/01) : suivre series/liam/scripts/ep10_le_nom.md (fait reel des voyants dans la tech, idee de Leans). Si Leans demande une modification, elle prevaut. Ep. 11 inchange (Henri et Moise).

## LIAM : IMAGES KLING DES PERSONNAGES (Leans, 26/12 02:27), des l'ep. 8
- Chaque episode = 1 clip Kling de 5 s (~50) + 5 IMAGES Kling avec nos personnages (kling-image-v4_0, 9:16, 2k, 2 credits piece = 10) + photos pour les lieux et les details.
- Les images servent aux moments que les photos de banque ne peuvent pas montrer : visages, regards, deux personnages ensemble, robot de la serie, objets de l'histoire (bracelet, Bible). Les ecrire dans le decoupage.
- References obligatoires : portrait + pied de chaque personnage (kling_ref/*_pad.jpg), meme visage, morphologie et taille relative ; meme tenue et meme lumiere que le clip dans une meme scene. « mouth closed, no brand logos, no text ». Un essai par image ; ecarter toute image ou le visage derive.
- Jamais fixes a l'ecran : zoom lent, panoramique ou parallaxe, 2 a 4 s. Rapatrier les 5 images en UN seul vidiq_compose (~5 s, 2 credits vidIQ).
- Mara, Theo, Adrien, Billy, Marie, la mere : pas encore de reference _pad. Avant leur premier plan de visage, creer la reference ; d'ici la, silhouette ou de dos. Mara apparait a l'ep. 9 : preparer mara_*_pad.jpg depuis personnages/.
- Budget jusqu'au 20/01 (594 credits le 26/12) : 7 Liam x 60 = 420, 3 Ayle t'encourage x 50 = 150, covers musique ~6 : total ~576. Marge ~18 : AUCUN autre usage de Kling, pas de second essai de clip.

## NOTES DU 26/12 (tache de production)
- Kling : les URL raw.githubusercontent.com des references kling_ref sont acceptees aussi par image_to_image (kling-image-v4_0), pas besoin de file_upload. Rapatriement : UN vidiq_compose (clip 5 s keepNativeAudio false + 5 images de 1 s, 3 credits vidIQ), puis decoupe locale (clip = 0-5 s, image k = frame a 5+k-0,9 s).
- Silence au moment cle (Liam) : couper la voix a l'endroit voulu et inserer 1,2 s de silence (ffmpeg concat) ; dans le cfg, decaler les temps avec S(t) (voir cfg_2026-12-26/v100.py).
- Versets utilises en plus (regle des 60 jours) : Psaume 40:3 (27/12), Matthieu 24:24 (Liam ep8, 28/12).
- Connecteur Unsplash toujours en panne (503) : tout fait avec la banque (regle des 14 jours assouplie). La banque n'a ni hopital interieur, ni timbre, ni gaz, ni dentiste : chiffres en gros a l'ecran a la place.
- Credits au 26/12 : ElevenLabs ~17 640 (seuil 19 jours x 890 = 16 910 : ca tient) ; Kling 532 (Liam 6 x 60 = 360 + Ayle t'encourage 3 x 50 = 150 jusqu'au 20/01 : marge ~22).

## NOTES DU 27/12 (tache de production)
- Connecteur Unsplash toujours en panne (503) : v104 et v105 faites avec la banque (regle des 14 jours assouplie a 6 jours pour les photos USA). Photo de station-service lP1RhcNrENM : enseigne de marque, floutee dans la video ; a flouter a chaque usage.
- Video USA : pas de decision de la Cour supreme la semaine de Noel (rien a annoncer comme jugement). Toujours verifier la date exacte d'une conference (« could », jamais « will » si les sources divergent).
- Credits au 27/12 : ElevenLabs 16 887 (seuil 18 jours x 890 = 16 020 : ca tient) ; Kling 532.


## NOTES DU 28/12 (tache de production)
- Connecteur Unsplash toujours en panne (503) : v106 et v107 faites avec la banque (regle des 14 jours assouplie a 6 jours). Verifier la DEVISE des billets dans les photos (roupies refusees sur une histoire en dollars).
- Versets utilises en plus (regle des 60 jours) : Proverbes 24:16 (29/12).
- Point du lundi : ElevenLabs 16 405 apres production (seuil 17 jours x 890 = 15 130 : ca tient) ; Kling 532 (Liam 6 x 60 = 360 + Ayle t'encourage 3 x 50 = 150 jusqu'au 20/01 : marge ~22).
- « Apprends le portugais en chantant » n°1 : paroles proposees le 28/12 (planning/musique.md), en attente de validation de Leans ; rien n'est cree sur Suno avant son accord.
- File B Ayle&Co : 35 videos (n°33 a 67).

## REGLE 28/12 (Leans) : TOUJOURS PROGRAMMER DES QUE C'EST FAIT
« Faut toujours planifier une fois que je te fais le truc. » Musiques : Leans valide les PAROLES, puis envoie le m4a. Des que le m4a est recu : monter la video complete et les 2 shorts, controler, PROGRAMMER tout de suite au prochain creneau 21:00, puis lui envoyer l'apercu en indiquant la date. Ne plus attendre une 2e validation (remplace la regle du 21/12) ; s'il veut changer quelque chose, modifier la programmation. Noter aussitot l'etat dans planning/musique.md ET dans le planning du jour. Chaque jour a 14:47, chercher dans series/musique/ les videos pretes et non programmees.

## DECISION 29/12 00:00 (Leans) : 2 FOIS PLUS DE MUSIQUES, PAR THEME = 4 CHANSONS PAR SEMAINE
- A partir du dimanche 03/01 : Melodies Divines DIMANCHE et VENDREDI 21:00 ; « Apprends ... en chantant » LUNDI et MERCREDI 21:00 (rotation portugais / anglais / japonais). Instagram @laterreduprince + TikTok, jamais YouTube, jamais @ayraconte.
- Shorts : UN SEUL par chanson, le meilleur passage (confirme par Leans 29/12 00:02 ; remplace les 2 shorts), a partir des chansons du 03/01 et de « Um cafe ». Creneaux : mardi, jeudi, samedi 21:00 et samedi 16:00. Verifier le pacing TikTok ; jamais de rafale.
- Suno gratuit : 10 credits par chanson, 40 par semaine. Le compteur etait revenu a 100 entre le 25/12 et le 29/12 : rythme de recharge inconnu. Verifier account-usage avant chaque creation, noter le solde ; si les credits manquent, garder d'abord les Melodies Divines et prevenir Leans. N'achete jamais.
- Kling : 2 credits par cover, 8 par semaine ; solde 532 le 29/12. Liam et Ayle t'encourage restent prioritaires ; sinon photo du depot.
- Paroles : envoyer les 4 textes de la semaine EN UNE FOIS le mercredi precedent (notification push), pour que Leans valide et envoie tous les m4a en une seule session.

- 29/12 00:05 : telechargement Suno. Depuis le 03/09/2026, le plan gratuit donne 7 telechargements d'essai AU TOTAL (help.suno.com), usage non commercial ; le compteur du compte affiche 0 restant. Pro : 20 par mois (~9-10 EUR), droits commerciaux. NE PAS utiliser de telechargeur tiers (murekadownloader propose par Leans) : contraire aux conditions de Suno, risque de fermeture du compte, exige un lien public que Leans refuse, site bloque ici et sans API. Decision d'abonnement : a Leans. N'achete jamais.

## DECISION 29/12 00:06 (Leans) : SUNO PRO + MUSIQUE AUTOMATISEE (prend effet quand Leans confirme « j'ai paye »)
- Tant que Leans n'a pas confirme le paiement : aucune nouvelle chanson. account-usage doit afficher Pro.
- 3 themes, 4 chansons par semaine a 21:00, Instagram @laterreduprince + TikTok : DIMANCHE et VENDREDI Melodies Divines ; MERCREDI Apprends une langue en chantant (portugais / anglais / japonais) ; LUNDI musique drole (style « La vie, c'est quoi ca ? » : trap humour, vie quotidienne, argent, travail, couple ; ni vulgarite ni moquerie d'un groupe ou d'une personne reelle).
- VALIDATION : Leans valide UNIQUEMENT les musiques chretiennes (paroles, avec notification push). Les autres sont creees et programmees automatiquement ; lui envoyer seulement un recapitulatif.
- BUDGET : 20 telechargements par mois = 17 chansons + 3 de reserve. Telecharger UNE fois, uniquement la version retenue, et garder le m4a dans le depot. Credits : 3 creations au maximum par chanson. Jamais de telechargement ni de credit supplementaire achete. Alerte a Leans sous 3 telechargements restants.
- 1 short par chanson. Cover Kling 2 credits (8 par semaine), Liam et Ayle t'encourage prioritaires.
- YouTube : reste INTERDIT pour les chansons creees en gratuit. Pour les chansons Pro : demander a Leans avant la premiere (quota YouTube partage de 3 envois par jour).
- MISE EN ROUTE apres paiement : 1) account-usage ; 2) tester audio-download sur « Um cafe, por favor » (c6d0013b, creee en gratuit : non commerciale) et la recuperation du fichier (cdn1.suno.ai a autoriser par Leans dans Parametres > Capacites) ; 3) creer une tache planifiee dediee a la musique depuis une session ou le connecteur Suno est present (la tache de 14:47 ne l'a PAS) ; 4) envoyer a Leans les paroles des 2 premieres Melodies Divines.

## MUSIQUE : SUNO PRO ACTIF (29/12 00:11), REGLES FINALES (priment sur les sections musique precedentes)
- Compte Pro mensuel (renouvellement 28/01/2027), 2500 credits, 20 telechargements, modele a utiliser : v6.1. Toute chanson creee AVANT le 29/12 00:08 est non commerciale (help.suno.com : pas de droits retroactifs) : JAMAIS sur YouTube.
- YOUTUBE (Leans 29/12 00:10) : les chansons PRO vont sur TheOne, puis sur Ayle&Co en differe comme d'habitude. Quota de 3 envois par jour partage : seulement la version COMPLETE, pas les shorts. TheOne : meme jour 21:00 (envoi par la tache de 14:47 du jour, qui lui garde 1 envoi, prioritaire sur les files A et B) ; Ayle&Co : ajouter en bas de la file B. Noter chaque chanson dans planning/youtube_file.md. containsSyntheticMedia true. Jamais de phrase sur l'IA dans les textes.
- ANCIENNES CHANSONS POUR YOUTUBE : ne pas reposter les fichiers gratuits. Recreer en Pro, avec les memes paroles et un style proche, « Par toi je suis fort » et « La vie, c'est quoi ca ? » (melodie differente ; 2 telechargements de la reserve), a partir de la semaine du 04/01. « Un enfant nous est ne » : a recreer en decembre 2027.
- TELECHARGEMENT : audio-download (confirm true autorise par Leans : « gere le budget ») une seule fois par chanson retenue ; un nouveau telechargement d'une chanson deja debloquee ne coute rien. Le fichier vient de suno-data-uploads.s3.amazonaws.com : domaine a autoriser par Leans (claude.ai, Parametres > Capacites). S'il est refuse (403), ne pas contourner : prevenir Leans.
- La tache planifiee « VYLE musiques » (19:17) fait les musiques ; la tache de 14:47 ne fait que l'envoi YouTube.

## VALIDATION DES MELODIES DIVINES (Leans, 29/12 00:14) : UNE SEULE FOIS, CHANSON + PAROLES ENSEMBLE
Ecrire les paroles, creer la chanson sur Suno, choisir la version, puis envoyer a Leans EN UN SEUL message (notification push) : lien song_url + paroles completes + versets + date de sortie, au moins 3 jours avant. Telecharger, monter et programmer SEULEMENT apres son oui. S'il demande un changement : recreer (3 creations maximum) et representer. Sans reponse : un rappel la veille, puis reporter, ne jamais publier. Tout le reste (droles, langues, videos) est automatique, sans rien lui demander.

## [REMPLACE par « SERIES ET SEMAINE TYPE »] MUSIQUE : 3 SHORTS PAR CHANSON (Leans, 29/12 ; remplace « un seul short par chanson » et « YouTube : pas les shorts »)
- INSTAGRAM @laterreduprince + TIKTOK : 1 version complete + TOUJOURS 3 shorts (~35 s, jusqu'a ~45 s pour finir une phrase), les 3 meilleurs passages, tous differents, debut sur une phrase forte, fin sur une fin de phrase.
- YOUTUBE (Leans 29/12, derniere decision) : UNIQUEMENT la version complete, TheOne puis Ayle&Co (file B). AUCUN short de musique sur YouTube.
- Creneaux des shorts Instagram + TikTok (12 par semaine) : mardi, jeudi, samedi 21:00 ; 18:30 lundi, mardi, mercredi, vendredi, samedi ; mardi et jeudi 13:30 ; samedi 16:00 ; dimanche 14:00. Pas de musique le jeudi a 18:30 (Ayle t'encourage a 20:00). Verifier que le creneau est libre ; etaler les 3 shorts d'une chanson sur des jours differents, apres la complete.
- QUOTA YOUTUBE : 4 completes par semaine et par chaine, soit 8 des 21 envois hebdomadaires. TheOne d'abord, la file B attend.

## [ABANDONNE, voir « SERIES ET SEMAINE TYPE »] TIKTOK @ayletapprend : COMPTE LANGUES (Leans, 29/12 11:15)
- Nouveau compte TikTok @ayletapprend : UNIQUEMENT les videos « Apprends ... en chantant » (complete + 3 shorts). Rien d'autre dessus.
- PAS CONNECTE : le forfait vidIQ autorise 1 seul compte TikTok (AY&CO y est). Ne jamais deconnecter AY&CO (il porte toutes les publications programmees), n'acheter aucun forfait. Decision a Leans.
- En attendant : a chaque chanson de langue, envoyer a Leans les 4 fichiers + les legendes (SendUserFile) pour qu'il les publie a la main sur @ayletapprend. Avant, verifier avec vidiq_social_account_list si le compte est connecte ; si oui, programmer directement dessus.
- Les videos de langue continuent aussi sur AY&CO et @laterreduprince, sauf avis contraire de Leans.
- Rotation : portugais du Portugal (30/12), anglais (06/01), japonais (13/01), puis on recommence.

## MUSIQUE : SERIES ET SEMAINE TYPE (Leans, 29/12 11:30 ; PRIME sur toutes les sections musique precedentes)
- SEMAINE (choix de Leans, 30/12 17:40, « option 2 ») : LUNDI et MERCREDI 21:00 = langues ; VENDREDI et DIMANCHE 21:00 = « Mélodies Divines by Ayle&Co ». A PARTIR DE FEVRIER : une 3e langue le SAMEDI 21:00, une semaine sur deux (06/02, 20/02, 06/03...), seulement s'il reste assez de telechargements pour tout le cycle + 1 de secours ; sinon la sauter et le dire a Leans. PLUS de musique drole.
- BUDGET : 13 telechargements restants le 30/12 jusqu'au renouvellement (28/01/2027) : 12 chansons jusqu'au 24/01, PAS de langue les 25 et 27/01, 1 de secours. Cycle du 28/01 au 27/02 : 9 Melodies Divines + 8 langues + 2 langues du samedi = 19 sur 20. Les chansons sorties a partir du 29/01 se telechargent apres le renouvellement. N'achete jamais.
- 4 SERIES DE LANGUES POUR LE MOMENT (Leans, 30/12 17:38), noms EXACTS (sur la couverture, en bas, en majuscules, et dans la legende) :
  - Pour les francophones : « Apprends le portugais avec Ayle », « Apprends le japonais avec Ayle », « Apprends le mandarin avec Ayle ».
  - Pour les anglophones (legendes, titres et explications EN ANGLAIS) : « Learn Japanese with Ayle ».
  - EN PAUSE : « Learn French with Ayle », « Apprends l'anglais avec Ayle », « Learn Mandarin with Ayle ». Ne pas en creer ni les citer dans les textes sans demande de Leans.
- ROTATION (Leans, 30/12 17:41 : PRIORITE au portugais et au mandarin) : modele = mandarin, portugais, puis un japonais (Learn Japanese et japonais a tour de role). mer 30/12 portugais (fait) ; lun 04/01 mandarin n°1 ; mer 06/01 portugais n°2 ; lun 11/01 Learn Japanese n°1 ; mer 13/01 mandarin n°2 ; lun 18/01 portugais n°3 ; mer 20/01 japonais n°1 ; 25 et 27/01 rien ; lun 01/02 mandarin n°3 ; mer 03/02 portugais n°4 ; SAM 06/02 Learn Japanese n°2 ; lun 08/02 mandarin n°4 ; mer 10/02 portugais n°5 ; lun 15/02 japonais n°2 ; mer 17/02 mandarin n°5 ; SAM 20/02 portugais n°6 ; puis meme modele. S'il manque des telechargements, sauter d'abord un japonais, jamais le portugais ni le mandarin.
- Portugais du Portugal. Japonais : kana/kanji + romaji + traduction a l'ecran. Mandarin : caracteres simplifies + pinyin avec tons + traduction a l'ecran (police CJK a verifier : fc-list :lang=zh, :lang=ja).
- INSTAGRAM @laterreduprince + TIKTOK AY&CO (seul compte TikTok ; @ayletapprend ABANDONNE, ne rien envoyer a la main) : 1 complete + 2 SHORTS par chanson (les 2 meilleurs passages, differents ; remplace 3 shorts).
- Creneaux des shorts (10 par semaine) : mardi et jeudi 21:00 ; lundi, mardi, mercredi, vendredi, samedi 18:30 ; jeudi et samedi 13:30 ; dimanche 14:00.
- YOUTUBE (derniere decision, 29/12 11:40) : complete + 1 SHORT (le meilleur) par chanson, EN DIFFERE. Les autres themes (Liam, Biblique, Histoire Vraie, We The People, Ayle t'encourage...) passent TOUJOURS d'abord ; la musique prend seulement un envoi reste libre. Plus d'envoi reserve ni de sortie YouTube le jour meme.

## YOUTUBE AYLE&CO : CHAINE SECONDAIRE, A ALIMENTER CHAQUE JOUR (Leans, 31/12 12:04) - PRIME SUR LES REGLES YOUTUBE PRECEDENTES ET SUR LES PROMPTS
- TheOne = chaine PRINCIPALE. Ayle&Co = chaine SECONDAIRE, toujours alimentee en differe.
- Sur les 3 envois du jour : 1 est RESERVE a Ayle&Co (file B, la plus ancienne d'abord, videos perimees sautees). Exception : si 3 videos TheOne datees doivent partir ce jour-la (Liam, France, USA, « Je ne le savais pas »), TheOne prend les 3 et Ayle&Co recoit 2 envois des qu'un jour le permet. Un envoi TheOne sans date peut attendre le lendemain.
- DESCRIPTION, UNIQUEMENT SUR AYLE&CO (jamais sur TheOne, Instagram ni TikTok) : ajouter le bloc du fichier outils/bloc_ayleco.txt juste AVANT les hashtags, a chaque envoi. Commande : python3 outils/desc_ayleco.py < description.txt. Verifier que le texte propre a la destination Ayle&Co est rempli (champ text de cette destination), sans toucher au texte partage ni a celui de TheOne.
- Instagram confirme par Leans (31/12 12:08) : @laterreduprince partout ; EPISODES DE LIAM : ajouter AUSSI @ayraconte (le script le fait).
- Remplacer dans ces descriptions « Le chant complet est sur la chaine » par « Le chant complet est sur ma chaine principale » quand il n'est pas encore sorti sur Ayle&Co.

## TITRES, DESCRIPTIONS ET TAGS : METHODE POUR TOUTES LES VIDEOS (Leans, 29/12 : « ameliore tes descriptions, tags qui augmentent les vues ») ; PRIME sur les regles de description precedentes
- Principe : une video est trouvee par la RECHERCHE (mots-cles) et poussee par les REACTIONS (commentaire, enregistrement, partage). Les hashtags classent la video, ils ne remplacent pas les mots-cles.
- 1re LIGNE (50 premiers caracteres) : le mot-cle que les gens tapent + la promesse. Ex. « Apprendre le portugais en chantant : ... », « Chant de louange pour... », « Histoire vraie : ... ». Jamais commencer par le nom de la serie.
- CORPS : 1 information utile a garder (mini-lexique, verset exact, chiffre), puis 1 question PRECISE a laquelle on repond en 3 mots, puis 1 seule action (enregistre OU envoie a quelqu'un OU abonne-toi pour X). Varier d'une video a l'autre.
- HASHTAGS : 5 maximum (#ayleco compris), a la fin : 1 large, 2 de niche, 1 tres precis. Pas de #fyp, #viral, #pourtoi.
- TIKTOK : 150 a 300 caracteres. INSTAGRAM : jusqu'a 700 caracteres, lignes courtes.
- YOUTUBE : titre = mot-cle au debut + curiosite, 70 caracteres maximum (#shorts si moins de 3 min) ; description : mot-cle dans les 2 premieres lignes, contenu utile (lexique, refrain, verset), question, abonnement, 3 hashtags ; champ tags : 12 a 15 expressions, de la plus precise a la plus large, 450 caracteres maximum.
- Le mot-cle est aussi ecrit A L'ECRAN dans les 3 premieres secondes.
- Aucun tag trompeur ni nom d'artiste. Toujours passer outils/check_mentions.py.
- MOTS-CLES MESURES (vidIQ, 29/12 ; recherches YouTube par mois) : France : bible 107 000, histoire vraie 73 000, adoration 42 000, la bible 36 000, priere 36 000, louange 31 000, apprendre l'anglais 27 000, documentaire histoire vraie 16 000, psaumes 8 900, louange et adoration 5 100, priere du matin 3 000, chant de louange 2 600. Monde : learn french 542 000, french for beginners 231 000, how to learn french 75 000, learn french for beginners 33 000, learn french with songs 3 200 (concurrence faible).
- Nouvelle serie : 1 recherche de mots-cles vidIQ (5 credits, une seule fois par serie), resultat ajoute ici. Pas de recherche par video.
- MESURE : le dimanche, comparer les vues des 7 derniers jours (stats vidIQ, 0 credit) ; garder les accroches et tags des 3 meilleures videos, abandonner ceux des 3 moins bonnes, le noter ici.

## AFFICHES ET RENDU DES MUSIQUES : NIVEAU MAXIMUM (Leans, 29/12 : « j'aime le style, sois encore plus excellent », « mets les vrais drapeaux »)
- TOUJOURS utiliser outils/affiche.py (poster, particules, rendu). Modeles : series/musique/um_cafe_por_favor/build.py (langues), series/musique/je_ne_le_savais_pas/build.py (chant, paroles allumees mot par mot avec words.json).
- REPARTITION (validee par Leans) : HAUT = logo Ayle&Co petit + titre + promesse, RIEN d'autre ; MILIEU = l'image ; paroles vers y=1350-1540 ; LOGO DE SERIE EN PETIT, TOUT EN BAS (y=1660-1876) sur une ombre douce.
- Affiche : LOGO DE SERIE (plus jamais de badge blanc, Leans ne l'aime pas) : langues = vrai drapeau qui flotte + mot de la langue rempli aux couleurs du drapeau + signature doree « avec Ayle » / « with Ayle » (parametre badge = ('APPRENDS LE','PORTUGAIS','avec Ayle'), ('LEARN','FRENCH','with Ayle'), ...) ; Mélodies Divines = lettrage calligraphie dore (badge=None, flag=None) ; titre en relief avec degrade (2 lignes courtes), promesse de 3 a 7 mots sous le titre (elle contient le mot-cle ou une question), image Kling 3D.
- VRAIS DRAPEAUX (parametre flag) : portugais 'PT', anglais 'GB', Learn French 'FR', japonais 'JP', mandarin 'CN'. Jamais un rond de couleurs.
- Image Kling : personnage expressif face ou de trois quarts, UN objet symbole, 3 plans de profondeur, lumiere forte, 2 couleurs dominantes en contraste avec le jaune du titre, haut de l'image calme (tiers superieur), tete du personnage sous y=760.
- Zones sures : rien d'important sous y=1540 (interface TikTok) ; titre entre y=240 et y=1680 (grille Instagram).
- Premiere image de la video = affiche complete et lisible (elle sert de couverture).
- Avant de publier : regarder l'affiche reduite a 200 px de large ; le titre doit rester lisible.

## CHOIX DES CHANSONS PAR LEANS (29/12 14:10 ; PRIME sur « VALIDATION DES MELODIES DIVINES » et sur les langues « automatiques »)
- QUI VALIDE (Leans, 30/12 17:45 ; PRIME sur les lignes ci-dessous) : MELODIES DIVINES et PORTUGAIS = Leans ecoute et choisit. Chaque dimanche, lui envoyer les liens Suno A et B ; aucun telechargement, montage ni programmation avant sa reponse ; rappel toutes les 2 h du dimanche soir au lundi 23:00 (entre 08:00 et 23:00) ; pas de choix a l'heure de sortie : reporter. MANDARIN, JAPONAIS et LEARN JAPANESE = Claude fait tout lui-meme, a la demande de Leans (« Sauf mandarin et japonais tu fais tout toi-meme ») : choix de la version, telechargement, montage, programmation.
- LE DIMANCHE (passage de 19:17) : creer TOUTES les chansons de la semaine suivante (du lundi au dimanche : langues prevues dans ROTATION + 2 Melodies Divines), 1 creation = 2 versions par chanson. N'en creer AUCUNE les autres jours, sauf demande de Leans.
- Puis lui envoyer UN message avec, pour chaque chanson : titre, serie, date de sortie, lien Suno VERSION A et VERSION B avec leur DUREE (il designe les versions par la duree, ex. « 4:14 »), mon avis en une ligne ; paroles completes et versets pour les Melodies Divines. Il choisit A ou B pour chacune.
- NE RIEN TELECHARGER, MONTER NI PROGRAMMER avant son choix (evite de gaspiller les telechargements). Ne jamais choisir a sa place.
- TANT QU'IL N'A PAS REPONDU : une notification toutes les 2 heures (PushNotification courte : quelles chansons attendent), entre 08:00 et 23:00, heure de Paris. Outil : send_later (delay_minutes 120) dans la session qui a envoye la liste, a reprogrammer a chaque rappel ; arreter des qu'il a tout choisi.
- Reponse partielle : lancer les chansons choisies, continuer les rappels pour les autres. Pas de choix a l'heure de sortie : reporter la chanson.
- Quand il ecoute, il peut preferer une version ecartee : garder les liens des deux versions dans planning/musique.md.
- REPUBLICATION : quand Leans prefere une autre version ou une nouvelle affiche, republier sur les TROIS reseaux : Instagram, TikTok et YouTube.
- « Trap humour » : affiche avec badge='HUMOUR' dans outils/affiche.py. Plus de nouvelles musiques droles, sauf demande.

## NOTES DU 29/12 (tache de production)
- Connecteur Unsplash toujours en panne (503) : v108, v109, v110 faites avec la banque (regle des 14 jours assouplie a 3-6 jours pour 2 photos de prison). Une photo (BdwZg4--fyI) a servi dans deux videos du meme jour : a eviter.
- Kling omni_ref : le clip « monde virtuel vu sur un ecran » a ete rendu DANS un ecran d'ordinateur avec un logo de marque en bas. Ne plus ecrire « seen on a computer screen » : decrire la scene directement, ajouter le grain d'ecran au montage. Recadrage possible (crop 748x1330:166:160 sur la sortie compose 1080x1920).
- Clip multi-plans : verifier la limite exacte entre les plans avant de decouper (le plan 3 commencait a 3,9 s, pas 3,3 s).
- Generic_build : le texte « EPISODE N · Abonne-toi... » a y=1345 chevauche le premier sous-titre (y=1360) : le mettre a y=410 (sous « L'HISTOIRE DE LIAM »), couverture a y=620.
- ElevenLabs : pas de temps des mots pour la voix de Liam (97 s) : calage par silencedetect (-35 dB, 0,18 s) + decoupe manuelle des phrases. Modele ASR retelecharge dans /home/claude/asr.
- Versets utilises en plus (regle des 60 jours) : Esaie 41:10 (30/12), Genese 6:2 (Liam ep9, 31/12).
- TikTok : v104 USA n°4 (28/12 13:00) en echec definitif, non reprogramme (perime).
- Credits au 29/12 16:10 : ElevenLabs 14 924 (seuil 16 jours x 890 = 14 240 : ca tient) ; Kling 462 (Liam 5 x 60 = 300 + Ayle t'encourage 3 x 50 = 150 jusqu'au 20/01 : marge ~12).
- File B Ayle&Co : 42 videos (n°33 a 74, dont les 4 musiques Pro n°68 a 71).

## NOTES DU 30/12 (tache de production)
- Jeudi 31/12 : pas de Biblique (jeudi), Liam ep. 9 deja programme, pas de 16:00 ; seule production : Ayle t'encourage ep. 2 (20:00).
- Ayle t'encourage : motif de signature FIXE desormais (re5-fa#5-la5, voir planning/ayle_encourage.md) ; l'ep. 1 n'en avait pas. Clip Kling multi-plans de 5 s = 3 plans (0-2 s, 2-3 s, 3-5 s) : le plan de 1 s ralenti x2,4 (minterpolate mci) tient 2 s.
- Connecteur Unsplash toujours en panne (503) : banque seule.
- YouTube : jour sans nouvelle video TheOne hors creneau special -> 1 envoi file B (perime en premier) + 1 musique Pro complete (Um cafe, TheOne 31/12 09:00).
- Credits au 30/12 15:10 : ElevenLabs 14 850 (seuil 15 jours x 890 = 13 350 : ca tient) ; Kling 412 (Liam 5 x 60 = 300 + Ayle t'encourage 2 x 50 = 100 jusqu'au 20/01 : marge ~12).
- File B Ayle&Co : 42 videos (n°33 a 75, sans n°65 envoye).

## NOTES DU 31/12 (tache de production)
- Vendredi 01/01 : v111 Biblique Philippiens 1:6 (05:00) + v112 concept japonais shoganai (16:00). Concept japonais suivant : ma, le vendredi 08/01 (verifier la definition dans 2 sources).
- Versets utilises en plus (regle des 60 jours) : Philippiens 1:6 (01/01/2027).
- Connecteur Unsplash toujours en panne (503) : banque seule.
- YouTube : 3 envois (Ayle&Co n°33 31/12 17:00, v111 TheOne 01/01 03:00, v112 TheOne 01/01 09:00). Les destinations Ayle&Co des nouvelles videos sont creees avec le bloc de liens deja dans le texte (desc_ayleco.py).
- Credits au 31/12 15:20 : ElevenLabs ~14 379 (seuil 14 jours x 890 = 12 460 : ca tient) ; Kling 412 (non utilise).
- File B Ayle&Co : 44 videos (n°34 a 77).

## LIAM : RECAP DE 50 S AU CHANGEMENT DE CHAPITRE (Leans, 31/12 21:09, remplace la version de 21:04)
- PREMIER episode de chaque nouveau chapitre (12, 23, 34, 45, 56, 67) : 50 s de recapitulatif facon bande-annonce, puis l'episode complet de 1 min 30. Une seule video, ~2 min 20.
- Regles, calendrier et texte : series/liam/RECAP_CHAPITRES.md. A LIRE avant de produire un de ces episodes. Premier : ep. 12 (lundi 11/01, produit samedi 09/01).
- L'ep. 11 reste a 1 min 30, avec « Fin du chapitre un. » avant l'annonce.
- Aucun credit Kling pour le recap. Prevoir ~750 credits ElevenLabs de plus ce jour-la.
- Des l'ep. 10 : garder les originaux Kling (clip + images) dans series/liam/originaux/epNN/ (liens Kling valables 24 h).

## LIAM : TOUJOURS ECRIRE COMME UN SCENARISTE DE FILM (Leans, 31/12 21:11 et 21:12, rappel de toutes ses consignes)
S'applique a CHAQUE episode et a chaque recap. Avant d'enregistrer la voix, relire le script a voix haute et verifier :
1. Une scene : un lieu, une heure, un geste. Pas un resume.
2. Quelqu'un veut quelque chose, quelqu'un ou quelque chose l'en empeche.
3. On montre, on n'explique pas. Si l'image le dit, la voix se tait.
4. Pas de liste, pas de suite de phrases baties pareil (« X fait ceci. Y fait cela. »). Varier : une phrase longue, un mot seul, un silence.
5. Un detail concret qu'on retient (un manteau oublie, une main fermee).
6. Des repliques qu'une vraie personne dirait, avec un non-dit.
7. La derniere image change le sens de ce qu'on vient de voir, et donne envie de la suite.
8. Coherence avec FILM.md et les episodes deja sortis.
Si un seul point manque, reecrire avant de produire. Modele : ep. 9.

## LIAM : GUIDE SHOWRUNNER (Leans, 31/12 21:19) - A LIRE AVANT CHAQUE EPISODE
- series/liam/GUIDE_SHOWRUNNER.md fait foi a partir de l'ep. 10 : roles, regles, signature formelle par chapitre, format de sortie en tableau. Modele rempli : scripts/ep10_le_nom.md.
- Duree : ~90 s (85 a 100 s acceptes). Voix ~145 mots au total, a adapter. Le guide se suit A PEU PRES (Leans, 21:21) : l'histoire passe avant le format. Le button est la derniere image, apres le verset et l'annonce.

## EJAY NEWTON : VIDEOS A REPOSTER (Leans, 31/12)
- Style, langues, doublage gratuit et interdits : series/ejaynewton/README.md. N'utiliser que les videos envoyees par Leans. Rien publier avant son oui.

## NOTES DU 01/01 (tache de production)
- Samedi 02/01 : seule video = Histoire Vraie v113 (D.B. Cooper), Unsplash seul (banque). Connecteur Unsplash toujours en panne.
- ElevenLabs facture maintenant ~1 credit par caractere (v113 : 807 credits pour ~800 caracteres), et non 0,5 : refaire les estimations. 13 572 restants au 01/01 15:20 (seuil 13 jours x 890 = 11 570 : ca tient). Liam ~1 500 + France ~1 300 samedi : prevoir ~2 800.
- Anciennes descriptions Ayle&Co de la file B : contiennent souvent « Images en partie generees par IA » et #ia : check_mentions refuse, nettoyer avant chaque envoi.
- Machines a ecrire : la banque m_x9ej4BeK4 porte la marque « Mercedes » : flouter la source (box 590,1600,1000,1780 sur 1620x2422) a chaque usage.

## NOTES DU 02/01 (tache de production)
- v114 Biblique Psaume 118:24 (03/01 05:00), v115 Motivation (03/01 16:00), v116 France n°5 (03/01 19:00), v117 Liam ep. 10 (04/01 05:55). Versets utilises en plus (regle des 60 jours) : Psaume 118:24 (03/01), Esaie 47:13 (Liam ep10, 04/01).
- Liam : la voix Bass lit ~2,6 mots/s ; 122 mots = 47 s, pas 90 s. Ecrire ~170 a 190 mots pour un episode de 90 s (silences compris). Ep. 10 sauve par rubberband (tempo 0,88, naturel) + silences du script : 80 s au lieu de 90. Outil : scratchpad vo117.py (segments source -> destination, tempo) et seg.json lu par le cfg (fonction M(t)).
- generic_build.py : nouveau parametre optionnel MUTE=[(debut, fin), ...] (temps de la video) pour couper la musique au moment cle, fondus de 0,6 s.
- ElevenLabs : les textes longs (France 68 s) ne renvoient pas les temps des mots ; calage par silencedetect + alignement des phrases (scratchpad align.py, comme outils/align_phrases.py) puis verification ASR des fenetres douteuses.
- vidIQ : le quota YouTube se remet a zero a minuit heure du Pacifique (09:00 Paris) : confirme.
- Connecteur Unsplash toujours en panne (502) : banque seule (regle des 14 jours assouplie a 8-13 jours pour les photos France et Bible).
- Credits au 02/01 15:40 : ElevenLabs 10 979 (seuil 12 jours x 890 = 10 680 : ca tient, de justesse ; USA dimanche ~1 300) ; Kling 348 (Liam ep11-14 4 x 64 = 256 + Ayle t'encourage ep3 10 + ep4 50 + covers ~20 = 336 : marge 12).
- File B Ayle&Co : 46 videos (n°35 a 79, + v113/v114/v115 a ajouter) ; aucun envoi Ayle&Co le 02/01 (3 envois dates).

## PERIODE VIDEOS INVITEES : BIBLIQUE 2 PAR SEMAINE, TIKTOK 4 PAR JOUR MAX (Guillaume, 02/01 20:20 a 20:28) - PRIME SUR LES REGLES PRECEDENTES
- BIBLIQUE : 2 par semaine, MERCREDI et DIMANCHE 05:00, du 04/01 au 10/02 (partout : Instagram, YouTube, TikTok). NE PAS produire celles du mardi et du vendredi. Ne pas les remplacer par une autre video. v114 (dimanche 03/01) reste programmee.
- RETOUR AU RYTHME NORMAL (4 par semaine : mardi, mercredi, vendredi, dimanche) a partir du vendredi 12/02, une fois toutes les dates TikTok de planning/invites_calendrier.json passees. S'il en reste, garder 2 par semaine jusqu'a la derniere.
- ORDRE DES LANGUES (toujours) : video COMPLETE en francais, anglais, portugais, espagnol, chinois, japonais ; ENSUITE les shorts, dans le meme ordre de langues. Ne jamais sortir un short avant la complete du meme message.
- TIKTOK : 4 videos par jour MAXIMUM, toutes videos comprises (base, musique, invites), jusqu'au 10/02 ; 3 par jour ensuite. Compter avec vidiq_social_post_list (TIKTOK, jour entier) avant chaque programmation, creneaux reserves compris. Raison : la rafale du 20/11 avait bloque les vues.
- Invites sur TikTok : FR, EN et PT. Instagram : toutes les langues, du 03/01 au 19/01 (creneaux exacts : champ « quand »).
- La qualite et la voix des Biblique ne changent pas.
- TITRES YOUTUBE DES INVITES (Guillaume, 02/01 21:18, toujours, TheOne et Ayle&Co) : ajouter a la fin le nom de la personne puis son hashtag : « Titre #shorts || EJ NEWTON #ejaynewton », « || SHERRIDAN ATKINSON #sherridanatkinson », « || PHILIP ANTHONY MITCHELL #philipanthonymitchell » (100 caracteres maximum ; prime sur la limite de 70). Titres prets dans outils/invites/tout.json et series/ejaynewton/01_prier_longtemps/textes.md. Meme format pour tout nouvel invite.
