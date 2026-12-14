D="/home/claude/work/v71"; VO=0.3; END=79.0
GRADE=("colorbalance=rs=-0.06:gs=-0.01:bs=0.07:rh=0.0:bh=0.03,eq=contrast=1.14:saturation=0.82:brightness=-0.015,vignette=PI/4.2,noise=alls=5:allf=t")
S=[("a0",2.2,None,1.00,1.10),("a1",2.7,"fade",1.10,1.00),("a2",3.0,"fade",1.00,1.14),("a3",3.5,"fadeblack",1.00,1.12),
("a4",3.5,"fade",1.12,1.00),("a5",3.4,"fadewhite",1.00,1.15),("a6",3.4,"fade",1.00,1.12),("kl",5.0,"fadeblack",1.0,1.0),
("a7",4.2,"fade",1.00,1.14),("a8",3.7,"fade",1.12,1.00),("a9",1.8,"fade",1.00,1.15),("a10",2.3,"fadeblack",1.00,1.18),
("a11",3.0,"fade",1.10,1.00),("a12",3.0,"fadewhite",1.00,1.20),("a13",2.6,"fade",1.00,1.14),("a14",3.9,"fadeblack",1.00,1.18),
("a15",3.2,"fadeblack",1.15,1.35),("a16",5.0,"fadeblack",1.00,1.12),("a17",2.6,"fade",1.00,1.15),("a18",2.6,"fade",1.10,1.00),
("a19",3.5,"fadeblack",1.00,1.12),("a20",4.7,"fade",1.00,1.14),("a21",None,"fade",1.00,1.10)]
SCENES=[(n,n,z0,z1,seg,tr,(0 if tr is None else 0.35),(",eq=gamma=1.15:brightness=0.03" if n=="a0" else ""),"c") for n,seg,tr,z0,z1 in S]
COVER=("Il connaissait\n*déjà *les *plans.",2.6,dict(size=118,y=860,maxw=960))
HOOKS=[("L'HISTOIRE DE LIAM",0.0,3.4,dict(size=52,y=640,stroke=6)),
("ÉPISODE 4 · Abonne-toi et like pour la suite",0.0,3.4,dict(size=44,y=1080,stroke=5,maxw=960)),
("*BIENTÔT.",53.2,54.3,dict(size=130,y=860,maxw=960)),
("CE QUI EXISTE DÉJÀ",54.5,64.4,dict(size=60,y=560,stroke=6)),
("CE QUE DIT LA BIBLE",64.7,72.6,dict(size=60,y=560,stroke=6)),
("PSAUME 127:1",66.1,72.6,dict(size=48,y=1580,stroke=5))]
CAPS=[(0.0,1.26,"Personne n'avait vu *ces *plans."),
(1.95,4.0,"Pourtant, mon patron les connaissait *par *cœur."),
(4.72,7.31,"Il m'a fallu *quarante *jours pour construire le premier corps."),
(7.89,10.46,"Je travaillais la nuit, *seul, au sous-sol d'Helion."),
(11.32,14.12,"Le quarante et unième matin, je l'ai montré à *Victor *Strand."),
(14.75,17.36,"Un corps *blanc, immobile, les yeux fermés."),
(18.15,19.35,"J'avais préparé un discours."),
(20.12,20.92,"Je n'en ai pas eu *besoin."),
(21.66,23.91,"Strand a fait le tour de la machine, *lentement."),
(24.52,25.97,"Il a posé la main *sur *son *épaule."),
(26.58,27.16,"Puis il a dit~:"),
(27.84,30.12,"« Le genou gauche. Tu as *inversé *deux *capteurs. »"),
(30.79,31.32,"Il avait *raison."),
(32.06,33.75,"Mais ces plans n'existaient que *dans *ma *tête..."),
(34.46,35.51,"et sur le mur de mon salon."),
(36.24,38.06,"J'ai demandé~: « Comment vous *le *savez~? »"),
(38.58,40.95,"Il a souri, comme un père fier de son fils."),
(41.54,42.82,"« Parce que moi aussi, Liam,"),
(43.17,43.91,"je fais *des *rêves. »"),
(44.53,46.69,"En partant, il s'est penché vers la machine."),
(47.22,48.40,"Il a *murmuré quelque chose."),
(49.03,49.45,"Pas à moi."),
(50.10,50.53,"*À *elle."),
(51.20,52.18,"Je n'ai entendu qu'un mot..."),
(54.30,55.56,"Ce qui existe déjà."),
(56.01,59.30,"En 2020, des chercheurs américains ont assemblé *les *premiers *robots *vivants,"),
(59.30,61.36,"avec des cellules *de *grenouille."),
(61.75,63.97,"Leur forme avait été dessinée *par *un *ordinateur."),
(64.48,65.36,"Ce que dit la Bible."),
(65.89,67.63,"« Si l'Éternel ne bâtit la maison,"),
(68.00,69.79,"Ceux qui la bâtissent travaillent *en *vain. »"),
(70.36,72.06,"Psaume~127, verset~1."),
(72.70,74.10,"Épisode~5, *jeudi."),
(74.63,76.43,"*Abonne-toi et *like pour la suite.")]
FINS=[("ÉPISODE 5\n*JEUDI",72.9,0,dict(size=96,y=880))]
BPM=72; STEP=0.5; PAT=[0,2,1,2,0,2,1,0]; PLUCK_FROM=2.2; PAD=1.35
PROG=[[62,65,69],[58,62,65],[60,64,67],[57,61,64]]; BASS=[38,34,36,33]
TRAP=0.05; TRAP_FROM=21.7
