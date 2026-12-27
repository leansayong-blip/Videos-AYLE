# Humour lundi 28/12 16:00 : moi le 24 vs moi le 28 (rotation : apres v89 Motivation, v92 Humour, v96 Storytime, v103 Motivation)
D="/home/claude/work/v105"; VO=0.3; END=16.4
X="/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
GRADE=("colorbalance=rs=0.03:bs=-0.01,eq=contrast=1.06:saturation=1.02,vignette=PI/5")
B=",eq=brightness=0.06:gamma=1.25"
T=[("h0","h0",0,None,1.00,1.10,B),("h1","h1",2.3,"fade",1.10,1.00,""),("h2","h2",4.8,"fadeblack",1.00,1.12,B),
("h3","h3",7.7,"fade",1.00,1.12,""),("h4","h4",9.9,"fade",1.12,1.00,""),("h5","h5",12.8,"fade",1.00,1.10,"")]
SCENES=[(n,s,z0,z1,(T[i+1][2]-t if i+1<len(T) else None),tr,(0 if tr is None else 0.3),ex,"c") for i,(n,s,t,tr,z0,z1,ex) in enumerate(T)]
COVER=("Moi le *24\nvs moi le *28",2.0,dict(size=110,y=760,maxw=1000))
HOOKS=[("LE 24 DÉCEMBRE",2.1,4.7,dict(size=58,y=600,stroke=6)),("LE 28",4.8,12.7,dict(size=70,y=600,stroke=6))]
CAPS=[(0.0,1.68,"Moi, le *24 *décembre :"),
(2.08,4.0,"«~Après les fêtes, je me remets *au~sport.~»"),
(4.53,5.52,"Moi, le *28 :"),
(6.05,7.36,"toujours en *pyjama,"),
(7.4,9.6,"la boîte de *chocolats sur le ventre..."),
(9.64,11.52,"et je ne sais *même~plus quel jour on est."),
(11.56,12.59,"On est *lundi~?"),
(12.61,14.0,"*Tague celle qui est *pareille.")]
FINS=[("On est\n*quel *jour~?",14.3,None,dict(size=96,y=900,font=X))]
BPM=76; STEP=0.5; PAT=[0,1,2,1,2,1,0,2]; PLUCK_FROM=0.2; PAD=1.0
PROG=[[53,57,60],[57,60,64],[50,53,57],[46,50,53]]; BASS=[29,33,26,22]
TRAP=0.05; TRAP_FROM=2.3
