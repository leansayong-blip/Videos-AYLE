# Chiffres en clair ep. 1 : budget de l'Education nationale 2027
D="/home/claude/work/v90"; VO=0.3; END=40.0
X="/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
GRADE=("colorbalance=rs=0.0:gs=0.01:bs=0.04:rh=0.03:gh=0.01,eq=contrast=1.08:saturation=0.92:brightness=-0.02,vignette=PI/4.4,noise=alls=3:allf=t")
B=",eq=brightness=0.05:gamma=1.25"
T=[("e0","Dhoy-bWjv-I",0,None,1.00,1.12,""),("e1","VkFFup0WXEg",3.25,"fade",1.12,1.00,B),("e2","1orbqCLTmsQ",6.95,"fade",1.00,1.08,""),
("e3","87vdG-A3P4g",11.45,"fade",1.00,1.12,""),("e4","3VbZbV6a9U0",15.55,"fade",1.12,1.00,""),("e5","MtcBG4y3JJ8",18.35,"fade",1.00,1.12,B),
("e6","IXTvnOOSTyU",21.6,"fade",1.10,1.00,B),("e7","L7HtfLa1jcA",24.45,"fadewhite",1.00,1.12,B),("e8","eKrFTQtyy68",27.45,"fade",1.00,1.14,""),
("e9","Ep2i7pTkh0o",30.8,"fade",1.12,1.00,""),("e10","r-HLeGnbY-8",34.45,"fade",1.00,1.12,B)]
PH={n:p for n,p,*_ in T}
SCENES=[(n,n,z0,z1,(T[i+1][2]-t if i+1<len(T) else None),tr,(0 if tr is None else 0.25),ex,"c") for i,(n,p,t,tr,z0,z1,ex) in enumerate(T)]
COVER=("*+1~MILLIARD\npour l'école.\n*1~588 profs\nen moins~?",3.1,dict(size=112,y=860,maxw=1000))
N=dict(size=190,y=800,maxw=1040,stroke=10)
HOOKS=[("CHIFFRES EN CLAIR",0.0,6.6,dict(size=46,y=1640,stroke=5)),
("*-~1~588",4.2,6.75,N),("*65~milliards~€",9.3,11.3,dict(N,size=128)),("*-~180~000",13.1,15.4,dict(N,size=170)),
("*26",20.0,21.5,dict(N,size=300)),("*26 contre 23",23.3,24.35,dict(N,size=140)),
("*3~mois",24.55,27.1,dict(N,size=230)),
("*836 annulées",27.6,30.7,dict(N,size=140)),("*-~414",32.6,34.4,dict(N,size=230))]
CAPS=[(3.04,3.92,"Et *pourtant..."),(4.0,6.35,"*1~588 postes de profs\nen moins."),
(6.8,9.0,"C'était le *projet\nde budget 2027."),(9.08,10.8,"*65~milliards d'euros."),
(11.28,12.5,"Le *gouvernement explique~:"),(12.88,15.2,"*180~000 élèves de moins\nà la rentrée."),
(15.36,16.4,"Les *lycéens répondent~:"),(16.72,17.9,"nos classes sont *pleines."),
(18.16,18.9,"Les *chiffres~?"),(19.09,21.3,"Au collège,\n*26~élèves par classe."),
(21.4,24.1,"La moyenne des pays\nde l'OCDE~: *23."),
(24.24,25.95,"Après *trois~mois\nde mobilisation,"),(26.08,27.1,"l'État *recule."),
(27.24,29.0,"*836 suppressions annulées,"),(29.08,30.4,"au *collège et au *lycée."),
(30.6,31.75,"Mais les *écoles, elles,"),(31.81,34.1,"perdent encore *414~postes.")]
FINS=[("Tu paies.\n*Autant *savoir\n*où *ça *va.",34.25,None,dict(size=104,y=800,font=X)),("Pour toi, l'école manque\nd'argent ou d'organisation~?",36.7,None,dict(size=58,y=1330,font=X))]
BPM=92; STEP=0.5; PAT=[0,1,2,1]; PLUCK_FROM=3.0; PAD=0.9
PROG=[[52,55,59],[48,52,55],[55,59,62],[50,54,57]]; BASS=[28,36,31,38]
TRAP=0.1; TRAP_FROM=6.9
