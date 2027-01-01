# Serie Histoire Vraie samedi 02/01 10:00 : D.B. Cooper (24/11/1971). Bass 53,8 s. Nuit bleutee, thriller.
D="/home/claude/work/v113"; VO=0.3; END=56.4
X="/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
GRADE=("eq=contrast=1.13:brightness=-0.02:saturation=0.72,colorbalance=bs=0.08:bm=0.04:rh=-0.03,vignette=PI/4.2,noise=alls=5:allf=t")
L=",eq=gamma=1.22:brightness=0.03"
T=[("s0",0,None,1.00,1.12,",eq=gamma=1.12"),("s1",3.9,"fade",1.12,1.00,""),("s2",6.5,"fadeblack",1.00,1.12,L),
("s3",8.9,"fade",1.10,1.00,""),("s4",13.4,"fadeblack",1.00,1.12,L),("s5",16.5,"fade",1.12,1.00,""),
("s6",19.6,"fade",1.00,1.12,L),("s7",22.1,"fade",1.12,1.00,""),("s8",25.9,"fadeblack",1.00,1.12,""),
("s9",28.5,"fade",1.00,1.14,",eq=brightness=-0.05"),("s10",31.15,"fadeblack",1.00,1.08,",eq=brightness=-0.08"),("s11",32.4,"fade",1.00,1.12,""),
("s12",35.2,"fadeblack",1.00,1.16,L),("s13",41.5,"fade",1.12,1.00,""),("s14",45.0,"fadeblack",1.00,1.12,""),
("s15",49.95,"fade",1.00,1.12,L)]
SCENES=[(n,n,z0,z1,(T[i+1][1]-t if i+1<len(T) else None),tr,(0 if tr is None else 0.3),ex,"c") for i,(n,t,tr,z0,z1,ex) in enumerate(T)]
COVER=("Il a sauté.\nOn ne l'a\n*jamais *retrouvé.",2.2,dict(size=100,y=1060,maxw=1000))
HOOKS=[("HISTOIRE VRAIE · D.B. COOPER",0.0,3.0,dict(size=50,y=330,stroke=6,maxw=980)),
("200 000 $",3.9,6.3,dict(size=130,y=640,stroke=9)),
("IDENTITÉ :\nINCONNUE",6.6,8.7,dict(size=100,y=640,stroke=8)),
("24 NOVEMBRE 1971\nPORTLAND → SEATTLE",9.0,13.2,dict(size=78,y=640,stroke=7)),
("« J'AI UNE BOMBE »",16.7,19.4,dict(size=90,y=640,stroke=8)),
("200 000 $\n4 PARACHUTES",22.3,25.7,dict(size=100,y=640,stroke=8)),
("BOEING 727\nPORTE ARRIÈRE",28.7,31.0,dict(size=96,y=640,stroke=8)),
("IL SAUTE.",31.3,32.3,dict(size=130,y=900,stroke=9)),
("RIEN.",34.2,35.1,dict(size=130,y=900,stroke=9)),
("1980 · 5 800 $\nFLEUVE COLUMBIA",35.4,41.2,dict(size=84,y=640,stroke=7)),
("JUILLET 2016\nENQUÊTE SUSPENDUE",41.7,44.9,dict(size=80,y=640,stroke=7)),
("« DAN COOPER »",46.9,49.8,dict(size=100,y=640,stroke=8))]
CAPS=[(0.0,1.28,"Série *Histoire *Vraie."),
(1.76,3.2,"Un homme *détourne un *avion,"),
(3.28,4.68,"touche *200 *000 *dollars,"),
(4.8,6.04,"et *saute dans la *nuit."),
(6.32,8.12,"*Personne ne sait qui il est."),
(8.64,11.12,"Le *24 *novembre *1971,"),
(11.2,12.72,"vol *Portland-Seattle."),
(13.2,14.64,"Un passager en *costume *sombre"),
(14.8,16.08,"tend un *mot à l'hôtesse."),
(16.32,17.92,"Dans sa *mallette, dit-il,"),
(18.0,18.8,"il y a une *bombe."),
(19.36,21.44,"À *Seattle, il *libère les passagers."),
(21.84,22.48,"En échange~:"),
(22.93,25.2,"*200 *000 *dollars, et *quatre *parachutes."),
(25.68,27.76,"L'avion repart vers le *sud, dans la *nuit."),
(28.24,30.56,"Au-dessus des *forêts, la *porte *arrière s'ouvre."),
(30.96,31.6,"Il *saute."),
(32.16,33.36,"Des *semaines de fouilles."),
(33.92,34.32,"*Rien."),
(34.96,36.56,"En *1980, un garçon"),
(36.64,37.2,"de *huit *ans"),
(37.24,39.44,"trouve *5 *800 *dollars de la rançon,"),
(39.48,41.0,"au bord du fleuve *Columbia."),
(41.28,42.32,"En *2016,"),
(42.36,44.24,"le *FBI arrête l'enquête active."),
(44.8,46.32,"Il avait acheté son billet sous le nom"),
(46.48,47.36,"de *Dan *Cooper."),
(47.76,49.2,"Un nom qui ne mène *nulle *part."),
(49.84,51.92,"Il a *survécu... ou *pas~?"),
(52.24,53.84,"Écris ta réponse *en *commentaire.")]
FINS=[("Survécu\nou *pas ?",49.9,None,dict(size=110,y=1000,font=X))]
BPM=56; STEP=0.5; PAT=[0,1,2,1,0,2,1,2]; PLUCK_FROM=25.5; PAD=1.5
PROG=[[62,65,69],[58,62,65],[55,58,62],[57,61,64]]; BASS=[38,34,31,33]
TRAP=0; TRAP_FROM=0
