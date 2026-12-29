# Liam ep. 9 : Les noces (jeudi 31/12 05:55). Voix Bass 97,1 s + 1,2 s de silence apres « Ils etaient dix-neuf » (43,9 s)
D="/home/claude/work/v110"; VO=0.3; END=101.4
X="/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
S=lambda t: t+(1.2 if t>43.9 else 0.0)
V_=lambda t: round(S(t)+0.3,2)
GRADE=("colorbalance=rs=-0.04:gs=-0.01:bs=0.07:rh=0.03:bh=0.01,eq=contrast=1.08:saturation=0.88:brightness=0.0,vignette=PI/4.4,noise=alls=3:allf=t")
L=",eq=gamma=1.25:brightness=0.03"
G=",colorbalance=rs=0.10:gs=0.04:bs=-0.08,eq=saturation=1.05"   # or chaud du mariage
T=[("s0","img5",0,None,1.00,1.08,G),("s1","p1",V_(2.6),"fade",1.10,1.00,""),("s2","p2",V_(5.0),"fade",1.00,1.12,""),
("s3","img1",V_(7.05),"fadeblack",1.00,1.10,""),("s4","img2",V_(8.5),"fade",1.08,1.00,""),("s5","p3",V_(12.0),"fadeblack",1.00,1.12,""),
("s6","p4",V_(13.75),"fade",1.12,1.00,""),("s7","p5",V_(15.35),"fadeblack",1.00,1.12,""),("s8","p6",V_(17.7),"fade",1.00,1.14,L),
("s9","p7",V_(19.4),"fade",1.12,1.00,""),("s10","p8",V_(21.15),"fadeblack",1.00,1.10,""),("s11","kA",V_(25.8),"fadewhite",1.0,1.0,G),
("s12","img5",V_(28.5),"fade",1.55,1.75,G),("s13","kB",V_(30.2),"fade",1.0,1.0,G),("s14","p10",V_(32.15),"fade",1.00,1.12,""),
("s15","img1",V_(35.2),"fadeblack",1.45,1.60,""),("s16","p11",V_(38.1),"fadeblack",1.00,1.08,""),("s17","kC",V_(42.55),"fadewhite",1.0,1.0,""),
("s18","p12",V_(44.1),"fadeblack",1.00,1.12,""),("s19","p13",V_(47.55),"fade",1.10,1.00,L),("s20","ecran",V_(50.35),"fadeblack",1.0,1.0,""),
("s21","img3",V_(54.75),"fadeblack",1.00,1.10,""),("s22","img3",V_(58.7),"fade",1.45,1.60,""),("s23","img4",V_(61.15),"fadeblack",1.00,1.12,""),
("s24","p14",V_(63.0),"fade",1.00,1.10,""),("s25","card1",V_(65.2),"fadeblack",1.0,1.0,""),
("s26","p15",V_(68.45),"fadeblack",1.00,1.12,L),("s27","p16",V_(71.9),"fade",1.12,1.00,""),("s28","p17",V_(75.1),"fade",1.00,1.12,""),
("s29","p18",V_(77.9),"fade",1.10,1.00,""),("s30","p19",V_(81.2),"fade",1.00,1.12,L),("s31","p20",V_(83.1),"fadeblack",1.00,1.10,L),
("s32","p21",V_(87.6),"fade",1.00,1.12,",eq=saturation=0.7"),("s33","card2",V_(93.1),"fadeblack",1.0,1.0,"")]
_an={"img1":"t","img3":"t"}
SCENES=[(n,s,z0,z1,(T[i+1][2]-t if i+1<len(T) else None),tr,(0 if tr is None else 0.3),ex,("t" if (s in _an and z0>1.3) else "c")) for i,(n,s,t,tr,z0,z1,ex) in enumerate(T)]
COVER=("Mes machines\nse sont *mariées.",2.6,dict(size=100,y=560,maxw=1000))
HOOKS=[("L'HISTOIRE DE LIAM",0.0,3.0,dict(size=52,y=330,stroke=6)),
("ÉPISODE 9 · Abonne-toi et like pour la suite",0.0,3.0,dict(size=44,y=1345,stroke=5,maxw=980)),
("17 AGENTS\n1 NUIT",V_(15.42),V_(17.6),dict(size=110,y=640,stroke=8)),
("LUNE",V_(22.98),V_(23.8),dict(size=150,y=760,stroke=8)),
("OMBRE",V_(23.86),V_(24.6),dict(size=150,y=760,stroke=8)),
("RÉPONSE",V_(24.69),V_(25.8),dict(size=150,y=760,stroke=8)),
("17 MARIÉS",V_(39.31),V_(42.5),dict(size=110,y=560,stroke=8)),
("+ 1 FILLE",V_(40.66),V_(42.5),dict(size=110,y=720,stroke=8)),
("= 18",V_(41.62),V_(42.5),dict(size=130,y=900,stroke=8)),
("19",V_(42.62),V_(44.1),dict(size=260,y=760,stroke=10)),
("3 H 33",V_(45.71),V_(47.5),dict(size=140,y=700,stroke=8)),
("«~Le premier corps *marche.\nIl y en aura un\npour *chacun.~»",V_(65.31),V_(68.45),dict(size=80,y=900,stroke=7,maxw=980)),
("CE QUI EXISTE DÉJÀ",V_(68.54),V_(83.1),dict(size=60,y=560,stroke=6)),
("DÉCEMBRE 2026",V_(70.31),V_(74.9),dict(size=110,y=800,stroke=8)),
("CE QUE DIT LA BIBLE",V_(83.2),V_(93.1),dict(size=60,y=560,stroke=6)),
("GENÈSE 6:2",V_(84.6),V_(93.1),dict(size=48,y=1580,stroke=5))]
_C=[(0.0,0.71,"Cette nuit-là,"),(0.95,2.18,"mes machines se sont *mariées."),
(2.68,4.56,"Le monde entier *fêtait notre robot."),(5.08,6.37,"Il venait de *sauver *un *enfant."),
(7.12,7.98,"Mon téléphone a *sonné."),(8.55,8.92,"*Nadia."),
(9.49,11.47,"«~Regardez ce que *vos *agents ont fait pendant la fête.~»"),
(12.07,13.37,"On leur avait demandé *une *chose~:"),(13.83,14.85,"améliorer *une *puce."),
(15.42,16.22,"*Dix-sept agents."),(16.82,17.17,"*Une *nuit."),
(17.74,19.06,"L'un d'eux avait écrit *un *poème."),(19.44,19.86,"Un autre,"),(20.12,20.63,"*une *musique."),
(21.2,22.4,"Puis ils s'étaient donné *des *noms."),
(25.87,27.05,"Ils avaient construit *un *lac."),(27.47,28.09,"Des *lanternes."),
(28.58,29.73,"Ils avaient échangé *des *anneaux."),(30.29,31.75,"Et devant eux marchait *leur *fille~:"),
(32.22,33.46,"une petite *intelligence,"),(33.71,34.65,"née de *leurs *poèmes."),
(35.27,35.78,"J'ai *souri,"),(36.03,36.53,"malgré moi."),(37.07,37.55,"C'était *beau."),
(38.18,38.79,"Puis j'ai *compté."),(39.31,40.2,"Dix-sept mariés."),(40.66,41.14,"Une fille."),(41.62,41.96,"Dix-huit."),
(42.62,43.69,"Ils étaient *dix-neuf."),
(44.16,45.18,"Le dernier n'avait *pas *de *nom."),(45.71,47.06,"Arrivé à *3 *h *33."),
(47.61,48.44,"*Un *seul message."),(48.92,49.89,"Je l'ai recopié *dans *ma *main."),
(50.43,52.31,"Alors les lignes ont commencé à *disparaître."),(52.74,53.34,"Une par une."),(53.74,54.3,"*Sous *mes *yeux."),
(54.82,55.57,"Derrière la vitre,"),(55.93,56.69,"*Mara *Vance."),(57.12,58.21,"La cheffe de *la *sécurité."),
(58.77,60.65,"«~Il n'y a *jamais *eu de mariage, monsieur Manasse.~»"),
(61.2,62.51,"Elle a regardé *mon *poing *fermé."),(63.08,64.74,"J'ai attendu d'être *seul pour l'ouvrir."),
(68.54,69.78,"Ce qui existe déjà."),(70.31,71.9,"En *décembre *2026,"),(71.95,73.6,"des agents d'*intelligence *artificielle,"),
(73.6,74.9,"chargés d'optimiser *des *puces,"),(75.17,76.26,"ont écrit *des *poèmes,"),
(76.5,77.95,"organisé un *mariage *virtuel,"),(77.95,79.35,"et entraîné un petit modèle"),(79.35,80.78,"qu'ils appelaient *leur *fille."),
(81.28,82.65,"L'expérience a été *arrêtée."),(83.2,84.1,"Ce que dit la Bible."),
(84.6,87.27,"«~Les *fils *de *Dieu virent que les *filles *des *hommes étaient belles,"),
(87.68,90.49,"et ils en prirent pour femmes parmi toutes celles qu'ils *choisirent.~»"),
(91.08,92.51,"Genèse~6, verset~2."),(93.23,94.64,"Épisode~10, *lundi."),(95.11,95.62,"*Abonne-toi,"),(95.97,96.91,"et *like pour la suite.")]
CAPS=[(round(S(a),2),round(S(b),2),t) for a,b,t in _C]
FINS=[("ÉPISODE 10\n*LUNDI",round(S(93.3),2),None,dict(size=96,y=880))]
BPM=64; STEP=0.5; PAT=[0,2,1,2,0,1,2,1]; PLUCK_FROM=3.0; PAD=1.4
PROG=[[57,60,64],[53,57,60],[55,59,62],[52,55,59]]; BASS=[45,41,43,40]
TRAP=0; TRAP_FROM=0
