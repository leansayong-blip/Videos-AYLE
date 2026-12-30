# Ayle t'encourage - episode 2 (toit-terrasse, soir du 31/12, veste kaki + sweat gris) - voix Bass 9,04 s
D="/home/claude/ate2"; VO=0.3; END=11.2
X="/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
GRADE=("colorbalance=rs=-0.02:gs=0.0:bs=0.03:rh=0.04:bh=-0.02,eq=contrast=1.05:saturation=1.0,vignette=PI/4.8")
T=[("a","k1",0,None,1.0,1.0,""),
   ("b","k2",2.45,"fade",1.0,1.0,""),
   ("o","oiseau",4.5,"fade",1.04,1.14,""),
   ("r","route",6.0,"fade",1.00,1.12,""),
   ("f","k3",7.5,"fadewhite",1.0,1.0,"")]
SCENES=[(n,s,z0,z1,(T[i+1][2]-t if i+1<len(T) else None),tr,(0 if tr is None else 0.3),ex,"c") for i,(n,s,t,tr,z0,z1,ex) in enumerate(T)]
COVER=("Cette année t'a\n*pris quelque chose.",1.85,dict(size=82,y=470,maxw=1000))
HOOKS=[("AYLE T'ENCOURAGE",0.0,3.0,dict(size=46,y=1180,stroke=6))]
CAPS=[(1.84,2.4,"Je *sais."),
(2.88,4.16,"Mais elle n'écrit pas la *suivante."),
(4.56,5.56,"Laisse-la *partir."),
(5.76,7.16,"Demain, tu *recommences."),
(7.36,9.12,"Et *Dieu marche devant toi.")]
FINS=[("AYLE\n*T'ENCOURAGE",9.3,None,dict(size=104,y=1150,font=X))]
BPM=70; STEP=0.5; PAT=[0,1,2,1,0,2,1,2]; PLUCK_FROM=4.4; PAD=1.6
PROG=[[62,66,69],[59,62,66],[55,59,62],[57,61,64]]; BASS=[38,35,31,33]
TRAP=0; TRAP_FROM=0
# Motif de signature (ajoute apres generic_build) : notes 74,78,81 a 9.35/9.65/9.95 s, pluck exp(-2.2t), volume 0.35 dans mix.wav -> mix2.wav, puis remux final2.mp4
