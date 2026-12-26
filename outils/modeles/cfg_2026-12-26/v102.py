# Biblique dimanche 27/12 : Psaume 40:3 (psaume ; angle dimanche louange / nouveau depart, fin d'annee)
D="/home/claude/work/v102"; VO=0.3; END=37.9
X="/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
GRADE=("colorbalance=rs=0.04:gs=0.01:bs=-0.02:rh=0.04:gh=0.02,eq=contrast=1.06:saturation=0.9:brightness=0.0,vignette=PI/4.8,noise=alls=3:allf=t")
B=",eq=brightness=0.06:gamma=1.3"
T=[("b0","b0",0,None,1.00,1.12,",eq=brightness=0.08:gamma=1.45"),("b1","b1",3.0,"fade",1.10,1.00,B),("b2","b2",4.9,"fade",1.00,1.12,""),
("b3","b3",6.9,"fadeblack",1.00,1.14,B),("b4","b4",10.6,"fade",1.12,1.00,""),
("b5","b5",14.7,"fade",1.00,1.12,""),("b6","b6",17.4,"fade",1.00,1.14,""),
("b7","b7",19.4,"fadewhite",1.10,1.00,""),("b8","b8",21.6,"fade",1.00,1.12,B),
("b9","b9",24.2,"fade",1.00,1.14,""),("b10","b10",28.8,"fadewhite",1.00,1.12,""),
("b11","b11",32.4,"fade",1.10,1.00,"")]
SCENES=[(n,s,z0,z1,(T[i+1][2]-t if i+1<len(T) else None),tr,(0 if tr is None else 0.3),ex,"c") for i,(n,s,t,tr,z0,z1,ex) in enumerate(T)]
COVER=("Tu as fini l'année\nau *fond *du *trou ?",2.2,dict(size=100,y=640,maxw=1000))
HOOKS=[("PSAUME 40:3",6.9,14.3,dict(size=52,y=1580,stroke=5))]
CAPS=[(0.0,2.72,"Cette année, tu as fini *au *fond *du *trou."),
(2.76,4.4,"Et tu n'en parles *à *personne."),
(4.64,6.08,"*David aussi. Il écrit~:"),
(6.68,9.0,"«~Il m'a retiré de la *fosse *de *destruction,"),
(9.04,10.0,"du fond de la *boue~;"),
(10.37,12.4,"et il a dressé mes pieds *sur *le *roc.~»"),
(12.61,14.0,"Psaume~40, verset~3."),
(14.48,15.6,"Regarde *l'ordre."),
(15.84,16.8,"D'abord, il *crie."),
(17.2,19.04,"Ensuite, *Dieu *le *tire."),
(19.16,20.88,"Et seulement après, il *chante."),
(21.36,23.6,"Alors ce matin, ne fais pas *semblant de chanter."),
(24.0,24.4,"*Crie."),
(24.8,26.1,"Une phrase, *à *voix *haute~:"),
(26.48,28.08,"«~*Seigneur, *sors-moi *de *là.~»"),
(28.64,30.08,"La boue n'est pas *ton *adresse."),
(30.32,31.84,"C'est un endroit *d'où *l'on *sort."),
(32.24,35.2,"Toi, tu veux sortir de *quoi en *2027~?")]
FINS=[("Sortir de\n*quoi en 2027 ?",35.35,None,dict(size=88,y=1000,font=X))]
BPM=72; STEP=0.5; PAT=[0,1,2,1,0,2,1,2]; PLUCK_FROM=14.4; PAD=1.3
PROG=[[60,64,67],[57,60,64],[53,57,60],[55,59,62]]; BASS=[36,33,29,31]
TRAP=0; TRAP_FROM=0
