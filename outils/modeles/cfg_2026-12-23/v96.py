D="/home/claude/work/v96"; VO=0.3; END=42.5
X="/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
GRADE=("colorbalance=rs=0.04:gs=0.01:bs=-0.02:rh=0.05:gh=0.02:bh=-0.03,eq=contrast=1.05:saturation=0.98:brightness=0.01,vignette=PI/4.8,noise=alls=3:allf=t")
B=",eq=brightness=0.05:gamma=1.2"
T=[("b0",0,None,1.00,1.10,B),("b1",2.85,"fade",1.10,1.00,B),("b2",4.35,"fade",1.00,1.12,""),("b3",7.55,"fade",1.00,1.10,B),("b4",9.0,"fade",1.12,1.00,""),
("b5",11.8,"fade",1.00,1.12,B),("b6",14.75,"fade",1.00,1.14,""),("b7",16.9,"fadeblack",1.00,1.10,B),("b8",19.15,"fade",1.00,1.12,B),("b9",20.9,"fade",1.00,1.12,""),
("b10",23.2,"fade",1.00,1.10,""),("b11",25.5,"fadewhite",1.00,1.12,B),("b12",27.85,"fade",1.00,1.12,""),("b13",30.15,"fade",1.12,1.00,""),("b14",32.3,"fade",1.00,1.12,""),("b15",34.9,"fadeblack",1.00,1.16,"")]
S=[(n,(T[i+1][1]-t if i+1<len(T) else None),tr,z0,z1,ex) for i,(n,t,tr,z0,z1,ex) in enumerate(T)]
SCENES=[(n,n,z0,z1,seg,tr,(0 if tr is None else 0.3),ex,"c") for n,seg,tr,z0,z1,ex in S]
COVER=("Perdue le soir\nde *Noël.",2.3,dict(size=112,y=900,maxw=1000))
HOOKS=[("INSPIRÉ D'UNE HISTOIRE VRAIE",2.9,4.3,dict(size=46,y=560,stroke=5)),
("1989 · PHOENIX",4.4,7.5,dict(size=92,y=620,stroke=8))]
CAPS=[(2.56,3.52,"Et c'est ce qui l'a *sauvée."),
(5.70,7.12,"Elle vient d'arriver à *Phoenix."),
(7.28,8.32,"Elle ne connaît *personne."),
(8.72,10.00,"Le *24 *décembre,"),
(10.04,11.12,"elle va *seule au cinéma."),
(11.52,13.12,"Au retour, la *nuit,"),
(13.20,14.40,"elle tourne *en *rond."),
(14.48,16.56,"Autour d'elle, le *désert."),
(16.60,17.44,"Elle s'arrête."),
(17.68,18.64,"Et elle *pleure."),
(18.88,20.56,"Une voiture s'arrête *derrière *elle."),
(20.64,21.32,"Un *couple."),
(21.52,22.60,"«~On te ramène *chez *toi.~»"),
(22.90,24.16,"La femme monte avec elle,"),
(24.20,25.20,"le mari *suit."),
(25.24,27.40,"Le lendemain midi, on *frappe à sa porte."),
(27.60,28.40,"C'est *eux."),
(28.44,29.84,"Avec un *panier *plein."),
(29.88,32.00,"Ils lui ont apporté leur *repas *de *Noël."),
(32.04,33.60,"Près de *quarante *ans plus tard,"),
(33.68,34.56,"chaque *Noël,"),
(34.60,36.80,"c'est *elle qui cherche ceux qui sont *seuls."),
(36.88,39.60,"Et toi, tu connais quelqu'un qui sera *seul ce Noël~?")]
FINS=[("Envoie-lui un\nmessage. *Ce *soir.",39.8,None,dict(size=84,y=1000,font=X))]
BPM=66; STEP=0.5; PAT=[0,1,2,1,0,1,2,1]; PLUCK_FROM=0.2; PAD=1.0
PROG=[[65,69,72],[60,64,67],[62,65,69],[58,62,65]]; BASS=[41,36,38,34]
TRAP=0; TRAP_FROM=0
