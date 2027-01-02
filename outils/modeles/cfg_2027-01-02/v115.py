# Motivation dimanche 03/01/2027 16:00 : « Tu attends lundi ? » (rotation : Motivation apres v107 Storytime)
D="/home/claude/work/v115"; VO=0.3; END=14.6
X="/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
GRADE=("colorbalance=rs=0.02:gs=0.0:bs=0.03:rh=0.04,eq=contrast=1.08:saturation=0.92,vignette=PI/4.6,noise=alls=3:allf=t")
T=[("m0",0,None,1.00,1.12,",eq=brightness=0.03"),("m1",2.1,"fadeblack",1.10,1.00,""),("m2",3.75,"fade",1.00,1.12,""),
("m3",5.6,"fade",1.12,1.00,",eq=brightness=0.03"),("m4",8.85,"fade",1.00,1.14,""),("m5",10.8,"fade",1.10,1.00,"")]
SCENES=[(n,n,z0,z1,(T[i+1][1]-t if i+1<len(T) else None),tr,(0 if tr is None else 0.3),ex,"c") for i,(n,t,tr,z0,z1,ex) in enumerate(T)]
COVER=("Tu attends\n*lundi ?",1.7,dict(size=120,y=700,maxw=1000))
HOOKS=[("DANS 8 H",2.35,3.6,dict(size=150,y=760,stroke=8)),("10 MIN",9.0,10.5,dict(size=170,y=760,stroke=8))]
CAPS=[(0.0,1.6,"Tu attends *lundi pour commencer~?"),
(1.84,3.12,"Lundi, c'est dans *huit *heures."),
(3.52,4.96,"Et lundi, tu attendras *février."),
(5.36,6.56,"Alors fais-le *maintenant."),
(6.96,8.24,"Pas une semaine *parfaite."),
(8.64,9.36,"*Dix *minutes."),
(9.52,10.08,"*Aujourd'hui."),
(10.56,11.92,"Tu commences *quoi, ce soir~?")]
FINS=[("Tu commences\n*quoi ?",12.1,None,dict(size=92,y=1000,font=X))]
BPM=84; STEP=0.5; PAT=[0,2,1,2,0,1,2,1]; PLUCK_FROM=2.0; PAD=0.9
PROG=[[57,60,64],[53,57,60],[55,59,62],[52,55,59]]; BASS=[33,29,31,28]
TRAP=0.055; TRAP_FROM=5.3
