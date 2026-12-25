# Serie Histoire Vraie samedi 26/12 : le casse de Nice 1976 (Unsplash seul, banque)
D="/home/claude/work/v99"; VO=0.3; END=53.6
X="/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
GRADE=("eq=saturation=0.32:contrast=1.14:brightness=-0.01,colorbalance=rs=-0.04:bs=0.06:rh=0.03:bh=-0.02,vignette=PI/4.2,noise=alls=6:allf=t")
L=",eq=gamma=1.25:brightness=0.03"
T=[("a0","a0",0,None,1.00,1.10,L),("a1","a1",3.4,"fadeblack",1.00,1.12,L),("a2","a2",6.8,"fade",1.12,1.00,""),
("a3","a3",9.5,"fade",1.00,1.12,""),("a4","a4",11.7,"fadeblack",1.00,1.16,",eq=gamma=1.3"),("a5","a5",14.4,"fade",1.00,1.18,",eq=gamma=1.3"),
("a6","a6",17.1,"fade",1.10,1.00,""),("a7","a7",18.8,"fade",1.00,1.14,""),("a8","a8",21.0,"fade",1.00,1.12,""),
("a9","a9",24.0,"fadeblack",1.00,1.10,""),("a10","a10",26.5,"fade",1.00,1.08,""),("a11","a11",29.5,"fadeblack",1.00,1.12,""),
("a12","a12",32.1,"fade",1.12,1.00,",hue=s=0"),("a13","a13",33.7,"fade",1.00,1.14,""),("a14","a14",36.5,"fade",1.00,1.12,""),
("a15","a15",38.9,"fade",1.00,1.12,L),("a16","a16",40.8,"fade",1.00,1.14,L),("a17","a17",42.3,"fadeblack",1.00,1.12,L),
("a18","a18",44.0,"fade",1.00,1.10,""),("a19","a19",47.0,"fadeblack",1.00,1.10,L),("a20","a20",50.2,"fade",1.00,1.10,L)]
SCENES=[(n,s,z0,z1,(T[i+1][2]-t if i+1<len(T) else None),tr,(0 if tr is None else 0.3),ex,"c") for i,(n,s,t,tr,z0,z1,ex) in enumerate(T)]
COVER=("Ils ont vidé\nune *banque\n*sans *un *coup *de *feu.",3.3,dict(size=96,y=1060,maxw=1000))
HOOKS=[("SÉRIE HISTOIRE VRAIE",0.0,3.3,dict(size=52,y=330,stroke=6)),
("NICE · JUILLET 1976",6.9,9.4,dict(size=88,y=640,stroke=7)),
("WEEK-END DU 14 JUILLET",9.6,11.6,dict(size=80,y=640,stroke=7)),
("LES ÉGOUTS",11.8,14.3,dict(size=110,y=640,stroke=8)),
("UN TUNNEL",14.5,17.0,dict(size=110,y=640,stroke=8)),
("DES CENTAINES\nDE COFFRES",18.9,20.9,dict(size=90,y=640,stroke=7)),
("+ DE 40 MILLIONS\nDE FRANCS",21.1,23.9,dict(size=88,y=640,stroke=7)),
("«~SANS ARMES,\nNI HAINE,\nNI VIOLENCE~»",26.6,29.4,dict(size=92,y=760,stroke=8)),
("OCTOBRE 1976",29.6,31.4,dict(size=96,y=640,stroke=7)),
("ALBERT SPAGGIARI",31.5,33.6,dict(size=86,y=640,stroke=7)),
("10 MARS 1977",33.8,36.4,dict(size=110,y=640,stroke=8)),
("LA FENÊTRE",36.6,38.8,dict(size=110,y=640,stroke=8)),
("JAMAIS RATTRAPÉ",42.4,43.9,dict(size=92,y=640,stroke=7)),
("L'ARGENT ?\nJAMAIS RETROUVÉ",44.1,46.9,dict(size=86,y=640,stroke=7))]
CAPS=[(3.16,6.4,"Ils ont vidé une *banque sans tirer un seul *coup *de *feu."),
(6.6,9.2,"*Nice, juillet *1976."),(9.28,11.36,"Le long week-end du *14 *juillet."),
(11.39,14.08,"Sous la ville, une équipe avance dans les *égouts."),(14.16,16.64,"Pendant des semaines, elle a creusé un *tunnel,"),
(16.68,18.32,"jusqu'à la salle des *coffres."),(18.44,20.64,"Des *centaines de coffres sont ouverts."),
(20.72,23.6,"Le butin~: plus de *quarante *millions de francs."),(23.64,25.68,"Avant de partir, ils écrivent sur le *mur~:"),
(26.16,28.72,"«~Sans armes, ni haine, ni violence.~»"),(29.2,31.84,"En octobre, *Albert *Spaggiari est *arrêté."),
(31.88,33.28,"Il *revendique le casse."),(33.32,36.8,"Mais le *10 *mars *1977, dans le bureau du *juge,"),
(36.88,38.48,"il *saute par la fenêtre..."),(38.6,40.48,"atterrit sur le *toit d'une voiture..."),
(40.52,41.92,"et s'enfuit *à *moto."),(41.96,43.52,"On ne l'a *jamais rattrapé."),
(43.56,46.48,"Et la plus grande partie de l'argent n'a *jamais été retrouvée."),
(46.72,49.28,"Toi, tu crois qu'un casse *sans *violence reste un *crime~?"),(49.76,50.88,"Dis-le en *commentaire.")]
FINS=[("Sans violence,\nça reste\nun *crime~?",47.0,None,dict(size=92,y=760,font=X))]
BPM=64; STEP=0.5; PAT=[0,2,1,2,0,1,2,1]; PLUCK_FROM=3.2; PAD=1.4
PROG=[[50,53,57],[46,50,53],[48,52,55],[45,49,52]]; BASS=[38,34,36,33]
TRAP=0; TRAP_FROM=0
