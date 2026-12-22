# Liam ep. 7 : Ejay (signe sans lire). Voix Bass 79,4 s
D="/home/claude/work/v95"; VO=0.3; END=82.2
X="/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
GRADE=("colorbalance=rs=-0.04:gs=-0.01:bs=0.07:rh=0.03:bh=0.01,eq=contrast=1.1:saturation=0.82:brightness=0.0,vignette=PI/4.4")
L=",eq=gamma=1.3:brightness=0.04"
T=[("a0","Vn7LOc5PE-E",0,None,1.30,1.38,L),("kl1","kl1",3.6,"fadeblack",1.0,1.0,""),("a2","oFNFhxx08_g",6.6,"fade",1.00,1.12,",eq=saturation=0.7"),
("a3","PZMTp_o-Okg",8.4,"fade",1.10,1.00,""),("a4","ry8c7ZWzu1s",9.6,"fadeblack",1.00,1.14,L),("a5","U-ctw65FKAU",12.9,"fade",1.00,1.16,L),
("a6","BQjlhLyiKjk",15.8,"fade",1.12,1.00,L),("a7","fNxmdlYHRm8",17.1,"fadeblack",1.00,1.12,""),("a8","BdwZg4--fyI",20.4,"fade",1.00,1.14,",eq=saturation=0.35"),
("a9","YKW0JjP7rlU",22.1,"fade",1.00,1.12,""),("a10","V6lpEsglnVE",23.0,"fade",1.10,1.00,""),("a11","dcZKujyVRXg",24.1,"fade",1.00,1.12,L),
("a12","m_x9ej4BeK4",25.9,"fadeblack",1.00,1.16,L),("a13","z2P4FRSbYHI",29.9,"fadewhite",1.00,1.12,""),("a14","4DvkOBYb8IM",33.0,"fadeblack",1.10,1.00,""),
("a15","9h8Nhj8fy_E",36.3,"fade",1.00,1.12,",eq=saturation=0.6"),("a16","lPAZ2mSA7zI",40.9,"fade",1.00,1.14,""),("kl2","kl2",43.1,"fade",1.0,1.0,""),
("a18","HSw1ur6wkSs",46.7,"fadeblack",1.00,1.10,L),("a19","lIc_Eji_uTM",49.4,"fade",1.00,1.14,L),
("a20","8YMbLoUWO_A",51.6,"fadeblack",1.00,1.16,""),("kl3","kl3",56.2,"fade",1.0,1.0,""),("c1","card1",58.9,"fadeblack",1.00,1.08,""),
("c2","card2",63.2,"fade",1.00,1.08,""),("a21","flzmb6jUZSc",67.9,"fadewhite",1.00,1.14,L),("a22","Cq5NaI0yKBE",72.8,"fade",1.00,1.12,""),
("c3","card3",75.6,"fadeblack",1.00,1.06,"")]
SCENES=[(n,s,z0,z1,(T[i+1][2]-t if i+1<len(T) else None),tr,(0 if tr is None else 0.3),ex,("t" if n=="a0" else "c")) for i,(n,s,t,tr,z0,z1,ex) in enumerate(T)]
COVER=("Il devait\nnous arrêter.\nIl n'a *rien *lu.",2.9,dict(size=96,y=1120,maxw=1000))
HOOKS=[("L'HISTOIRE DE LIAM",0.0,3.0,dict(size=52,y=330,stroke=6)),
("ÉPISODE 7 · Abonne-toi et like pour la suite",0.0,3.0,dict(size=44,y=1345,stroke=5,maxw=980)),
("EJAY BAPTISTE",3.75,6.4,dict(size=88,y=640,stroke=7)),
("312 PAGES",20.5,22.0,dict(size=120,y=640,stroke=8)),
("SANS CONTRÔLE\nHUMAIN",30.0,32.3,dict(size=96,y=640,stroke=7)),
("30 SECONDES",45.4,46.6,dict(size=110,y=640,stroke=8)),
("CE QUI EXISTE DÉJÀ",59.1,67.6,dict(size=60,y=560,stroke=6)),
("MARS 2023",60.9,63.1,dict(size=120,y=820,stroke=8)),
("CE QUE DIT LA BIBLE",68.0,75.4,dict(size=60,y=560,stroke=6)),
("ÉSAÏE 56:10",69.5,75.4,dict(size=48,y=1580,stroke=5))]
CAPS=[(3.42,6.0,"Il s'appelait *Ejay *Baptiste."),
(6.39,7.75,"Chez Helion, on l'appelait *le *gardien."),
(8.1,9.1,"Conseiller *éthique."),
(9.34,11.3,"Avant ça, il avait été *pasteur."),
(11.61,12.3,"*Vingt ans."),
(12.61,15.2,"Sur son bureau, il gardait encore une vieille *Bible."),
(15.54,16.4,"Toujours *fermée."),
(16.89,19.9,"Ce lundi-là, je lui ai apporté le dossier du *premier *corps."),
(20.15,21.5,"Trois cent douze *pages."),
(21.85,22.6,"Les *capteurs."),
(22.73,23.75,"La *force des bras."),
(23.8,25.3,"Les mises à jour *à *distance."),
(25.59,26.7,"Et, *au *milieu,"),
(27.02,29.3,"une ligne que j'avais glissée *sans la souligner~:"),
(29.6,31.8,"le corps peut fonctionner *sans *contrôle *humain."),
(32.74,34.0,"Je m'attendais à des *questions."),
(34.18,35.6,"Au fond, *j'en *voulais."),
(36.02,36.75,"Il a *souri."),
(37.18,39.2,"«~Victor dit que c'est pour *soigner les gens."),
(39.46,40.3,"*Ça *me *suffit.~»"),
(40.6,42.6,"Il a tourné les pages jusqu'à *la *dernière."),
(42.86,43.65,"Et il a *signé."),
(43.92,44.6,"*Sans *lire."),
(45.08,45.9,"*Trente secondes."),
(46.42,47.2,"En sortant,"),
(47.42,48.65,"je me suis senti *léger."),
(49.1,50.8,"C'est ça qui aurait dû *me *faire *peur."),
(51.38,52.3,"Tard ce soir-là,"),
(52.52,54.4,"la lumière de son bureau était *encore *allumée."),
(54.79,55.7,"Il ne travaillait *pas."),
(56.02,57.15,"Il regardait *sa *Bible."),
(57.41,58.3,"*Sans *l'ouvrir."),
(58.79,60.2,"Ce qui existe déjà."),
(60.81,62.9,"En mars~2023, un *géant *de *la *tech"),
(62.95,65.7,"a supprimé toute son équipe chargée de *l'éthique de l'IA,"),
(65.96,67.45,"en pleine *course à l'IA."),
(67.74,68.85,"Ce que dit la Bible."),
(69.25,72.2,"«~Ses *gardiens sont tous *aveugles, sans intelligence.~»"),
(72.59,74.7,"Ésaïe~56, verset~10."),
(75.39,77.0,"Épisode~8, *lundi."),
(77.46,79.3,"*Abonne-toi, et *like pour la suite.")]
FINS=[("ÉPISODE 8\n*LUNDI",75.45,None,dict(size=96,y=880))]
BPM=70; STEP=0.5; PAT=[0,1,2,1,0,2,1,2]; PLUCK_FROM=3.0; PAD=1.4
PROG=[[50,53,57],[46,50,53],[48,52,55],[45,49,52]]; BASS=[38,34,36,33]
TRAP=0; TRAP_FROM=0
