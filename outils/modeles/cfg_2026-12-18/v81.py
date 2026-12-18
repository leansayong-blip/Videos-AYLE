D="/home/claude/work/v81"; VO=0.3; END=38.6
X="/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
GRADE=("colorbalance=rs=0.05:gs=0.01:bs=-0.02:rh=0.05:gh=0.02,eq=contrast=1.05:saturation=0.95:brightness=0.01,vignette=PI/4.6,noise=alls=3:allf=t")
B=",eq=brightness=0.05:gamma=1.15"
S=[("a0",3.35,None,1.00,1.12,B),("a1",1.9,"fade",1.00,1.15,""),("a2",4.4,"fade",1.00,1.12,B),("a3",2.75,"fade",1.10,1.00,""),
("a4",2.7,"fade",1.12,1.00,B),("a5",2.15,"fadeblack",1.00,1.10,B),("a6",1.65,"fade",1.15,1.00,",eq=brightness=0.06:gamma=1.3"),("a7",1.4,"fade",1.00,1.06,""),
("a8",4.5,"fadeblack",1.00,1.12,""),("a9",3.25,"fade",1.10,1.00,""),("a10",1.2,"fade",1.00,1.10,""),("a11",2.95,"fadewhite",1.00,1.12,""),
("a12",None,"fade",1.00,1.12,"")]
SCENES=[(n,n,z0,z1,seg,tr,(0 if tr is None else 0.3),ex,"c") for n,seg,tr,z0,z1,ex in S]
COVER=("Repas de famille~:\nta *réplique\nest déjà *prête.",2.6,dict(size=98,y=860,maxw=1000))
HOOKS=[("PROVERBES 15:1",5.4,12.2,dict(size=52,y=1580,stroke=5))]
CAPS=[(0.0,1.44,"Au prochain *repas *de *famille,"),
(1.48,2.88,"il y aura *cette *personne."),
(3.12,4.72,"Et ta *réplique est déjà prête."),
(4.96,6.8,"Écoute *Proverbes~15, verset~1."),
(7.3,9.28,"« Une réponse *douce calme la fureur,"),
(9.44,11.68,"mais une parole *dure excite la colère. »"),
(12.21,13.36,"Ta phrase est *parfaite."),
(13.6,14.68,"Elle va faire *mal."),
(14.96,15.36,"Et *après~?"),
(16.03,16.92,"Le *silence."),
(17.12,18.24,"La *porte qui claque."),
(18.72,19.6,"*Un *an de plus."),
(20.16,22.16,"La *douceur, ce n'est pas tout accepter."),
(22.56,24.36,"C'est refuser de *mettre *le *feu."),
(24.64,26.48,"Alors ce soir, *écris cette phrase."),
(26.88,27.44,"*Relis-la."),
(27.84,28.72,"Puis *déchire-la."),
(29.04,30.96,"Et *prie une minute pour cette personne,"),
(31.0,31.8,"par son *prénom."),
(32.0,33.92,"Tu n'as pas besoin d'avoir le *dernier *mot."),
(34.0,35.5,"Tu peux faire le *premier *geste.")]
FINS=[("Ton premier *geste,\nce sera quoi ?",35.7,None,dict(size=84,y=1000,font=X))]
BPM=66; STEP=0.5; PAT=[0,2,1,2,0,1,2,1]; PLUCK_FROM=5.3; PAD=1.2
PROG=[[57,60,64],[53,57,60],[48,52,55],[55,59,62]]; BASS=[33,29,36,31]
TRAP=0; TRAP_FROM=0
