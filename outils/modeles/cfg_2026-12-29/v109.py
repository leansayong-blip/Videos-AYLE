# Serie Histoire Vraie mercredi 30/12 10:00 : evasion d'Alcatraz (11-12 juin 1962). Bass 54,7 s. Archive N&B, thriller.
D="/home/claude/work/v109"; VO=0.3; END=57.6
X="/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
GRADE=("hue=s=0.15,eq=contrast=1.14:brightness=-0.01:saturation=0.9,colorbalance=bs=0.04:bm=0.02,vignette=PI/4.4,noise=alls=5:allf=t")
L=",eq=gamma=1.25:brightness=0.04"
T=[("s0",0,None,1.00,1.10,",eq=gamma=1.15"),("s1",2.2,"fade",1.12,1.00,L),("s2",4.4,"fade",1.00,1.12,L),
("s3",7.4,"fadeblack",1.00,1.14,L),("s4",9.98,"fade",1.12,1.00,""),("s5",12.7,"fadeblack",1.00,1.12,""),
("s6",15.6,"fade",1.00,1.14,L),("s7",19.3,"fade",1.12,1.00,""),("s8",21.0,"fade",1.00,1.12,""),
("s9",24.0,"fadeblack",1.00,1.12,L),("s10",27.8,"fade",1.10,1.00,L),("s11",31.1,"fadeblack",1.00,1.12,L),
("s12",34.7,"fade",1.00,1.10,L),("s13",36.1,"fadeblack",1.00,1.12,""),("s14",39.4,"fade",1.10,1.00,L),
("s15",42.3,"fadeblack",1.00,1.14,""),("s16",43.7,"fade",1.00,1.12,""),("s17",47.95,"fade",1.12,1.00,L),
("s18",50.9,"fadewhite",1.00,1.12,"")]
SCENES=[(n,n,z0,z1,(T[i+1][1]-t if i+1<len(T) else None),tr,(0 if tr is None else 0.3),ex,"c") for i,(n,t,tr,z0,z1,ex) in enumerate(T)]
COVER=("Ils ont laissé\nleurs *têtes\ndans leurs *lits.",2.2,dict(size=100,y=1060,maxw=1000))
HOOKS=[("HISTOIRE VRAIE · ALCATRAZ",0.0,3.0,dict(size=50,y=330,stroke=6,maxw=980)),
("12 JUIN 1962",2.3,6.9,dict(size=110,y=640,stroke=8)),
("FRANK MORRIS\nJOHN ANGLIN\nCLARENCE ANGLIN",12.8,15.4,dict(size=74,y=640,stroke=7)),
("NUIT DU 11 JUIN",24.1,27.0,dict(size=100,y=640,stroke=8)),
("+ DE 50\nIMPERMÉABLES",28.4,30.9,dict(size=104,y=640,stroke=8)),
("ALLEN WEST\nRESTE DERRIÈRE",31.9,35.9,dict(size=90,y=640,stroke=7)),
("PAGAIE · GILET\nJAMAIS LES CORPS",40.3,43.6,dict(size=80,y=640,stroke=7)),
("DOSSIER FBI FERMÉ\n31 DÉCEMBRE 1979",45.2,48.0,dict(size=74,y=640,stroke=7)),
("ENQUÊTE\nTOUJOURS OUVERTE",48.9,50.9,dict(size=90,y=640,stroke=7))]
CAPS=[(0.0,1.28,"Série *Histoire *Vraie."),
(1.92,3.76,"Le *12 *juin *1962,"),
(3.92,5.04,"à *Alcatraz,"),
(5.12,6.56,"les gardiens font *l'appel du matin."),
(7.12,9.12,"Dans *trois *lits, il n'y a que des *têtes."),
(9.68,10.64,"Des *fausses *têtes,"),
(10.8,11.76,"avec de *vrais *cheveux."),
(12.4,14.96,"Frank Morris et les frères John et Clarence Anglin"),
(15.28,16.56,"ont *creusé pendant des mois"),
(16.64,18.72,"derrière les grilles *d'aération de leurs cellules."),
(18.96,20.64,"Avec des *cuillères *aiguisées."),
(20.68,23.36,"Et une *perceuse bricolée avec un moteur *d'aspirateur."),
(23.68,24.96,"La nuit du *11 *juin,"),
(25.04,27.36,"ils grimpent jusqu'au *toit, redescendent,"),
(27.4,28.4,"et mettent à l'eau un *radeau"),
(28.48,30.52,"fait de plus de *cinquante *imperméables."),
(30.8,32.48,"Un *quatrième, Allen West,"),
(32.56,34.2,"n'a pas fini de dégager *sa *grille."),
(34.4,35.76,"Il reste *derrière."),
(35.84,37.68,"Dans la baie, l'eau est *glacée,"),
(37.76,39.04,"les courants *violents."),
(39.08,40.4,"On retrouve des morceaux de *pagaie."),
(40.88,41.36,"Un *gilet."),
(42.0,43.36,"*Jamais *les *corps."),
(43.4,45.84,"Le FBI a fermé le dossier le *31 *décembre"),
(45.92,47.68,"*1979."),
(47.72,49.12,"Pour les *US *Marshals,"),
(49.2,50.4,"l'enquête est *toujours *ouverte."),
(50.96,52.64,"*Noyés dans la baie, ou *libres~?"),
(53.17,54.72,"Écris ta réponse *en *commentaire.")]
FINS=[("Noyés\nou *libres ?",52.8,None,dict(size=100,y=1000,font=X))]
BPM=60; STEP=0.5; PAT=[0,2,1,2,0,1,2,1]; PLUCK_FROM=23.5; PAD=1.5
PROG=[[61,64,68],[57,61,64],[54,57,61],[56,60,63]]; BASS=[37,33,30,32]
TRAP=0; TRAP_FROM=0
