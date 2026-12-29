# Biblique mercredi 30/12 : Esaie 41:10 (prophete ; angle mercredi ne pas lacher + veille du 31/12 ; ton consolation)
D="/home/claude/work/v108"; VO=0.3; END=35.6
X="/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
GRADE=("colorbalance=rs=0.04:gs=0.02:bs=-0.02:rh=0.05:gh=0.02,eq=contrast=1.05:saturation=0.9:brightness=0.0,vignette=PI/4.8,noise=alls=3:allf=t")
B=",eq=brightness=0.06:gamma=1.3"
T=[("b0",0,None,1.00,1.12,",eq=brightness=0.04:gamma=1.15"),("b1",2.8,"fade",1.10,1.00,B),("b2",4.6,"fade",1.00,1.12,B),
("b3",5.94,"fadeblack",1.00,1.14,B),("b4",8.0,"fade",1.12,1.00,""),("b5",11.7,"fadewhite",1.00,1.12,""),("b6",14.4,"fade",1.00,1.14,""),
("b7",18.0,"fade",1.10,1.00,""),("b8",21.7,"fadeblack",1.00,1.12,B),("b9",25.3,"fade",1.12,1.00,B),
("b10",28.5,"fadewhite",1.00,1.12,""),("b11",30.6,"fade",1.00,1.12,B)]
SCENES=[(n,n,z0,z1,(T[i+1][1]-t if i+1<len(T) else None),tr,(0 if tr is None else 0.3),ex,"c") for i,(n,t,tr,z0,z1,ex) in enumerate(T)]
COVER=("Tu as *peur\nde *2027~?",2.8,dict(size=110,y=640,maxw=1000))
HOOKS=[("ÉSAÏE 41:10",11.0,18.0,dict(size=52,y=1580,stroke=5))]
CAPS=[(0.0,2.48,"Tu fais semblant d'être *prêt pour *2027."),
(2.56,4.32,"En vrai, tu as *peur."),
(4.36,5.6,"Peur des *factures."),
(5.64,7.68,"Peur de revivre *la *même *année."),
(7.76,9.04,"Écoute ce que *Dieu dit,"),
(9.08,10.72,"dans Ésaïe~41, verset~10~:"),
(11.44,13.6,"«~Ne crains *rien, car je suis *avec *toi~;"),
(14.08,15.92,"ne promène pas des regards *inquiets,"),
(16.0,17.7,"car je suis *ton *Dieu.~»"),
(17.73,19.52,"Il ne promet pas une année *facile."),
(19.6,21.36,"Il promet *sa *présence."),
(21.4,23.44,"Alors ce soir, prends *un *papier."),
(23.48,24.96,"Écris ce qui te fait *peur."),
(25.04,26.48,"Et juste en dessous, écris~:"),
(26.88,28.16,"«~*Il *est *avec *moi.~»"),
(28.24,30.32,"Tu n'entres pas *seul dans cette année."),
(30.36,32.56,"Toi, qu'est-ce que tu écris sur *ce *papier~?")]
FINS=[("Tu écris\n*quoi ?",32.7,None,dict(size=92,y=1000,font=X))]
BPM=72; STEP=0.5; PAT=[0,1,2,1,0,2,1,2]; PLUCK_FROM=11.4; PAD=1.3
PROG=[[65,69,72],[62,65,69],[58,62,65],[60,64,67]]; BASS=[41,38,34,36]
TRAP=0; TRAP_FROM=0
