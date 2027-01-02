# Biblique dimanche 03/01/2027 05:00 : Psaume 118:24 (psaume ; angle dimanche louange / nouveau depart ; ton emouvant)
D="/home/claude/work/v114"; VO=0.3; END=33.6
X="/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
GRADE=("colorbalance=rs=0.04:gs=0.02:bs=-0.02:rh=0.05:gh=0.02,eq=contrast=1.05:saturation=0.95:brightness=0.01,vignette=PI/4.8,noise=alls=3:allf=t")
B=",eq=brightness=0.05:gamma=1.2"
T=[("b0",0,None,1.00,1.12,",eq=brightness=0.04"),("b1",1.9,"fade",1.10,1.00,""),("b2",3.8,"fade",1.00,1.12,""),
("b3",6.8,"fadeblack",1.00,1.14,""),("b4",8.75,"fade",1.12,1.00,""),("b5",11.0,"fadewhite",1.00,1.12,B),
("b6",13.4,"fade",1.10,1.00,""),("b7",16.7,"fade",1.00,1.12,B),("b8",20.2,"fade",1.12,1.00,""),
("b9",22.3,"fade",1.00,1.12,""),("b10",25.9,"fadewhite",1.00,1.12,""),("b11",29.2,"fade",1.10,1.00,"")]
SCENES=[(n,n,z0,z1,(T[i+1][1]-t if i+1<len(T) else None),tr,(0 if tr is None else 0.3),ex,"c") for i,(n,t,tr,z0,z1,ex) in enumerate(T)]
COVER=("Premier dimanche,\n*déjà *fatigué ?",1.6,dict(size=104,y=660,maxw=1000))
HOOKS=[("PSAUME 118:24",8.8,16.6,dict(size=52,y=1580,stroke=5))]
CAPS=[(0.0,1.28,"*Premier *dimanche de l'année."),
(1.68,3.12,"Et tu es déjà *fatigué."),
(3.6,6.0,"Tu attends que la vie aille *mieux pour dire *merci à Dieu."),
(6.56,8.08,"Le psalmiste fait *l'inverse."),
(8.56,10.16,"Psaume~118, verset~24~:"),
(10.88,12.8,"«~C'est ici la *journée que l'Éternel a *faite~:"),
(13.25,15.92,"qu'elle soit pour nous un sujet d'*allégresse et de *joie~!~»"),
(16.59,17.04,"*Pas *demain."),
(17.44,18.68,"Pas quand tout ira bien."),
(18.96,19.8,"*Aujourd'hui."),
(20.08,22.0,"Ce matin, avant ton *téléphone,"),
(22.12,24.0,"dis *trois *mercis à voix haute."),
(24.08,25.56,"*Trois. Même petits."),
(25.84,27.6,"Ce jour ne vient pas de tes *problèmes."),
(27.68,28.96,"Il vient *de *Lui."),
(29.04,30.88,"Tu dis merci pour *quoi, ce matin~?")]
FINS=[("Merci pour\n*quoi ?",31.1,None,dict(size=92,y=1000,font=X))]
BPM=72; STEP=0.5; PAT=[0,1,2,1,0,2,1,2]; PLUCK_FROM=10.9; PAD=1.2
PROG=[[62,66,69],[59,62,66],[55,59,62],[57,61,64]]; BASS=[38,35,31,33]
TRAP=0; TRAP_FROM=0
