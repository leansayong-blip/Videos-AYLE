D="/home/claude/work/v84"; VO=0.3; END=39.6
X="/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
GRADE=("colorbalance=rs=0.05:gs=0.01:bs=-0.03:rh=0.05:gh=0.02:bh=-0.02,eq=contrast=1.06:saturation=0.97:brightness=0.01,vignette=PI/4.8,noise=alls=3:allf=t")
B=",eq=brightness=0.04:gamma=1.15"
T=[("b0",0,None,1.00,1.10,B),("b8",1.35,"fade",1.00,1.10,""),("b1",3.1,"fade",1.10,1.00,""),("b2",6.35,"fade",1.00,1.10,""),("b3",8.2,"fade",1.00,1.12,""),("b4",9.45,"fade",1.12,1.00,B),
("b5",11.35,"fade",1.00,1.14,B),("b6",13.35,"fade",1.10,1.00,B),("b7",16.15,"fade",1.40,1.24,""),("b9",19.75,"fadewhite",1.00,1.12,""),
("b10",21.35,"fade",1.00,1.14,""),("b11",24.0,"fade",1.00,1.12,""),("b12",26.6,"fade",1.00,1.12,""),("b13",28.95,"fadewhite",1.00,1.10,""),("b14",32.85,"fadeblack",1.00,1.14,B)]
S=[(n,(T[i+1][1]-t if i+1<len(T) else None),tr,z0,z1,ex) for i,(n,t,tr,z0,z1,ex) in enumerate(T)]
SCENES=[(n,n,z0,z1,seg,tr,(0 if tr is None else 0.3),ex,"c") for n,seg,tr,z0,z1,ex in S]
COVER=("«~Enlevez\n*des *jouets.~»",1.35,dict(size=118,y=900,maxw=1000))
HOOKS=[("INSPIRÉ D'UNE HISTOIRE VRAIE",3.0,6.2,dict(size=46,y=560,stroke=5)),
("100~$",8.2,9.4,dict(size=110,y=620,stroke=8)),
("IL MANQUE ~200~$",9.5,11.3,dict(size=76,y=620,stroke=7))]
CAPS=[(1.16,2.3,"Je ne peux pas *tout *payer. »"),
(2.97,4.2,"Une semaine avant *Noël,"),
(4.3,5.7,"une mère est *bloquée à la caisse."),
(6.13,7.6,"Elle élève *seule ses deux garçons."),
(7.98,8.9,"Elle a *cent *dollars."),
(9.25,10.6,"Il en manque presque *deux *cents."),
(11.15,11.78,"Derrière elle,"),
(12.07,12.75,"une *inconnue."),
(13.17,15.45,"Dans la file, elles avaient juste parlé de *vélos."),
(15.97,17.3,"L'inconnue regarde le vendeur."),
(17.86,19.1,"« Ne remettez *rien en rayon. »"),
(19.55,20.7,"Et elle paie *tout *le *reste."),
(21.15,22.35,"La mère veut connaître son *nom."),
(22.76,23.35,"Elle *refuse."),
(23.8,24.65,"Une photo, au moins~?"),
(25.1,25.95,"Elle refuse *encore."),
(26.38,26.95,"Sa raison~?"),
(27.3,28.3,"« Je ne suis pas *maquillée. »"),
(28.7,29.98,"Elle voulait *une *seule *chose~:"),
(30.35,32.3,"que ces deux garçons aient *un *beau *Noël."),
(32.68,33.95,"On ne sait toujours pas *qui *elle *est."),
(34.37,36.45,"Et c'est peut-être ça, le plus beau *cadeau.")]
FINS=[("Un inconnu t'a\n*déjà *aidé~? Raconte.",36.7,None,dict(size=80,y=1000,font=X))]
BPM=72; STEP=0.5; PAT=[0,2,1,2,0,2,1,2]; PLUCK_FROM=0.2; PAD=0.9
PROG=[[60,64,67],[57,60,64],[53,57,60],[55,59,62]]; BASS=[36,33,29,31]
TRAP=0; TRAP_FROM=0
