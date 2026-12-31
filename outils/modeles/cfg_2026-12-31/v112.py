# Concept japonais vendredi 01/01/2027 16:00 : shoganai (ce qu'on n'a pas pu changer en 2026)
D="/home/claude/work/v112"; VO=0.3; END=21.3
X="/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
GRADE=("colorbalance=rs=0.0:gs=0.01:bs=0.02:rh=0.02,eq=contrast=1.06:saturation=0.85:brightness=0.01,vignette=PI/4.8,noise=alls=3:allf=t")
T=[("w0",0,None,1.00,1.10,",eq=brightness=0.04"),("w1",1.7,"fade",1.10,1.00,""),("w2",3.6,"fade",1.00,1.12,""),
("w3",6.1,"fade",1.00,1.12,""),("w4",7.3,"fade",1.10,1.00,""),("w5",10.7,"fade",1.00,1.12,""),("w6",13.0,"fade",1.00,1.12,",eq=brightness=0.03")]
SCENES=[(n,n,z0,z1,(T[i+1][1]-t if i+1<len(T) else None),tr,(0 if tr is None else 0.3),ex,"c") for i,(n,t,tr,z0,z1,ex) in enumerate(T)]
COVER=("Tu n'as pas pu\nle *changer ?",1.7,dict(size=110,y=720,maxw=1000))
HOOKS=[("CONCEPT JAPONAIS · SHOGANAI",3.3,17.3,dict(size=46,y=1580,stroke=5))]
CAPS=[(0.0,1.92,"Tu repasses encore ce que tu n'as pas pu *changer"),
(1.96,2.72,"en *2026~?"),
(3.33,4.32,"Au *Japon, on dit~:"),
(4.83,5.44,"*SHOGANAI."),
(5.92,6.56,"«~On *n'y *peut *rien.~»"),
(7.04,8.08,"Ce n'est pas *baisser *les *bras."),
(8.48,10.4,"C'est *lâcher ce qui ne dépend pas de toi,"),
(10.48,12.24,"pour garder tes *forces pour ce qui en dépend."),
(12.8,15.24,"Ce soir, écris une chose que tu *lâches."),
(15.44,16.88,"Et une que tu prends *en *main."),
(17.36,18.8,"Toi, tu lâches *quoi~?")]
FINS=[("Tu lâches\n*quoi ?",19.1,None,dict(size=92,y=1240,font=X))]
BPM=62; STEP=0.5; PAT=[0,2,1,2,0,1,2,1]; PLUCK_FROM=3.3; PAD=1.15
PROG=[[57,60,64],[53,57,60],[48,52,55],[55,59,62]]; BASS=[45,41,36,43]
TRAP=0; TRAP_FROM=0
