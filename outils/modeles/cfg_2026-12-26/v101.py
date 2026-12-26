# We The People Weekly France n°4 (dimanche 27/12 19:00) : ce qui change au 1er janvier 2027. Voix Bass 69,4 s
D="/home/claude/work/v101"; VO=0.3; END=72.0
X="/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
V_=lambda t: round(t+0.3,2)
GRADE=("colorbalance=rs=0.02:bs=0.02,eq=contrast=1.07:saturation=0.92,vignette=PI/5")
L=",eq=gamma=1.2:brightness=0.03"
T=[("f0","f0",0,None,1.00,1.10,""),("f1","f1",V_(1.1),"fade",1.10,1.00,""),("f2","f2",V_(4.9),"fade",1.00,1.12,""),
("f3","f3",V_(7.4),"fadeblack",1.00,1.12,""),("f4","f4",V_(11.6),"fade",1.10,1.00,""),("f5","f5",V_(16.5),"fade",1.00,1.12,""),
("f6","f6",V_(19.9),"fadeblack",1.00,1.14,""),("f7","f7",V_(25.6),"fadeblack",1.10,1.00,""),("f8","f8",V_(30.0),"fade",1.00,1.14,L),
("f9","f9",V_(34.9),"fadeblack",1.00,1.12,""),("f10","f10",V_(40.4),"fade",1.10,1.00,""),("f11","f11",V_(43.6),"fadeblack",1.00,1.12,""),
("f12","f12",V_(50.6),"fade",1.10,1.00,""),("f13","f13",V_(56.5),"fadeblack",1.00,1.12,L),("f15","f15",V_(64.2),"fade",1.00,1.12,"")]
SCENES=[(n,s,z0,z1,(T[i+1][2]-t if i+1<len(T) else None),tr,(0 if tr is None else 0.3),ex,"c") for i,(n,s,t,tr,z0,z1,ex) in enumerate(T)]
COVER=("1er janvier :\nce qui va te\n*coûter *plus",1.3,dict(size=104,y=700,maxw=1000))
H=dict(size=96,y=640,stroke=7)
HOOKS=[("1 · LE BUDGET 2027",V_(7.06),V_(11.5),dict(size=72,y=640,stroke=6)),
("CONSEIL\nCONSTITUTIONNEL\nsaisi le 21/12",V_(11.76),V_(19.7),dict(size=80,y=620,stroke=6)),
("2 · LETTRE VERTE\n1,52 € → *1,67 €",V_(20.03),V_(25.5),dict(size=88,y=640,stroke=7)),
("3 · GAZ *+3,9 %",V_(25.73),V_(30.0),H),("≈ *+12 € en janvier",V_(30.16),V_(34.8),dict(size=84,y=640,stroke=7)),
("4 · DENTAIRE\n60 % → *50 %",V_(35.05),V_(40.4),H),("MÉDICAMENTS\n30 % → *15 %",V_(40.6),V_(43.6),H),
("5 · NOUVEAUX\nRETRAITÉS",V_(43.76),V_(50.6),H),("*7 000 € brut / an\nsans baisse",V_(50.81),V_(56.4),dict(size=84,y=640,stroke=7)),
("6 · MALUS AUTO\ndès *103 g CO₂/km",V_(56.68),V_(64.1),dict(size=84,y=640,stroke=7))]
CAPS=[(0.0,0.94,"Le *premier *janvier,"),(1.16,2.12,"tu vas *payer *plus."),(2.45,4.51,"Ton *courrier, ton *gaz, tes *soins."),
(5.06,5.8,"Voici la semaine,"),(6.05,6.56,"en *six *points."),(7.06,7.23,"*Un."),(7.7,8.89,"Le *budget *2027."),
(9.3,11.35,"Il est adopté, mais *pas *encore *en *vigueur."),(11.76,14.67,"Le *Conseil *constitutionnel a été saisi le *21~décembre."),
(14.99,16.23,"Il a *un *mois pour trancher."),(16.66,17.51,"Avant sa décision,"),(17.82,19.54,"la loi ne peut pas être *promulguée."),
(20.03,20.28,"*Deux."),(20.71,21.29,"Le *timbre."),(21.67,25.09,"La lettre verte passe de 1,52~€ à *1,67~€."),
(25.73,25.99,"*Trois."),(26.41,26.95,"Le *gaz."),(27.35,29.7,"Le prix repère monte de *3,9~%."),
(30.16,32.47,"Environ *douze *euros de plus sur la facture de janvier."),(32.92,34.61,"Les contrats à *prix *fixe ne bougent pas."),
(35.05,35.37,"*Quatre."),(35.79,36.25,"Ta *santé."),(36.69,40.18,"Les soins dentaires seront remboursés à *50~%, au lieu de 60."),
(40.6,42.46,"Certains médicaments, à *15~%,"),(42.69,43.34,"au lieu de 30."),(43.76,44.2,"*Cinq."),(44.56,45.45,"Les *nouveaux *retraités."),
(45.85,50.47,"Si ta première pension part à partir du 1er~janvier, entre l'âge légal et *67~ans,"),
(50.81,54.07,"tu peux gagner *7~000~€ bruts par an sans toucher à ta retraite."),(54.49,54.82,"Au-delà,"),(55.13,56.27,"*la *moitié est retirée."),
(56.68,57.14,"*Six."),(57.5,58.11,"La *voiture."),(58.5,60.23,"Le *malus écologique commence plus tôt~:"),
(60.59,63.98,"dès *103~grammes de CO2 par kilomètre, contre 108 avant."),(64.42,66.37,"*Abonne-toi pour suivre ce qui change chez toi."),
(66.74,67.63,"Et dis-moi en commentaire~:")]
FINS=[("Laquelle va te\n*coûter *le *plus ?",67.9,None,dict(size=88,y=1000,font=X))]
BPM=86; STEP=0.5; PAT=[0,2,1,2,0,1,2,1]; PLUCK_FROM=7.0; PAD=0.9
PROG=[[55,59,62],[52,55,59],[48,52,55],[50,54,57]]; BASS=[31,28,36,38]
TRAP=0.045; TRAP_FROM=7.0
