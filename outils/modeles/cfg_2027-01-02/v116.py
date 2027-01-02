# We The People Weekly France n°5 (dimanche 03/01/2027 19:00) : budgets 2027 valides et promulgues, gel APL/prime, taxe lapin, indemnites, soldes
D="/home/claude/work/v116"; VO=0.3; END=71.6
X="/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
GRADE=("colorbalance=rs=0.02:bs=0.02,eq=contrast=1.07:saturation=0.92,vignette=PI/5,noise=alls=3:allf=t")
T=[("f0",0,None,1.00,1.10),("f1",2.6,"fade",1.12,1.00),("f2",4.9,"fade",1.00,1.12),("f3",8.1,"fadeblack",1.00,1.10),
("f4",9.8,"fade",1.10,1.00),("f5",13.4,"fade",1.00,1.10),("f6",14.3,"fade",1.08,1.00),("f7",16.4,"fade",1.00,1.12),
("f8",18.1,"fade",1.10,1.00),("f9",21.6,"fade",1.00,1.12),("f10",26.7,"fadeblack",1.00,1.12),("f11",30.0,"fadeblack",1.10,1.00),
("f12",33.9,"fade",1.00,1.12),("f13",36.6,"fade",1.08,1.00),("f14",38.5,"fadeblack",1.00,1.10),("f15",41.1,"fade",1.10,1.00),
("f16",43.55,"fade",1.00,1.12),("f17",47.9,"fadeblack",1.00,1.10),("f18",51.3,"fade",1.12,1.00),("f19",54.85,"fade",1.00,1.10),
("f20",58.1,"fadeblack",1.00,1.12),("f21",61.0,"fade",1.10,1.00),("f22",64.5,"fade",1.00,1.12),("f23",67.1,"fade",1.08,1.00)]
_an={}
SCENES=[(n,n,z0,z1,(T[i+1][1]-t if i+1<len(T) else None),tr,(0 if tr is None else 0.3),"",_an.get(n,"c")) for i,(n,t,tr,z0,z1) in enumerate(T)]
COVER=("Tes aides :\n*zéro *hausse\nen 2027",1.9,dict(size=108,y=700,maxw=1000))
HOOKS=[("BUDGETS 2027 VALIDÉS",8.2,16.4,dict(size=66,y=640,stroke=6)),
("JOURNAL OFFICIEL · 31 DÉC.",18.2,21.5,dict(size=62,y=640,stroke=6)),
("DÉFICIT VISÉ :\n*5 *% DU PIB",26.8,29.9,dict(size=92,y=700,stroke=7)),
("1 · APL ET PRIME\nD'ACTIVITÉ *GELÉES",30.1,38.4,dict(size=70,y=640,stroke=6)),
("2 · TAXE LAPIN\n*CENSURÉE",38.6,47.8,dict(size=80,y=640,stroke=7)),
("3 · INDEMNITÉS",48.0,57.9,dict(size=72,y=600,stroke=6)),
("*48 *060 *€",51.4,54.8,dict(size=150,y=800,stroke=8)),
("SOLDES · MER. 6 JANVIER",58.2,64.4,dict(size=66,y=640,stroke=6))]
CAPS=[(0.0,1.97,"Ta *prime *d'activité et tes *APL~:"),
(2.33,4.28,"*zéro *hausse en *2027."),
(4.6,7.15,"C'est officiel. Voici ce qui a changé *cette *semaine."),
(7.82,9.1,"Mercredi *30 *décembre,"),
(9.47,12.69,"le *Conseil *constitutionnel a rendu sa décision sur les *deux *budgets~:"),
(13.1,13.81,"celui de *l'État,"),
(14.03,15.56,"et celui de la *Sécurité *sociale."),
(16.1,17.23,"Il a validé *presque *tout."),
(17.77,20.86,"Le 31, les deux lois sont publiées au *Journal *officiel."),
(21.3,23.05,"Pour la *première *fois depuis deux ans,"),
(23.1,24.95,"la France commence l'année *avec *un *budget."),
(25.43,26.01,"Objectif~:"),
(26.36,29.05,"ramener le *déficit public à *5~% du PIB."),
(29.72,29.88,"*Un."),
(30.29,33.23,"Le *gel des APL et de la prime d'activité est *confirmé."),
(33.61,36.06,"Et le gouvernement ne pourra pas le lever par *simple *décret~:"),
(36.36,37.56,"il faudra une *nouvelle *loi."),
(38.22,38.49,"*Deux."),
(38.89,40.43,"La *taxe *lapin est *censurée."),
(40.81,42.92,"Pas de pénalité pour un *rendez-vous *médical manqué~:"),
(43.26,46.97,"le texte ne disait pas assez *qui *paie, à qui, ni dans quels délais."),
(47.57,47.82,"*Trois."),
(48.21,50.62,"Indemnités de *rupture *conventionnelle et de *licenciement~:"),
(50.99,54.19,"l'exonération d'impôt est *plafonnée à *48~060~euros."),
(54.55,57.24,"C'est *validé, pour les sommes reçues dès *2026."),
(57.78,58.62,"Et pour ton *agenda~:"),
(58.97,61.0,"les *soldes *d'hiver commencent"),
(61.0,62.61,"*mercredi *6 *janvier,"),
(63.19,63.95,"dans la plupart des départements."),
(64.23,65.18,"Le *gel *des *aides~: pour ou contre~?"),
(65.57,66.4,"Dis-le *en *commentaire."),
(66.78,68.57,"Et *abonne-toi pour le point de dimanche prochain.")]
FINS=[("Le gel des aides :\n*pour ou *contre ?",68.9,None,dict(size=88,y=1000,font=X))]
BPM=80; STEP=0.5; PAT=[0,2,1,2,0,1,2,1]; PLUCK_FROM=7.8; PAD=0.9
PROG=[[52,55,59],[48,52,55],[55,59,62],[50,54,57]]; BASS=[28,36,31,38]
TRAP=0.04; TRAP_FROM=7.8
