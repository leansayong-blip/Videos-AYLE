# Biblique vendredi 01/01/2027 05:00 : Philippiens 1:6 (epitre ; angle vendredi finir ce qui est commence + 1er janvier ; ton esperance/promesse)
D="/home/claude/work/v111"; VO=0.3; END=40.8
X="/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
GRADE=("colorbalance=rs=0.03:gs=0.01:bs=-0.02:rh=0.05:gh=0.02,eq=contrast=1.05:saturation=0.95:brightness=0.01,vignette=PI/4.8,noise=alls=3:allf=t")
B=",eq=brightness=0.05:gamma=1.25"
T=[("b0",0,None,1.00,1.12,",eq=brightness=0.04"),("b1",3.9,"fade",1.10,1.00,""),("b2",5.7,"fade",1.00,1.12,B),
("b3",9.2,"fadeblack",1.00,1.14,""),("b4",11.5,"fade",1.12,1.00,""),("b5",14.4,"fadewhite",1.00,1.12,""),
("b6",18.9,"fade",1.10,1.00,""),("b7",21.7,"fade",1.00,1.12,""),("b8",23.5,"fade",1.00,1.12,""),
("b9",27.3,"fade",1.12,1.00,""),("b10",31.4,"fade",1.00,1.12,""),("b11",36.1,"fadewhite",1.00,1.12,"")]
SCENES=[(n,n,z0,z1,(T[i+1][1]-t if i+1<len(T) else None),tr,(0 if tr is None else 0.3),ex,"c") for i,(n,t,tr,z0,z1,ex) in enumerate(T)]
COVER=("Tu ressors la\n*même *liste ?",1.5,dict(size=108,y=640,maxw=1000))
HOOKS=[("PHILIPPIENS 1:6",11.5,18.9,dict(size=52,y=1580,stroke=5))]
CAPS=[(0.0,0.88,"*Premier *janvier."),
(1.52,3.2,"Tu ressors la *liste de l'an dernier."),
(3.68,5.2,"Celles que tu n'as *jamais *finies."),
(5.52,6.4,"Et au fond,"),
(6.44,8.32,"tu as *peur de lâcher, *encore."),
(9.04,10.88,"Écoute ce que Paul écrit depuis sa *prison."),
(11.28,13.36,"Philippiens~1, verset~6~:"),
(14.2,16.88,"«~Celui qui a *commencé en vous cette bonne œuvre..."),
(16.96,18.67,"la rendra *parfaite.~»"),
(18.69,19.44,"Tu as entendu~?"),
(19.68,21.12,"Ce n'est pas *toi qui as commencé."),
(21.52,22.8,"Et tu ne finis *pas *seul."),
(23.36,25.12,"Alors aujourd'hui, pas de grande liste."),
(25.44,26.72,"*Une *seule chose à reprendre."),
(27.12,28.96,"Et un *merci, à voix haute,"),
(29.04,30.8,"pour ce qu'il a *déjà commencé en toi."),
(31.28,32.88,"Tu n'es pas un *brouillon abandonné."),
(33.2,35.44,"Tu es un *chantier qu'il a promis de *finir."),
(36.0,38.08,"Qu'est-ce qu'il a commencé en *toi, cette année~?")]
FINS=[("Il a commencé\n*quoi en toi ?",38.5,None,dict(size=90,y=1000,font=X))]
BPM=70; STEP=0.5; PAT=[0,1,2,1,0,2,1,2]; PLUCK_FROM=14.4; PAD=1.2
PROG=[[55,59,62],[52,55,59],[48,52,55],[50,54,57]]; BASS=[43,40,36,38]
TRAP=0; TRAP_FROM=0
