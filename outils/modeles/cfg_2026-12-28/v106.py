# Biblique mardi 29/12 : Proverbes 24:16 (sagesse ; angle mardi perseverer, fin d'annee ; ton defiant puis releve)
D="/home/claude/work/v106"; VO=0.3; END=37.7
X="/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
GRADE=("colorbalance=rs=0.03:gs=0.01:bs=-0.01:rh=0.04:gh=0.02,eq=contrast=1.06:saturation=0.92:brightness=0.0,vignette=PI/4.8,noise=alls=3:allf=t")
B=",eq=brightness=0.06:gamma=1.3"
T=[("b0",0,None,1.00,1.12,",eq=brightness=0.05:gamma=1.2"),("b1",2.2,"fade",1.10,1.00,B),("b2",4.2,"fade",1.00,1.12,B),
("b3",6.5,"fadeblack",1.00,1.14,B),("b4",9.0,"fade",1.12,1.00,""),("b5",11.6,"fade",1.00,1.12,""),("b6",13.3,"fadewhite",1.00,1.14,""),
("b7",15.5,"fade",1.10,1.00,""),("b8",18.1,"fade",1.00,1.12,""),("b9",21.0,"fade",1.00,1.12,B),
("b10",23.8,"fade",1.12,1.00,""),("b11",27.4,"fade",1.00,1.12,""),("b12",30.3,"fadewhite",1.00,1.12,"")]
SCENES=[(n,n,z0,z1,(T[i+1][1]-t if i+1<len(T) else None),tr,(0 if tr is None else 0.3),ex,"c") for i,(n,t,tr,z0,z1,ex) in enumerate(T)]
COVER=("Tu es tombé\n*combien *de *fois\ncette année ?",2.2,dict(size=100,y=620,maxw=1000))
HOOKS=[("PROVERBES 24:16",9.0,15.3,dict(size=52,y=1580,stroke=5))]
CAPS=[(0.0,1.52,"Cette année, tu es *tombé."),
(1.92,3.6,"Pas une fois. *Plusieurs."),
(3.92,5.92,"Et tu as fini par *arrêter *de *compter."),
(6.24,8.32,"La Parole, elle, a *déjà *compté."),
(8.8,10.48,"Proverbes~24, verset~16~:"),
(11.04,12.96,"«~Car *sept *fois le juste tombe,"),
(13.0,14.3,"et il *se *relève.~»"),
(14.45,14.95,"Lis bien."),
(15.28,17.52,"Le juste, ce n'est pas celui qui ne tombe *jamais."),
(17.92,19.6,"C'est celui qui *se *relève."),
(19.76,20.6,"*Encore."),
(20.8,23.4,"Alors ce matin, ne fais pas le *bilan de tes chutes."),
(23.6,25.65,"Reprends *une *seule chose que tu avais lâchée."),
(25.92,26.55,"Une seule."),
(26.8,27.85,"*Avant *ce *soir."),
(28.0,29.8,"Ta chute n'est pas *la *fin de la phrase."),
(30.08,31.1,"Le verset *continue."),
(31.44,34.32,"Toi, tu te relèves de *quoi avant *2027~?")]
FINS=[("Tu te relèves\nde *quoi ?",34.7,None,dict(size=92,y=1000,font=X))]
BPM=68; STEP=0.5; PAT=[0,2,1,2,0,1,2,1]; PLUCK_FROM=11.3; PAD=1.25
PROG=[[62,66,69],[59,62,66],[55,59,62],[57,61,64]]; BASS=[38,35,31,33]
TRAP=0; TRAP_FROM=0
