D="/home/claude/work/v82"; VO=0.3; END=78.6
X="/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
GRADE=("hue=s=0.45,colorbalance=rs=0.05:gs=0.01:bs=-0.05:rm=0.04:bm=-0.04:rh=0.04:bh=-0.05,eq=contrast=1.12:brightness=-0.01,vignette=PI/4.2,noise=alls=7:allf=t")
L=",eq=gamma=1.35:brightness=0.05"; M=",eq=gamma=1.15:brightness=0.03"
S=[("c0",3.3,None,1.00,1.10,M),("c1",2.5,"fade",1.12,1.00,""),("c2",2.9,"fade",1.00,1.14,""),("c3",2.15,"fadeblack",1.00,1.12,""),
("c4",3.4,"fade",1.00,1.15,""),("c5",2.2,"fade",1.12,1.00,L),("c6",1.7,"fade",1.00,1.12,""),("c7",2.85,"fade",1.12,1.00,""),
("c8",2.3,"fade",1.00,1.12,M),("c9",3.65,"fadeblack",1.00,1.14,M),("c10",2.85,"fade",1.12,1.00,""),("c11",3.8,"fadeblack",1.00,1.14,""),
("c12",2.85,"fade",1.10,1.00,M),("c13",1.95,"fade",1.00,1.14,L),("c14",3.0,"fadeblack",1.00,1.12,L),("c15",2.25,"fade",1.00,1.12,""),
("c16",3.0,"fadeblack",1.10,1.00,""),("c17",2.4,"fade",1.00,1.12,L),("c18",1.55,"fade",1.00,1.10,""),("c19",1.9,"fadeblack",1.10,1.00,""),
("c20",1.55,"fade",1.00,1.12,M),("c21",2.25,"fadeblack",1.00,1.12,M),("c22",3.2,"fade",1.12,1.00,""),("c23",1.15,"fade",1.00,1.06,""),
("c24",3.05,"fadeblack",1.00,1.12,""),("c25",2.1,"fadeblack",1.00,1.14,""),("c26",2.35,"fade",1.00,1.14,""),("c27",2.1,"fade",1.10,1.00,M),
("c28",2.5,"fadeblack",1.00,1.10,""),("c29",None,"fade",1.00,1.14,"")]
SCENES=[(n,n,z0,z1,seg,tr,(0 if tr is None else 0.3),ex,"c") for n,seg,tr,z0,z1,ex in S]
COVER=("Il a vendu\nla *tour *Eiffel.",2.9,dict(size=122,y=880,maxw=1000))
HOOKS=[("SÉRIE HISTOIRE VRAIE",0.0,3.1,dict(size=52,y=560,stroke=6)),
("PARIS · 1925",8.9,13.9,dict(size=64,y=560,stroke=6)),
("VICTOR LUSTIG, FAUX FONCTIONNAIRE",23.4,29.3,dict(size=48,y=560,stroke=6)),
("NEW YORK · 1935",50.85,54.2,dict(size=60,y=560,stroke=6)),
("20 ANS DE PRISON",62.9,66.0,dict(size=60,y=560,stroke=6))]
CAPS=[(0.0,2.6,"Bienvenue dans un nouvel épisode de *Série *Histoire *Vraie."),
(3.15,4.96,"Un homme a vendu la *tour *Eiffel."),
(5.61,7.91,"Puis il est revenu pour la vendre *encore."),
(8.68,10.2,"Paris, *1925."),
(10.74,13.52,"Victor Lustig lit dans le journal que la tour *rouille."),
(14.06,15.95,"Il fait imprimer du papier à lettres *officiel,"),
(16.0,17.35,"avec le *sceau *de *l'État."),
(17.99,20.5,"Puis il convoque les plus gros *ferrailleurs de la ville,"),
(20.76,22.47,"dans un *palace de la place de la Concorde."),
(23.09,23.8,"Il se présente~:"),
(24.24,26.32,"directeur adjoint au *ministère *des *Postes."),
(26.82,29.02,"L'État vend la tour *à *la *casse, dit-il."),
(29.64,30.94,"Un ferrailleur *mord à l'hameçon."),
(31.44,32.81,"Il s'appelle *André *Poisson."),
(33.45,35.7,"Pour être sûr de gagner, il paie même un *pot-de-vin."),
(36.32,37.83,"Lustig *disparaît avec l'argent."),
(38.38,38.69,"Et là..."),
(39.38,39.61,"*Rien."),
(40.23,40.91,"Aucune *plainte."),
(41.48,43.14,"Poisson a trop *honte pour parler."),
(43.73,45.1,"Alors Lustig *revient à Paris,"),
(45.44,46.12,"et *recommence."),
(46.66,48.6,"Cette fois, l'acheteur prévient la *police."),
(49.07,50.12,"Il s'enfuit en *Amérique."),
(50.62,52.35,"*Dix *ans *plus *tard, il est arrêté"),
(52.4,53.62,"à New York, pour *fausse *monnaie."),
(54.22,56.24,"La veille de son procès, il noue des *draps,"),
(56.49,57.45,"descend par la *fenêtre,"),
(57.75,59.12,"et fait semblant de *laver *les *vitres."),
(59.66,60.35,"En *plein *jour."),
(60.93,62.22,"Repris un mois plus tard."),
(62.64,63.49,"*Vingt *ans de prison."),
(64.0,65.49,"Direction~: *Alcatraz."),
(66.02,67.87,"Son arme, ce n'était pas le *mensonge."),
(68.34,69.8,"C'était la *honte de ses victimes."),
(70.43,72.35,"Et toi, tu aurais osé *porter *plainte~?"),
(72.9,75.5,"Dis-le en *commentaire, et abonne-toi pour le prochain dossier.")]
FINS=[("Tu aurais osé\n*porter *plainte ?",73.0,None,dict(size=92,y=860,font=X))]
BPM=76; STEP=0.5; PAT=[0,1,2,1,0,2,1,2]; PLUCK_FROM=3.1; PAD=1.3
PROG=[[50,53,57],[46,50,53],[43,46,50],[45,49,52]]; BASS=[26,22,31,21]
TRAP=0.04; TRAP_FROM=36.6
