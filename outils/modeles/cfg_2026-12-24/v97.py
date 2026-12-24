# Biblique vendredi 25/12 (Noel) : 2 Corinthiens 9:15 « don ineffable » (epitre ; angle vendredi gratitude + Noel)
D="/home/claude/work/v97"; VO=0.3; END=44.2
X="/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
GRADE=("colorbalance=rs=0.05:gs=0.01:bs=-0.03:rh=0.05:gh=0.02,eq=contrast=1.06:saturation=0.92:brightness=0.0,vignette=PI/4.8,noise=alls=3:allf=t")
B=",eq=brightness=0.05:gamma=1.25"
T=[("b0","b0",0,None,1.00,1.10,",eq=brightness=0.03"),("b11","b11",3.6,"fade",1.10,1.00,",eq=saturation=0.7"),("b1","b1",7.1,"fade",1.00,1.12,""),
("b2","b2",10.9,"fadeblack",1.00,1.12,B),("b3","b3",14.9,"fade",1.00,1.14,B),
("b4","b4",18.8,"fade",1.10,1.00,B),("b5","b5",21.8,"fade",1.00,1.12,""),
("b6","b6",24.7,"fadewhite",1.00,1.14,""),("b7","b7",27.9,"fade",1.10,1.00,""),
("b10","b10",31.7,"fade",1.00,1.12,""),("b9","b9",34.8,"fadewhite",1.00,1.12,""),
("b8","b8",38.5,"fade",1.10,1.00,"")]
SCENES=[(n,s,z0,z1,(T[i+1][2]-t if i+1<len(T) else None),tr,(0 if tr is None else 0.3),ex,"c") for i,(n,s,t,tr,z0,z1,ex) in enumerate(T)]
COVER=("Rien pour toi\nsous le *sapin ?",1.85,dict(size=112,y=640,maxw=1000))
HOOKS=[("2 CORINTHIENS 9:15",10.9,15.8,dict(size=52,y=1580,stroke=5))]
CAPS=[(1.6,2.88,"*Rien pour toi sous le *sapin."),
(3.36,4.8,"Ou alors *tout *y *est,"),(4.88,6.24,"et tu te sens *vide quand même."),
(6.88,8.08,"L'apôtre *Paul écrit,"),(8.1,10.0,"dans la deuxième lettre aux *Corinthiens, chapitre~9~:"),
(10.64,12.48,"«~*Grâces soient rendues à Dieu"),(12.52,14.62,"pour son *don *ineffable~!~»"),
(14.64,15.52,"*Ineffable."),(15.92,18.08,"Un cadeau si *grand qu'il n'y a *pas *de *mots."),
(18.56,21.28,"Ce cadeau, c'est *un *enfant né dans une *étable."),
(21.52,22.4,"Pas d'*emballage."),(22.56,24.0,"Pas de *place pour lui à l'hôtellerie."),
(24.4,27.12,"Et pourtant, le *plus *beau *cadeau de l'histoire."),
(27.68,30.16,"Aujourd'hui, avant d'ouvrir quoi que ce soit,"),(30.24,30.96,"*ferme *les *yeux."),
(31.44,33.12,"Et dis *merci pour *trois *choses."),(33.44,34.08,"À *voix *haute."),
(34.56,35.68,"Tu n'as *pas *rien."),(35.92,37.68,"Tu as été *aimé *le *premier."),
(38.24,39.04,"*Joyeux *Noël."),(39.44,41.6,"Écris en commentaire ton *premier *merci.")]
FINS=[("Ton premier\n*merci ?",41.75,None,dict(size=88,y=1330,font=X))]
BPM=76; STEP=0.5; PAT=[0,2,1,2,0,1,2,1]; PLUCK_FROM=2.0; PAD=1.2
PROG=[[50,54,57],[47,50,54],[43,47,50],[45,49,52]]; BASS=[38,35,31,33]
TRAP=0; TRAP_FROM=0
