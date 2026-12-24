# Concept japonais vendredi 25/12 16:00 : wabi-sabi (Noel imparfait)
D="/home/claude/work/v98"; VO=0.3; END=19.9
X="/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
GRADE=("colorbalance=rs=0.02:gs=0.01:bs=-0.01:rh=0.03,eq=contrast=1.06:saturation=0.85:brightness=0.01,vignette=PI/4.8,noise=alls=3:allf=t")
T=[("w0","w0",0,None,1.00,1.10,",eq=brightness=0.04"),("w1","w1",2.6,"fade",1.10,1.00,""),("w2","w2",5.5,"fade",1.00,1.12,""),
("w3","w3",7.4,"fade",1.00,1.12,",eq=brightness=0.04"),("w4","w4",8.4,"fade",1.10,1.00,""),("w5","w5",9.9,"fade",1.00,1.12,""),
("w6","w6",12.6,"fade",1.10,1.00,""),("w7","w7",15.0,"fade",1.00,1.12,",eq=brightness=0.03")]
SCENES=[(n,s,z0,z1,(T[i+1][2]-t if i+1<len(T) else None),tr,(0 if tr is None else 0.3),ex,"c") for i,(n,s,t,tr,z0,z1,ex) in enumerate(T)]
COVER=("Ton Noël n'est\npas *parfait ?",1.75,dict(size=110,y=720,maxw=1000))
HOOKS=[("CONCEPT JAPONAIS · WABI-SABI",2.6,15.0,dict(size=46,y=1580,stroke=5))]
CAPS=[(1.52,2.0,"*Tant *mieux."),(2.32,3.52,"Au *Japon, ça porte un nom~:"),(4.0,4.8,"*WABI-SABI."),
(5.28,7.12,"La *beauté de ce qui est *imparfait,"),(7.24,8.08,"*usé..."),(8.2,9.12,"et qui *ne *dure *pas."),
(9.68,12.16,"Ce soir, prends un objet *abîmé que tu *aimes."),(12.4,13.32,"*Regarde-le."),(13.6,14.32,"Et *garde-le."),
(14.8,17.44,"Et toi, qu'est-ce que tu *gardes malgré ses *défauts~?")]
FINS=[("Tu gardes\n*quoi ?",17.55,None,dict(size=88,y=1240,font=X))]
BPM=66; STEP=0.5; PAT=[0,1,2,1,0,2,1,2]; PLUCK_FROM=1.5; PAD=1.15
PROG=[[52,55,59],[48,52,55],[43,47,50],[50,54,57]]; BASS=[40,36,31,38]
TRAP=0; TRAP_FROM=0
