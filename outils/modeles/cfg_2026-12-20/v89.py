D="/home/claude/work/v89"; VO=0.3; END=31.2
X="/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
GRADE=("colorbalance=rs=0.0:gs=0.0:bs=0.05:rh=0.05:gh=0.01,eq=contrast=1.08:saturation=0.98:brightness=0.0,vignette=PI/4.6,noise=alls=3:allf=t")
B=",eq=brightness=0.06:gamma=1.3"
T=[("m0","QHq9forfB6Q",0,None,1.00,1.12,""),("m1","OXMeO_-o8hE",2.5,"fade",1.00,1.12,B),("m2","BzlGkD6xdOo",4.85,"fade",1.12,1.00,B),
("m3","q5QXU-97_i0",6.6,"fade",1.00,1.12,B),("m4","yisJA9Ak1m8",9.7,"fade",1.10,1.00,""),("m5","7PJtvJozeFU",12.6,"fadewhite",1.00,1.12,""),
("m6","u0WS3gfzuuA",14.1,"fade",1.00,1.10,B),("m7","5tFecWjpnMU",16.1,"fade",1.00,1.14,""),("m8","ahoVacMUrj8",18.05,"fade",1.10,1.00,""),
("m9","9L5gsfI1_mY",19.7,"fadewhite",1.00,1.14,""),("m10","fCn8kVY2FLQ",21.6,"fade",1.00,1.10,""),("m11","c5_eQi4rrjA",23.55,"fade",1.12,1.00,B),
("m12","1J6oEUhEWU4",26.6,"fadewhite",1.00,1.12,"")]
PH={n:p for n,p,*_ in T}
SCENES=[(n,n,z0,z1,(T[i+1][2]-t if i+1<len(T) else None),tr,(0 if tr is None else 0.25),ex,"c") for i,(n,p,t,tr,z0,z1,ex) in enumerate(T)]
COVER=("Tu attends\nle *1er *janvier~?",2.3,dict(size=120,y=900,maxw=1000))
HOOKS=[]
CAPS=[(2.32,4.32,"Le 1er janvier, tu seras *fatigué."),(4.64,6.0,"Tu diras~: *lundi."),
(6.4,9.04,"Et lundi... tu diras~: *le~mois~prochain."),
(9.52,10.32,"Tu *connais la suite."),(10.64,12.0,"Tu l'as déjà vécue *l'an~dernier."),
(12.4,13.52,"Alors fais *l'inverse."),
(13.92,15.76,"*Ce~soir, avant de te coucher,"),(15.88,17.68,"pose tes *chaussures~de~sport devant la porte."),
(17.84,19.24,"Ou ton *livre sur l'oreiller."),
(19.44,21.12,"Et *demain, tu commences."),(21.36,21.9,"*Mal."),(22.08,23.12,"Mais tu *commences."),
(23.36,26.0,"Le 1er janvier, les autres prendront une *résolution."),
(26.4,27.95,"Toi, tu *continueras.")]
FINS=[("Tu poses *quoi\ndevant ta porte\n*ce *soir~?",28.2,None,dict(size=84,y=960,font=X))]
BPM=80; STEP=0.5; PAT=[0,1,2,1,0,2,1,2]; PLUCK_FROM=2.4; PAD=1.0
PROG=[[55,58,62],[51,55,58],[58,62,65],[53,57,60]]; BASS=[31,27,34,29]
TRAP=0.12; TRAP_FROM=12.6
