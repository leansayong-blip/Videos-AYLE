# Serie Histoire Vraie mercredi 23/12 : la treve de Noel 1914 (Unsplash seul)
D="/home/claude/work/v94"; VO=0.3; END=62.2
X="/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
GRADE=("colorchannelmixer=.55:.35:.10:0:.45:.40:.15:0:.35:.32:.25,eq=contrast=1.12:saturation=1.0:brightness=-0.01,vignette=PI/4.2,noise=alls=6:allf=t")
L=",eq=gamma=1.25:brightness=0.03"
T=[("a0","M0y5ceHppPM",0,None,1.00,1.10,L),("a1","i_GkkR_V3xk",3.9,"fadeblack",1.00,1.14,""),("a2","WFe1wqJFC9Y",6.6,"fade",1.12,1.00,""),
("a3","QhD1_2xqbNA",8.8,"fade",1.00,1.16,",eq=brightness=-0.12:contrast=1.3"),("a4","3CA_-xcpulY",12.6,"fadeblack",1.00,1.14,",eq=gamma=1.4:brightness=0.05"),
("a5","7P4_9JxGcDc",17.4,"fade",1.10,1.00,""),("a6","XDI4V4lcs5A",18.6,"fade",1.00,1.12,L),("a7","aFchCQMUz7w",19.8,"fade",1.00,1.14,""),
("a8","9he1mSaFsQg",23.1,"fadeblack",1.00,1.10,""),("a9","9UsaGUXm08E",25.2,"fadewhite",1.00,1.12,""),("a10","v9sAFGJ3Ojk",28.3,"fade",1.00,1.14,""),
("a11","QhlWFtwBBlI",30.9,"fade",1.10,1.00,""),("a13","ju6xSKxboiY",34.8,"fadeblack",1.00,1.12,""),
("a14","ubB4GiG1L_Y",37.6,"fade",1.00,1.12,""),("c1","card1",41.1,"fadeblack",1.00,1.06,""),("a15","kqiXEgR1fBo",43.1,"fade",1.00,1.12,""),
("c2","card2",45.9,"fadeblack",1.00,1.06,""),("a16","fqbwzzAVCG0",48.4,"fade",1.00,1.14,",eq=brightness=-0.05"),("a17","SkhiApaNsTw",51.4,"fadewhite",1.00,1.12,L),
("c3","card3",54.9,"fadeblack",1.00,1.06,"")]
SCENES=[(n,s,z0,z1,(T[i+1][2]-t if i+1<len(T) else None),tr,(0 if tr is None else 0.3),ex,("t" if n=="a12" else "c")) for i,(n,s,t,tr,z0,z1,ex) in enumerate(T)]
COVER=("1914~: ils ont\n*arrêté *la *guerre\npour Noël.",3.2,dict(size=100,y=1060,maxw=1000))
HOOKS=[("SÉRIE HISTOIRE VRAIE",0.0,3.2,dict(size=52,y=330,stroke=6)),
("24 DÉCEMBRE 1914",3.95,6.4,dict(size=96,y=640,stroke=7)),
("BELGIQUE",6.65,8.6,dict(size=96,y=640,stroke=7)),
("100 MÈTRES",8.85,12.3,dict(size=110,y=640,stroke=8)),
("CHANTS DE NOËL",20.0,22.9,dict(size=90,y=640,stroke=7)),
("25 DÉCEMBRE",25.3,28.0,dict(size=96,y=640,stroke=7)),
("NO MAN'S LAND",28.4,30.7,dict(size=90,y=640,stroke=7)),
("AUCUN ORDRE",37.7,40.9,dict(size=96,y=640,stroke=7)),
("COUR MARTIALE",41.2,42.9,dict(size=96,y=820,stroke=7)),
("1915",43.2,45.7,dict(size=150,y=640,stroke=8)),
("PLUS JAMAIS\nÀ CETTE ÉCHELLE",46.0,48.2,dict(size=84,y=820,stroke=7)),
("1918",48.5,51.2,dict(size=150,y=640,stroke=8))]
CAPS=[(3.59,5.85,"*24 *décembre *1914."),(6.29,8.2,"En Belgique, entre *deux *tranchées,"),
(8.49,11.8,"il y a cent mètres de *boue, de *barbelés et de *morts."),(12.31,12.95,"Ce soir-là,"),
(13.19,16.6,"les soldats britanniques voient des *lumières s'allumer sur les tranchées allemandes."),
(17.13,17.85,"Des *bougies."),(18.26,19.05,"Des *lanternes."),(19.52,22.35,"Puis des *chants *de *Noël montent, en allemand."),
(22.79,24.45,"Les Britanniques *répondent en chantant."),(24.95,27.85,"Le lendemain, des hommes sortent, *sans *arme."),
(28.04,30.35,"Ils se *serrent *la *main au milieu du no man's land."),(30.56,31.8,"Ils échangent du *tabac,"),
(31.91,32.75,"des *cigarettes,"),(32.93,34.25,"des *boutons d'uniforme."),(34.54,36.75,"Ils enterrent leurs morts, *ensemble."),
(37.29,38.8,"*Personne n'a donné cet ordre."),(38.94,40.65,"Les états-majors sont *furieux."),
(40.83,42.45,"On menace de la *cour *martiale."),(42.81,45.35,"Un an plus tard, les ordres sont *renforcés."),
(45.62,47.75,"Plus jamais une trêve *de *cette *ampleur."),(48.06,50.65,"Et la guerre va encore durer *presque *quatre *ans."),
(51.13,54.1,"Pendant une nuit, des ennemis ont *choisi *la *paix."),(54.68,57.35,"Toi, avec qui tu ferais *la *trêve à ce Noël~?"),
(57.69,59.3,"*Abonne-toi pour la suite de la série.")]
FINS=[("Avec qui\ntu ferais *la *trêve~?",54.95,None,dict(size=90,y=760,font=X))]
BPM=60; STEP=0.5; PAT=[0,2,1,2,0,1,2,1]; PLUCK_FROM=3.5; PAD=1.5
PROG=[[52,55,59],[48,52,55],[45,48,52],[47,50,54]]; BASS=[40,36,33,35]
TRAP=0; TRAP_FROM=0
