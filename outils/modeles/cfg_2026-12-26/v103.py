# Motivation dimanche 27/12 16:00 : une seule resolution (rotation : apres v89 Motivation, v92 Humour, v96 Storytime)
D="/home/claude/work/v103"; VO=0.3; END=23.7
X="/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
GRADE=("colorbalance=rs=0.02:bs=0.01,eq=contrast=1.08:saturation=0.95,vignette=PI/5")
B=",eq=brightness=0.06:gamma=1.3"
T=[("m0","m0",0,None,1.00,1.10,""),("m1","m1",2.0,"fade",1.10,1.00,""),("m2","m2",4.1,"fadeblack",1.00,1.12,B),
("m3","m3",7.3,"fade",1.00,1.14,""),("m4","m4",9.8,"fade",1.12,1.00,""),("m5","m5",12.2,"fade",1.00,1.10,""),
("m6","m6",13.6,"fade",1.00,1.12,""),("m7","m7",16.3,"fade",1.10,1.00,""),("m8","m8",19.7,"fadewhite",1.00,1.12,"")]
SCENES=[(n,s,z0,z1,(T[i+1][2]-t if i+1<len(T) else None),tr,(0 if tr is None else 0.3),ex,"c") for i,(n,s,t,tr,z0,z1,ex) in enumerate(T)]
COVER=("Ta liste de\n*10 *résolutions ?",1.9,dict(size=104,y=760,maxw=1000))
HOOKS=[]
CAPS=[(0.0,1.28,"Ta liste de *dix *résolutions~?"),
(1.79,3.52,"Dans trois semaines, elle sera *morte."),
(3.92,4.96,"Pas parce que tu es *faible."),
(5.28,6.64,"Parce que dix, *c'est *trop."),
(7.12,8.52,"Garde *une *seule chose."),
(8.72,9.32,"*Une."),
(9.6,11.52,"Ce soir, *écris-la sur un papier"),
(11.6,12.88,"et colle-le sur ton *miroir."),
(13.36,15.68,"Chaque matin, tu la verras *avant *ton *téléphone."),
(16.08,18.88,"Une promesse *tenue vaut mieux que *dix *promesses *rêvées."),
(19.52,21.36,"C'est quoi, *ta *seule *résolution~?")]
FINS=[("*Une seule.\nLaquelle ?",21.5,None,dict(size=92,y=900,font=X))]
BPM=82; STEP=0.5; PAT=[0,2,1,2,0,1,2,1]; PLUCK_FROM=0.2; PAD=1.0
PROG=[[57,60,64],[53,57,60],[48,52,55],[55,59,62]]; BASS=[33,29,36,31]
TRAP=0.06; TRAP_FROM=7.0
