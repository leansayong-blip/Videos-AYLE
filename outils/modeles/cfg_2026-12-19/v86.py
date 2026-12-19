D="/home/claude/work/v86"; VO=0.3; END=83.4
X="/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
GRADE=("colorbalance=rs=-0.05:gs=-0.01:bs=0.06:rh=0.02:bh=0.02,eq=contrast=1.1:saturation=0.85:brightness=0.0,vignette=PI/4.4")
L=",eq=gamma=1.3:brightness=0.04"
T=[("a0","lea_last",0,None,1.00,1.10,""),("a1","a1",3.0,"fadeblack",1.00,1.14,""),("a2","hand",4.8,"fadeblack",1.28,1.16,""),("kl1","kl1",6.6,"fade",1.0,1.0,""),
("a3","hand",11.1,"fade",1.00,1.14,""),("a4","a4",13.0,"fadeblack",1.00,1.14,L),("a5","lea_mid",15.75,"fadeblack",1.00,1.12,""),("a6","a6",18.8,"fade",1.00,1.14,""),
("a7","a7",20.65,"fade",1.00,1.14,L),("a7b","a7b",22.95,"fade",1.10,1.00,L),("a8","a8",24.4,"fade",1.00,1.12,L),("a9","a9",26.2,"fadeblack",1.00,1.14,""),
("a10","a10",28.45,"fade",1.00,1.20,L),("a11","a11",32.2,"fade",1.10,1.00,",eq=gamma=1.3:brightness=0.02:contrast=1.15"),("a12","a12",33.75,"fade",1.00,1.14,L),("a13","a13",35.5,"fade",1.00,1.14,L),
("kl2","kl2",38.75,"fadeblack",1.0,1.0,""),("a14","lea_last",41.55,"fade",1.08,1.24,""),("a15","a15",45.4,"fadeblack",1.00,1.12,L),("a16","a16",46.55,"fade",1.12,1.00,""),
("a17","a17",48.45,"fadeblack",1.00,1.18,L),("a18","a18",51.6,"fade",1.00,1.12,L),("a19","a19",52.95,"fadeblack",1.00,1.20,""),("a20","a20",56.25,"fadeblack",1.00,1.12,L),
("a21","a21",57.65,"fade",1.00,1.12,L),("a22","a22",60.05,"fadewhite",1.00,1.12,""),("a23","a23",63.6,"fade",1.00,1.14,L),("a24","a24",66.3,"fade",1.10,1.00,""),
("a25","a25",69.1,"fadewhite",1.00,1.12,""),("a26","a26",71.55,"fade",1.00,1.14,""),("a27","a27",74.25,"fade",1.10,1.00,""),("a28","a28",76.5,"fadeblack",1.00,1.14,L)]
SCENES=[(n,s,z0,z1,(T[i+1][2]-t if i+1<len(T) else None),tr,(0 if tr is None else 0.3),ex,"c") for i,(n,s,t,tr,z0,z1,ex) in enumerate(T)]
COVER=("Ma machine m'a\nparlé avec *la *voix\n*de *ma *sœur.",2.8,dict(size=92,y=1130,maxw=1020))
HOOKS=[("L'HISTOIRE DE LIAM",0.0,3.0,dict(size=52,y=330,stroke=6)),
("ÉPISODE 6 · Abonne-toi et like pour la suite",0.0,3.0,dict(size=44,y=1345,stroke=5,maxw=980)),
("VEILLEZ DONC",14.3,15.7,dict(size=96,y=760,stroke=7)),
("LA NUIT DE L'ORAGE",20.7,24.2,dict(size=58,y=560,stroke=6)),
("3 H 33",48.6,51.5,dict(size=130,y=620,stroke=8)),
("CE QUI EXISTE DÉJÀ",60.2,69.0,dict(size=60,y=560,stroke=6)),
("CE QUE DIT LA BIBLE",69.2,76.3,dict(size=60,y=560,stroke=6)),
("MATTHIEU 25:13",70.6,76.3,dict(size=48,y=1580,stroke=5))]
CAPS=[(2.82,4.05,"Et j'ai failli *la *croire."),
(4.65,5.95,"Tout est parti d'un *bracelet."),
(6.4,7.35,"Un vendredi soir,"),
(7.58,8.65,"*Léa est venue dîner."),
(9.0,10.6,"Elle a posé son poignet sur la table."),
(10.92,12.4,"Un *anneau *d'argent, tout simple."),
(12.72,13.7,"Et *deux *mots gravés."),
(15.68,17.05,"J'ai demandé ce que ça voulait dire."),
(17.42,18.15,"Elle a répondu~:"),
(18.6,20.1,"«~Tu as oublié la nuit de *l'orage~?~»"),
(20.44,21.4,"Je n'avais pas *oublié."),
(21.75,22.55,"J'avais *14~ans."),
(22.84,23.8,"Elle, *six."),
(24.22,25.5,"J'étais sorti *en *cachette."),
(25.55,27.8,"Et tout le quartier a été plongé *dans *le *noir."),
(28.24,29.72,"Quand je suis rentré, trempé,"),
(30.08,31.65,"elle était assise *derrière *la *porte."),
(31.98,33.1,"Une *lampe *de *poche à la main."),
(33.5,34.75,"La pile était presque *morte."),
(35.25,36.45,"«~*Je *veillais, Liam."),
(36.8,38.0,"Pour que tu *retrouves la maison.~»"),
(38.5,41.05,"Vingt ans plus tard, elle m'a regardé de la même façon."),
(41.6,42.85,"«~C'est encore *moi qui veille."),
(43.25,44.75,"Mais toi, tu *t'éloignes.~»"),
(45.2,45.95,"Elle est partie."),
(46.3,47.85,"Je me suis endormi devant mes *écrans."),
(48.27,51.12,"À 3~h~33, une *voix est sortie du haut-parleur."),
(51.5,52.35,"La voix de *Léa."),
(52.72,53.7,"«~*Dors, Liam."),
(54.05,55.55,"Maintenant, c'est *moi qui veille.~»"),
(56.07,57.05,"J'ai appelé ma sœur."),
(57.43,57.98,"Elle *dormait."),
(58.41,59.3,"Elle n'avait *rien *dit."),
(59.88,61.2,"Ce qui existe déjà."),
(61.62,64.8,"En janvier 2023, des chercheurs ont présenté"),
(64.8,66.3,"une IA capable d'*imiter *une *voix,"),
(66.35,68.35,"à partir de *3~secondes d'enregistrement."),
(68.87,69.9,"Ce que dit la Bible."),
(70.26,71.1,"«~*Veillez *donc,"),
(71.3,73.6,"puisque vous ne savez ni *le *jour, ni *l'heure.~»"),
(74.06,75.85,"Matthieu~25, verset~13."),
(76.35,77.95,"Épisode~7, *jeudi."),
(78.3,80.1,"*Abonne-toi, et *like pour la suite.")]
FINS=[("ÉPISODE 7\n*JEUDI",76.4,None,dict(size=96,y=880))]
BPM=64; STEP=0.5; PAT=[0,2,1,2,0,2,1,0]; PLUCK_FROM=3.0; PAD=1.35
PROG=[[57,60,64],[53,57,60],[50,53,57],[52,56,59]]; BASS=[33,29,26,28]
TRAP=0; TRAP_FROM=0
