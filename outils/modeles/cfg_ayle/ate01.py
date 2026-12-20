# Ayle t'encourage - episode 1 (Paris, manteau camel) - voix Bass 8,96 s
D="/home/claude/ate1"; VO=0.3; END=11.0
X="/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
GRADE=("colorbalance=rs=0.03:gs=0.0:bs=-0.03:rh=0.03:bh=-0.02,eq=contrast=1.06:saturation=0.95,vignette=PI/4.6")
T=[("kl","kling",0,None,1.0,1.0,""),
   ("m","mains",3.25,"fade",1.00,1.12,",eq=gamma=1.15"),
   ("f","face",5.15,"fade",1.06,1.16,""),
   ("c","chemin",6.6,"fade",1.00,1.12,""),
   ("p","profil",8.0,"fadewhite",1.04,1.14,"")]
SCENES=[(n,s,z0,z1,(T[i+1][2]-t if i+1<len(T) else None),tr,(0 if tr is None else 0.3),ex,"c") for i,(n,s,t,tr,z0,z1,ex) in enumerate(T)]
COVER=("Ce que tu dois\nentendre *ce *soir.",1.0,dict(size=78,y=640,maxw=980))
HOOKS=[("AYLE T'ENCOURAGE",0.0,3.0,dict(size=50,y=330,stroke=6))]
CAPS=[(0.0,0.75,"*Écoute-moi bien."),
(0.9,1.8,"*Peur..."),
(1.82,3.15,"je te dis de *partir."),
(3.3,3.98,"Ce *poids,"),
(3.98,4.95,"tu le *poses ici."),
(5.3,6.05,"Cette *semaine,"),
(6.1,7.25,"tu marches *libre.")]
FINS=[("AYLE\n*T'ENCOURAGE",7.4,None,dict(size=104,y=900,font=X))]
BPM=66; STEP=0.5; PAT=[0,2,1,2,0,1,2,1]; PLUCK_FROM=1.2; PAD=1.3
PROG=[[57,60,64],[53,57,60],[48,52,55],[55,59,62]]; BASS=[33,29,36,31]
TRAP=0; TRAP_FROM=0
