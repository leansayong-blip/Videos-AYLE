# Biblique mercredi 23/12 : Joseph, Matthieu 1:20 (Evangile, Avent, angle mercredi : ne pas lacher)
D="/home/claude/work/v93"; VO=0.3; END=42.0
X="/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
GRADE=("colorbalance=rs=0.04:gs=0.01:bs=-0.02:rh=0.05:gh=0.02,eq=contrast=1.06:saturation=0.9:brightness=0.0,vignette=PI/4.8,noise=alls=3:allf=t")
B=",eq=brightness=0.05:gamma=1.3"
T=[("a0","FcpUT8roj8g",0,None,1.00,1.10,B),("a1","Pll7gOlLTpQ",2.1,"fade",1.12,1.00,",eq=saturation=0.6"),("a2","jlG41_nbXOk",4.3,"fade",1.00,1.12,""),
("a3","qBKlGqvZWak",5.6,"fadeblack",1.00,1.14,",eq=brightness=0.06:gamma=1.6"),("a4","hPguQ3s1mb8",10.5,"fade",1.10,1.00,",eq=saturation=0.7"),
("a5","gJWlckmTeYc",12.8,"fade",1.00,1.12,""),("a6","6FdG9OL6JLI",14.9,"fadeblack",1.00,1.16,",eq=brightness=0.04"),
("a7","_WwHrHHoaE4",17.7,"fade",1.00,1.12,B),("a8","2PMdixMFvvU",22.6,"fadewhite",1.10,1.00,""),
("a9","cY8nJ6_p13c",25.6,"fade",1.00,1.12,""),("a10","1ZZMULZie40",27.5,"fadewhite",1.00,1.12,""),
("a11","LYnHmzhN6Z4",30.4,"fade",1.00,1.14,""),("a12","Tys0QOcdbBA",34.6,"fade",1.12,1.00,""),("a13","ZJm9kxUN7rI",36.5,"fadewhite",1.00,1.12,"")]
SCENES=[(n,s,z0,z1,(T[i+1][2]-t if i+1<len(T) else None),tr,(0 if tr is None else 0.3),ex,"c") for i,(n,s,t,tr,z0,z1,ex) in enumerate(T)]
COVER=("Tu as déjà\nprévu ta *sortie.",1.85,dict(size=112,y=640,maxw=1000))
HOOKS=[("MATTHIEU 1:20",17.8,22.4,dict(size=52,y=1580,stroke=5))]
CAPS=[(1.92,2.48,"Sans *bruit."),(2.88,3.6,"Sans *scandale."),(4.08,4.8,"*Joseph aussi."),
(5.36,7.76,"Marie, sa fiancée, attendait *un *enfant."),(8.0,9.76,"Et il savait qu'il n'en était *pas *le *père."),
(10.24,12.16,"Alors il a décidé de *rompre *en *secret."),(12.56,13.52,"Un plan *raisonnable."),(13.68,14.08,"*Propre."),
(14.72,17.04,"Cette nuit-là, Dieu lui a parlé *en *songe."),
(17.44,19.44,"«~*Joseph, fils de David,"),(19.52,20.4,"*ne *crains *pas.~»"),(20.66,21.92,"Matthieu~1, verset~20."),
(22.4,23.04,"*Regarde bien."),(23.52,24.96,"Dieu ne lui a pas *tout *expliqué."),(25.36,26.88,"Il lui a enlevé *la *peur."),
(27.28,29.6,"Et au réveil, Joseph *a *fait ce qu'on lui avait dit."),
(30.16,32.56,"Aujourd'hui, avant de *lâcher *en *silence,"),(32.6,34.2,"fais *un *seul *pas de plus."),
(34.4,35.84,"Tu n'as pas besoin de *tout *comprendre."),(36.32,36.88,"*Lève-toi."),
(37.28,39.04,"Tu étais sur le point de *lâcher *quoi~?")]
FINS=[("Écris-le\nen *commentaire.",39.45,None,dict(size=84,y=1330,font=X))]
BPM=72; STEP=0.5; PAT=[0,1,2,1,2,1,0,2]; PLUCK_FROM=2.0; PAD=1.25
PROG=[[48,52,55],[45,48,52],[41,45,48],[43,47,50]]; BASS=[36,33,29,31]
TRAP=0; TRAP_FROM=0
