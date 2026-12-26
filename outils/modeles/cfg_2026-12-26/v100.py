# Liam ep. 8 : Le premier hopital (lundi 28/12 05:55). Voix Bass 98,1 s + 1,2 s de silence apres « Noe ne respirait plus » (33,45 s)
D="/home/claude/work/v100"; VO=0.3; END=102.0
X="/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
S=lambda t: t+(1.2 if t>33.45 else 0.0)   # temps voix d'origine -> temps voix avec silence
V_=lambda t: round(S(t)+0.3,2)             # -> temps video
GRADE=("colorbalance=rs=-0.04:gs=-0.01:bs=0.07:rh=0.03:bh=0.01,eq=contrast=1.1:saturation=0.85:brightness=0.0,vignette=PI/4.4")
L=",eq=gamma=1.3:brightness=0.04"
W=",colorbalance=rs=0.08:gs=0.03:bs=-0.06,eq=saturation=0.8"   # souvenir chaud
T=[("s0","kface",0,None,1.00,1.08,""),("s1","kmere",V_(2.0),"fade",1.00,1.10,W),("s2","p1",V_(3.6),"fade",1.10,1.00,W),
("s3","p2",V_(5.5),"fadeblack",1.00,1.12,W),("s4","p3",V_(8.3),"fadeblack",1.00,1.14,""),("s5","p4",V_(11.9),"fade",1.10,1.00,L),
("s6","p5",V_(14.1),"fade",1.00,1.12,L),("s7","kneige",V_(17.9),"fadeblack",1.00,1.12,""),("s8","p6",V_(23.4),"fade",1.10,1.00,""),
("s9","p7",V_(25.85),"fade",1.00,1.14,L),("s10","kl",V_(27.15),"fade",1.0,1.0,""),("s11","p8",V_(31.8),"fadeblack",1.00,1.10,""),
("s12","p9",V_(33.6),"fadeblack",1.00,1.12,""),("s13","p10",V_(40.1),"fadewhite",1.00,1.12,""),("s14","p11",V_(43.9),"fadeblack",1.00,1.12,L),
("s15","klea",V_(47.3),"fade",1.00,1.10,""),("s16","p12",V_(53.2),"fadeblack",1.10,1.00,L),("s17","kecran",V_(56.2),"fade",1.00,1.12,""),
("s18","p13",V_(62.3),"fade",1.00,1.12,""),("s19","kliam",V_(65.4),"fade",1.12,1.00,""),("s20","p14",V_(70.6),"fadeblack",1.00,1.12,L),
("s21","card1",V_(79.0),"fade",1.0,1.0,""),("s22","p15",V_(83.8),"fadeblack",1.00,1.12,",eq=saturation=0.6"),("s23","card2",V_(94.0),"fadeblack",1.0,1.0,"")]
SCENES=[(n,s,z0,z1,(T[i+1][2]-t if i+1<len(T) else None),tr,(0 if tr is None else 0.3),ex,"c") for i,(n,s,t,tr,z0,z1,ex) in enumerate(T)]
COVER=("Il s'est levé\n*avant *l'alarme.",2.2,dict(size=100,y=1120,maxw=1000))
HOOKS=[("L'HISTOIRE DE LIAM",0.0,3.0,dict(size=52,y=330,stroke=6)),
("ÉPISODE 8 · Abonne-toi et like pour la suite",0.0,3.0,dict(size=44,y=1345,stroke=5,maxw=980)),
("NEIGE",V_(18.15),V_(19.9),dict(size=120,y=640,stroke=8)),
("2 H 14",V_(26.07),V_(27.3),dict(size=130,y=640,stroke=8)),
("40 SECONDES\nAVANT",V_(50.23),V_(51.8),dict(size=100,y=640,stroke=7)),
("CE QUI EXISTE DÉJÀ",V_(70.79),V_(83.6),dict(size=60,y=560,stroke=6)),
("− 26 %",V_(80.44),V_(83.6),dict(size=150,y=860,stroke=8)),
("CE QUE DIT LA BIBLE",V_(83.96),V_(93.9),dict(size=60,y=560,stroke=6)),
("MATTHIEU 24:24",V_(85.4),V_(93.9),dict(size=48,y=1580,stroke=5))]
_C=[(0.0,2.04,"Ma mère est morte dans *un *couloir *d'hôpital."),(2.67,2.98,"*Une *nuit."),(3.79,4.84,"Personne ne *la *regardait."),
(5.66,6.26,"J'avais *treize *ans."),(6.9,7.96,"Léa, *cinq."),(8.47,11.19,"C'est pour ça que j'ai construit une machine *qui *ne *dort *jamais."),
(12.09,13.85,"Trois semaines après la signature d'*Ejay,"),(14.28,16.39,"le premier corps est entré dans *un *vrai *hôpital."),
(16.95,17.5,"Chez les *enfants."),(18.15,19.5,"Ils l'ont appelé *Neige."),(20.14,21.11,"*Noé, sept ans,"),
(21.55,22.85,"disait qu'il avait *les *mains *froides."),(23.6,24.14,"Cette nuit-là,"),(24.52,25.47,"Léa était *de *garde."),
(26.07,26.94,"À *deux *heures *quatorze,"),(27.27,28.04,"Neige *s'est *levé."),(28.66,29.84,"Il a traversé le couloir."),
(30.26,31.19,"Il est entré *chez *Noé."),(31.98,33.04,"Noé *ne *respirait *plus."),
(33.81,35.17,"Neige l'a tourné *sur *le *côté."),(35.7,36.77,"Il a dégagé *sa *gorge."),(37.24,38.05,"Il ne l'a *pas *lâché."),
(38.83,39.69,"Puis *l'alarme a sonné."),(40.31,41.12,"Noé a *toussé."),(41.54,42.12,"Il a *pleuré."),(42.74,43.32,"Il était *vivant."),
(44.12,45.58,"Au matin, *Léa m'a appelé."),(46.07,46.84,"Sa voix *tremblait."),(47.54,49.69,"«~Liam, il s'est levé *avant *l'alarme."),
(50.23,51.23,"*Quarante *secondes avant."),(51.88,52.61,"*Comment *il *savait~?~»"),(53.43,54.42,"Je n'avais *pas *de *réponse."),
(54.94,55.67,"Je n'en ai *pas *cherché."),(56.4,56.89,"Le soir,"),(57.19,59.02,"le monde entier *fêtait notre robot."),
(59.52,62.04,"Sur tous les écrans, Noé tenait *la *main de Neige."),(62.48,63.6,"On m'a poussé *sur *la *scène."),
(63.7,64.99,"Les gens *applaudissaient."),(65.59,67.01,"J'aurais pu poser *la *question de Léa."),(67.69,68.14,"J'ai *souri."),
(68.85,69.95,"Et je me suis laissé *applaudir."),(70.79,72.02,"Ce qui existe déjà."),(72.7,74.26,"En *2024, au *Canada,"),
(74.62,78.54,"un hôpital a publié les résultats d'une IA qui surveille les patients *en *continu."),(79.17,80.14,"Dans le service étudié,"),
(80.44,83.32,"les *décès *inattendus ont baissé de *26~%."),(83.96,84.89,"Ce que dit la Bible."),
(85.47,87.59,"«~Ils feront de *grands *prodiges et des *miracles,"),(87.91,90.05,"au point de *séduire, s'il était possible,"),
(90.32,91.12,"*même *les *élus.~»"),(91.71,93.58,"Matthieu~24, verset~24."),(94.23,95.67,"Épisode~9, *jeudi."),
(96.09,98.08,"*Abonne-toi, et *like pour la suite.")]
CAPS=[(round(S(a),2),round(S(b),2),t) for a,b,t in _C]
FINS=[("ÉPISODE 9\n*JEUDI",round(S(94.3),2),None,dict(size=96,y=880))]
BPM=66; STEP=0.5; PAT=[0,1,2,1,0,2,1,2]; PLUCK_FROM=3.0; PAD=1.4
PROG=[[52,55,59],[48,52,55],[50,53,57],[47,50,54]]; BASS=[40,36,38,35]
TRAP=0; TRAP_FROM=0
