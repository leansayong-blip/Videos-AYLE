D="/home/claude/work/v83"; VO=0.3; END=39.4
X="/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
GRADE=("colorbalance=rs=0.02:gs=0.0:bs=0.03:rh=0.05:gh=0.02,eq=contrast=1.06:saturation=0.95:brightness=0.01,vignette=PI/4.6,noise=alls=3:allf=t")
B=",eq=brightness=0.06:gamma=1.25"
# bornes en temps video
T=[("a0",0,None,1.00,1.12,B),("a1",2.9,"fade",1.12,1.00,B),("a2",4.85,"fade",1.00,1.08,""),("a3",6.4,"fadeblack",1.00,1.14,B),
("a4",9.25,"fadeblack",1.00,1.14,B),("a5",12.8,"fade",1.12,1.00,B),("a6",15.15,"fade",1.00,1.10,""),("a7",16.7,"fadewhite",1.00,1.12,""),
("a8",18.45,"fade",1.10,1.00,""),("a9",20.35,"fadewhite",1.00,1.14,""),("a10",22.55,"fade",1.00,1.12,""),("a11",24.55,"fade",1.10,1.00,""),
("a12",26.1,"fade",1.00,1.14,""),("a13",29.7,"fade",1.00,1.10,""),("a14",32.1,"fade",1.00,1.08,""),("a15",34.5,"fadewhite",1.00,1.14,"")]
S=[(n,(T[i+1][1]-t if i+1<len(T) else None),tr,z0,z1,ex) for i,(n,t,tr,z0,z1,ex) in enumerate(T)]
SCENES=[(n,n,z0,z1,seg,tr,(0 if tr is None else 0.3),ex,"c") for n,seg,tr,z0,z1,ex in S]
COVER=("Il fait nuit\n*en *toi ?",2.5,dict(size=124,y=860,maxw=1000))
HOOKS=[("ROMAINS 13:12",13.0,18.3,dict(size=52,y=1580,stroke=5))]
CAPS=[(0.0,1.2,"Il fait *nuit dehors."),
(1.6,3.95,"Et depuis des mois, il fait nuit *en *toi."),
(4.55,5.6,"Tu *souris à table."),
(6.08,7.25,"Puis tu fermes *la *porte..."),
(7.75,8.5,"et *ça *revient."),
(9.04,10.5,"En France, cette semaine,"),
(10.52,12.16,"c'est la nuit *la *plus *longue de l'année."),
(12.64,14.48,"Écoute *Romains~13, verset~12."),
(14.96,16.16,"« La nuit est *avancée."),
(16.54,17.84,"Le *jour approche. »"),
(18.3,19.84,"Paul ne dit pas que la nuit est *finie."),
(20.14,22.05,"Il dit qu'elle ne *gagnera *pas."),
(22.34,23.28,"Alors ce matin,"),
(23.33,25.6,"ouvre *tes *volets avant d'ouvrir ton téléphone."),
(25.9,26.75,"Dis à voix haute~:"),
(27.1,29.04,"« Seigneur, je me lève *avec *toi. »"),
(29.48,31.64,"Et *appelle la personne à qui tu caches ta nuit."),
(31.86,33.92,"Tu n'as pas à attendre le soleil *tout *seul."),
(34.28,35.05,"*Lève-toi."),
(35.28,36.35,"Le *jour *vient.")]
FINS=[("Qui vas-tu\n*appeler *aujourd'hui~?",36.5,None,dict(size=84,y=1000,font=X))]
BPM=60; STEP=0.5; PAT=[0,1,2,1,0,2,1,2]; PLUCK_FROM=9.0; PAD=1.3
PROG=[[57,60,64],[53,57,60],[60,64,67],[55,59,62]]; BASS=[33,29,36,31]
TRAP=0; TRAP_FROM=0
