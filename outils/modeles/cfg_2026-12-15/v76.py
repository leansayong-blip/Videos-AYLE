D="/home/claude/work/v76"; VO=0.3; END=64.6
X="/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
GRADE=("colorbalance=rs=-0.05:gs=-0.01:bs=0.06:rh=0.03:bh=0.0,eq=contrast=1.15:saturation=0.8:brightness=-0.01,vignette=PI/4.0,noise=alls=6:allf=t")
S=[("c0",3.1,None,1.00,1.12),("c1",3.6,"fade",1.12,1.00),("c2",3.2,"fadeblack",1.00,1.14),("c3",3.8,"fade",1.00,1.12),
("c4",2.2,"fade",1.10,1.00),("c5",5.2,"fadeblack",1.00,1.15),("c6",2.8,"fade",1.00,1.12),("c7",2.2,"fade",1.12,1.00),
("c8",2.9,"fadeblack",1.00,1.15),("kl",5.0,"fadeblack",1.0,1.0),("c9",2.0,"fade",1.00,1.12),("c10",2.5,"fadewhite",1.10,1.00),
("c11",2.9,"fadeblack",1.00,1.14),("c12",3.1,"fade",1.00,1.12),("c13",2.4,"fadeblack",1.00,1.20),("c14",3.5,"fade",1.12,1.00),
("c15",2.2,"fadeblack",1.00,1.14),("c16",1.6,"fade",1.00,1.12),("c17",2.4,"fade",1.00,1.15),("c18",None,"fadeblack",1.00,1.10)]
SCENES=[(n,n,z0,z1,seg,tr,(0 if tr is None else 0.35),(",eq=gamma=1.15:brightness=0.04" if n=="c0" else ""),"c") for n,seg,tr,z0,z1 in S]
COVER=("Le casse du siècle\nraté à cause\nd'un *sandwich.",2.8,dict(size=104,y=880,maxw=980))
HOOKS=[("SÉRIE HISTOIRE VRAIE",0.0,3.1,dict(size=52,y=560,stroke=6)),
("100 MILLIONS $",3.4,6.7,dict(size=64,y=560,stroke=6)),
("ANVERS · BELGIQUE",10.1,15.8,dict(size=56,y=560,stroke=6)),
("15-16 FÉVRIER 2003",29.3,35.6,dict(size=60,y=560,stroke=6)),
("*UN *SANDWICH.",44.7,47.0,dict(size=120,y=860,maxw=960)),
("10 ANS DE PRISON",50.8,52.8,dict(size=60,y=560,stroke=6))]
CAPS=[(0.0,2.75,"Bienvenue dans un nouvel épisode de *Série *Histoire *Vraie."),
(3.09,6.44,"*Cent *millions de dollars de diamants, volés en un seul week-end."),
(6.91,9.35,"Et tout s'est effondré à cause d'un *sandwich."),
(9.92,11.25,"Anvers, en Belgique."),
(11.70,13.28,"La capitale mondiale *du *diamant."),
(13.76,15.56,"Sous un immeuble du quartier des diamantaires,"),
(15.90,17.75,"une salle forte réputée *imprenable."),
(18.13,20.59,"Serrures à combinaison, caméras, détecteurs."),
(21.13,23.37,"Un homme y loue *un *bureau, comme un marchand ordinaire."),
(23.91,25.53,"Pendant des années, il va et vient."),
(26.04,26.51,"Il *observe."),
(27.18,28.36,"Personne ne se *méfie de lui."),
(29.02,30.74,"Le week-end du *15 *février *2003,"),
(31.07,32.64,"son équipe descend dans la salle forte."),
(33.10,35.40,"Plus de *cent *coffres sont ouverts, un par un."),
(35.94,36.96,"Le casse *parfait."),
(37.68,38.03,"*Presque."),
(38.50,40.90,"Dans leur fuite, ils jettent des déchets au bord d'une route."),
(41.39,43.84,"Parmi eux~: les cassettes de *vidéosurveillance..."),
(44.52,46.40,"et un *sandwich à moitié mangé."),
(46.92,49.99,"L'*ADN retrouvé sur le sandwich mène tout droit à l'homme du bureau."),
(50.46,52.04,"Il est condamné à *dix *ans de prison."),
(52.60,53.68,"Mais les diamants~?"),
(54.20,56.01,"La plupart n'ont *jamais *été *retrouvés."),
(56.55,58.40,"À ton avis, *où *sont-ils aujourd'hui~?"),
(58.9,61.7,"Dis-le en *commentaire, et abonne-toi pour le prochain dossier.")]
FINS=[("Où sont les diamants ?\n*Ton *avis *en *commentaire",59.2,None,dict(size=74,y=1180,font=X))]
BPM=70; STEP=0.5; PAT=[0,2,1,2,0,1,2,0]; PLUCK_FROM=3.1; PAD=1.4
PROG=[[52,55,59],[48,52,55],[50,54,57],[47,50,54]]; BASS=[28,24,26,23]
TRAP=0.04; TRAP_FROM=29.3
