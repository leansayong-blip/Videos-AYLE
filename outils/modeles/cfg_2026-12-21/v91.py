# Biblique : Agar, Genese 16:8
D="/home/claude/work/v91"; VO=0.3; END=46.2
X="/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
GRADE=("colorbalance=rs=0.04:gs=0.01:bs=-0.01:rh=0.05:gh=0.02,eq=contrast=1.05:saturation=0.92:brightness=0.0,vignette=PI/4.8,noise=alls=3:allf=t")
B=",eq=brightness=0.05:gamma=1.3"
T=[("a0","5KqDgb1J7vY",0,None,1.00,1.10,B),("a1","vAMxaLdS1dc",2.25,"fade",1.12,1.00,",eq=brightness=0.07:gamma=1.5"),("a2","9C00x0NUQaA",4.4,"fade",1.00,1.10,B),
("a3","vJ1UyYHYlX0",6.8,"fade",1.00,1.14,""),("a4","JpzspCqrc6A",10.5,"fade",1.00,1.14,",eq=brightness=0.08:gamma=1.5"),
("a5","iQ7UkufQv6E",13.4,"fadewhite",1.12,1.00,",eq=saturation=0.8"),("a6","rSpmNP-EYKw",16.95,"fade",1.00,1.10,""),
("a7","qhft8EAXRvU",18.7,"fade",1.00,1.18,""),("a8","wSxPzfHsYHY",23.0,"fade",1.10,1.00,""),
("a9","-NtuKSJShtw",25.4,"fadewhite",1.00,1.18,""),("a10","EcQ-sbl1g9M",29.85,"fade",1.00,1.12,B),
("a11","tG_lArp0uu0",33.2,"fade",1.12,1.00,B),("a12","y6zzdkT6tt8",35.3,"fade",1.00,1.12,B),
("a13","OK5nH_wgjBE",38.4,"fade",1.00,1.08,""),("a14","qmzxlnFf6d8",40.4,"fadewhite",1.00,1.12,"")]
PH={n:p for n,p,*_ in T}
SCENES=[(n,n,z0,z1,(T[i+1][2]-t if i+1<len(T) else None),tr,(0 if tr is None else 0.3),ex,"c") for i,(n,p,t,tr,z0,z1,ex) in enumerate(T)]
COVER=("Personne\nne te demande\ncomment *tu *vas.",2.2,dict(size=112,y=640,maxw=1000))
HOOKS=[("GENÈSE 16:8",18.8,22.9,dict(size=52,y=1580,stroke=5))]
CAPS=[(0.0,1.68,"Tout le monde te demande un *service."),(2.0,3.92,"Personne ne te demande *comment tu vas."),
(4.24,6.0,"*Genèse, chapitre~16."),
(6.64,7.92,"*Agar est servante."),(8.24,9.0,"*Enceinte."),(9.2,9.84,"*Maltraitée."),
(10.32,11.92,"Alors elle *s'enfuit, seule,"),(11.95,12.72,"dans le *désert."),
(13.2,14.88,"Et là, près d'une *source,"),(14.92,16.32,"l'ange de l'Éternel la *trouve."),
(16.8,17.92,"Il l'appelle par *son~nom."),
(18.4,20.48,"« *Agar, servante de Saraï,"),(20.56,21.36,"d'où *viens-tu,"),(21.4,22.4,"et où *vas-tu~?~»"),
(22.83,23.6,"Pas un *reproche."),(23.92,24.56,"Une *question."),
(25.2,27.2,"Alors la servante donne *un~nom à Dieu."),(27.68,28.96,"« Le Dieu qui *me~voit.~»"),
(29.68,31.6,"Aujourd'hui, arrête-toi *cinq~minutes."),(31.92,32.64,"*Sans téléphone."),
(33.04,34.56,"Et réponds-lui à *voix~haute~:"),(35.12,36.4,"« Voilà d'où je *viens."),(36.48,37.6,"Voilà où j'en *suis.~»"),
(38.24,39.68,"Les autres voient ce que tu *fais."),(40.24,42.56,"Dieu, lui, te voit, *toi.")]
FINS=[("Qui porte tout le monde\nautour de toi~?\n*Envoie-lui *ça.",42.95,None,dict(size=76,y=1330,font=X))]
BPM=66; STEP=0.5; PAT=[0,1,2,1,2,1,0,1]; PLUCK_FROM=2.0; PAD=1.2
PROG=[[50,53,57],[58,62,65],[53,57,60],[48,52,55]]; BASS=[38,34,29,36]
TRAP=0; TRAP_FROM=0
