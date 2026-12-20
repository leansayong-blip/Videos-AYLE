D="/home/claude/work/v87"; VO=0.3; END=44.4
X="/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
GRADE=("colorbalance=rs=0.03:gs=0.01:bs=0.0:rh=0.05:gh=0.02,eq=contrast=1.05:saturation=0.95:brightness=0.01,vignette=PI/4.8,noise=alls=3:allf=t")
B=",eq=brightness=0.07:gamma=1.35"
# (scene, photo, debut video, transition, z0, z1, retouche)
T=[("a0","ZoKnAcOE7mY",0,None,1.00,1.14,",eq=contrast=1.12:brightness=0.07:gamma=1.2:saturation=1.25"),("a1","qe8sCtxsRAM",3.85,"fade",1.12,1.00,B),("a2","biaIcNP2ahk",6.3,"fade",1.00,1.10,""),
("a3","hPi5QrQNejo",8.5,"fadewhite",1.00,1.12,""),("a4","KUQ1oGf06dQ",11.1,"fade",1.00,1.12,",eq=brightness=0.09:gamma=1.5"),("a5","9bNl4jdj6zs",15.5,"fade",1.12,1.00,B),
("a6","Cm187aESg0k",19.3,"fade",1.00,1.08,""),("a7","5T99s_MYDW0",21.1,"fade",1.00,1.14,B),("a8","EWDG2WVI9K8",24.0,"fadewhite",1.00,1.10,""),
("a9","JnsSgEE6J7o",27.1,"fade",1.00,1.12,B),("a10","f9IR_6hg0Qo",30.15,"fade",1.10,1.00,""),("a11","ul-ZsFLIjvw",32.7,"fade",1.00,1.10,B),
("a12","IiFd8H6x7sM",34.2,"fade",1.00,1.10,""),("a13","EytWx3BOrwI",36.4,"fade",1.00,1.12,""),("a14","iuiS5w9nDIg",39.05,"fadewhite",1.00,1.16,"")]
PH={n:p for n,p,*_ in T}
SCENES=[(n,n,z0,z1,(T[i+1][2]-t if i+1<len(T) else None),tr,(0 if tr is None else 0.3),ex,"c") for i,(n,p,t,tr,z0,z1,ex) in enumerate(T)]
COVER=("Tu te crois\ntrop *petit~?",2.1,dict(size=128,y=820,maxw=1000))
HOOKS=[("MICHÉE 5:1",8.7,18.9,dict(size=52,y=1580,stroke=5))]
CAPS=[(1.92,3.28,"Mais tu te trouves *trop~petit."),
(3.68,4.48,"Pas assez *fort."),(4.8,5.95,"Pas assez *prêt."),(6.08,7.7,"Pas assez... *tout."),
(8.32,10.32,"Écoute *Michée, chapitre~5."),
(10.85,12.88,"« Et toi, *Bethléhem *Éphrata,"),(12.96,15.1,"*petite entre les milliers de Juda..."),
(15.24,16.56,"de toi *sortira pour moi"),(16.64,18.5,"celui qui *dominera sur Israël.~»"),
(19.07,20.68,"Dieu n'a pas choisi la *capitale."),
(20.88,23.48,"Il a choisi le village que *personne ne regardait."),
(23.76,26.68,"Ce matin, *arrête de te cacher derrière ta taille."),
(26.88,29.84,"Dis-lui *à~voix~haute ce que tu trouves trop petit en toi."),
(29.92,30.6,"Ta *foi."),(30.68,31.36,"Ta *voix."),(31.44,32.3,"Tes *forces."),
(32.48,33.72,"Et mets-le dans *ses~mains."),
(34.0,36.1,"Cette semaine, le monde entier va fêter"),
(36.12,37.2,"une *naissance..."),(37.25,38.6,"dans un *petit~village."),
(38.84,41.2,"Petit n'a jamais voulu dire *oublié.")]
FINS=[("Qu'est-ce que tu lui\n*confies ce matin~?",41.5,None,dict(size=80,y=1000,font=X))]
BPM=64; STEP=0.5; PAT=[0,2,1,2,0,1,2,1]; PLUCK_FROM=8.3; PAD=1.3
PROG=[[53,57,60],[60,64,67],[62,65,69],[58,62,65]]; BASS=[29,36,38,34]
TRAP=0; TRAP_FROM=0
