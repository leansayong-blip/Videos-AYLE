# Storytime mardi 29/12 16:00 : 7 $ de courses -> 10 000 $ (histoire vraie, Georgie, decembre 2015)
D="/home/claude/work/v107"; VO=0.3; END=26.5
X="/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
GRADE=("colorbalance=rs=0.04:gs=0.01:bs=-0.02:rh=0.05:gh=0.02:bh=-0.03,eq=contrast=1.05:saturation=0.98:brightness=0.01,vignette=PI/4.8,noise=alls=3:allf=t")
B=",eq=brightness=0.05:gamma=1.2"
T=[("b0",0,None,1.00,1.10,""),("b1",2.6,"fade",1.10,1.00,B),("b2",4.5,"fade",1.00,1.12,""),("b3",7.9,"fadeblack",1.00,1.12,B),
("b4",9.9,"fade",1.12,1.00,""),("b5",13.4,"fade",1.00,1.12,""),("b6",15.6,"fadewhite",1.00,1.14,""),("b7",18.5,"fade",1.12,1.00,""),
("b8",20.1,"fade",1.00,1.12,""),("b9",21.5,"fade",1.00,1.12,B)]
SCENES=[(n,n,z0,z1,(T[i+1][1]-t if i+1<len(T) else None),tr,(0 if tr is None else 0.3),ex,"c") for i,(n,t,tr,z0,z1,ex) in enumerate(T)]
COVER=("*7 *$ pour un inconnu.\nPuis *10 *000 *$.",2.4,dict(size=104,y=760,maxw=1000))
HOOKS=[("INSPIRÉ D'UNE HISTOIRE VRAIE",2.5,4.4,dict(size=46,y=560,stroke=5)),
("10 000 $",15.7,18.4,dict(size=150,y=700,stroke=10))]
CAPS=[(0.0,2.48,"Elle paie *7 *dollars de courses pour un *inconnu."),
(2.56,4.16,"Il a oublié son *portefeuille."),
(4.2,5.76,"Elle lui laisse juste son *prénom,"),
(5.84,7.6,"et un «~*Joyeux *Noël~»."),
(7.64,9.6,"Lui ne sait *rien d'autre d'elle."),
(9.68,11.5,"Sauf un nom imprimé sur son *t-shirt~:"),
(11.76,13.12,"celui de *son *travail."),
(13.16,15.36,"Quelques semaines plus tard, il la *retrouve."),
(15.4,17.76,"Et il donne *10 *000 *dollars, en son nom,"),
(17.84,19.76,"pour aider des *malades *du *cancer."),
(19.88,21.12,"*Sept *dollars."),
(21.2,23.92,"Toi, ton *petit *geste de la semaine, c'était quoi~?")]
FINS=[("Ton petit geste\nde la *semaine ?",24.4,None,dict(size=88,y=1000,font=X))]
BPM=70; STEP=0.5; PAT=[0,1,2,0,1,2,1,2]; PLUCK_FROM=0.2; PAD=1.0
PROG=[[57,60,64],[53,57,60],[60,64,67],[55,59,62]]; BASS=[33,29,36,31]
TRAP=0; TRAP_FROM=0
