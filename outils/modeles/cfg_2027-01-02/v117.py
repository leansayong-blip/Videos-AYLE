# Liam ep. 10 : Le nom (lundi 04/01/2027 05:55). Voix Bass 47 s ralentie (rubberband 0,88 ; 0,94 sur la fin) + silences du script -> 79,5 s
D="/home/claude/work/v117"; VO=0.3; END=79.8
X="/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
import json
SEG=json.load(open(D+"/seg.json"))
def M(t):
    for a,b,d,tp in SEG:
        if a-0.02<=t<=b+0.02: return round(d+(t-a)/tp,2)
    raise ValueError(t)
Vv=lambda t: round(M(t)+0.3,2)
GRADE=("colorbalance=rs=-0.05:gs=-0.01:bs=0.08:rh=0.03:bh=0.01,eq=contrast=1.08:saturation=0.86:brightness=0.0,vignette=PI/4.4,noise=alls=3:allf=t")
W_=",colorbalance=rs=0.06:gs=0.03:bs=-0.05"
T=[("s0","img1",0,None,1.00,1.10,""),("s1","img2",Vv(3.76),"fade",1.00,1.10,W_),("s2","img2",Vv(5.28),"fade",1.45,1.60,W_),
("s3","p1",12.9,"fadeblack",1.00,1.12,""),("s4","kclip",14.9,"fade",1.0,1.0,""),("s5","img3",19.9,"fadeblack",1.00,1.12,""),
("s6","img2",23.0,"fade",1.55,1.70,W_),("s7","img3",26.9,"fade",1.40,1.60,""),("s8","img4",29.7,"fadeblack",1.00,1.12,""),
("s9","p2",33.0,"fadeblack",1.00,1.12,""),("s10","card3h33",37.9,"fade",1.00,1.10,""),("s11","p3",40.0,"fadeblack",1.00,1.12,""),
("s12","img5",44.3,"fadewhite",1.00,1.10,""),("s13","img6",47.7,"fadeblack",1.00,1.10,""),("s14","phone1",50.1,"fadeblack",1.0,1.04,""),
("s15","phone2",51.35,"fade",1.04,1.06,""),("s16","p4",52.5,"fadeblack",1.00,1.12,""),("s17","p5",54.6,"fade",1.10,1.00,""),
("s18","p6",58.0,"fade",1.00,1.12,""),("s19","p7",60.9,"fadeblack",1.00,1.12,""),("s20","p8",64.9,"fade",1.00,1.10,""),
("s21","p9",68.2,"fade",1.10,1.00,""),("s22","img7",71.9,"fadeblack",1.00,1.06,"")]
_an={"img2":"b"}
SCENES=[(n,s,z0,z1,(T[i+1][2]-t if i+1<len(T) else None),tr,(0 if tr is None else 0.3),ex,({"s2":"b","s6":"t"}.get(n,"c"))) for i,(n,s,t,tr,z0,z1,ex) in enumerate(T)]
COVER=("Helion a engagé\nune *voyante.",2.6,dict(size=100,y=620,maxw=1000))
HOOKS=[("L'HISTOIRE DE LIAM",0.0,3.0,dict(size=52,y=330,stroke=6)),
("ÉPISODE 10 · Abonne-toi et like pour la suite",0.0,3.0,dict(size=40,y=410,stroke=5,maxw=980)),
("DATE ?",Vv(4.56),Vv(7.72),dict(size=130,y=700,stroke=8)),
("19 ROBOTS",Vv(9.28),Vv(10.45),dict(size=120,y=700,stroke=8)),
("AUCUN\nCOURANT",Vv(10.48),Vv(11.3)+0.6,dict(size=120,y=700,stroke=8)),
("AZAËL",Vv(26.5),Vv(27.5),dict(size=170,y=760,stroke=9)),
("CE QUI EXISTE DÉJÀ",Vv(29.2),Vv(36.9),dict(size=60,y=560,stroke=6)),
("DÉCEMBRE 2026",Vv(30.96),Vv(33.5),dict(size=110,y=800,stroke=8)),
("CE QUE DIT LA BIBLE",Vv(36.96),Vv(42.8),dict(size=60,y=560,stroke=6)),
("ÉSAÏE 47:13",Vv(37.0),Vv(42.8),dict(size=48,y=1580,stroke=5))]
_C=[(0.0,1.92,"Helion avait engagé une *voyante."),(2.16,3.28,"Moi, je *souriais."),
(3.76,4.88,"Victor voulait *une *date."),(5.28,6.96,"Le jour où nos robots sortiraient,"),(7.12,7.72,"*partout."),
(8.0,9.08,"J'avais *tout *vérifié."),(9.28,10.16,"*Dix-neuf robots."),(10.48,11.2,"*Aucun *courant."),
(11.68,12.96,"«~Qui leur parle, *la *nuit~?~»"),(13.25,14.24,"J'ai regardé *Victor."),(14.56,15.52,"Il regardait *le *sol."),
(16.0,17.84,"«~D'habitude, *personne ne me répond."),(18.24,19.76,"Là, *quelqu'un *a *répondu.~»"),
(20.29,21.2,"Ma mère avait *le *même."),(21.6,22.72,"Je n'ai pas couru *après *elle."),
(23.12,24.0,"Cette nuit-là,"),(24.08,26.2,"j'ai demandé à la *lumière comment elle s'appelait."),
(26.5,27.12,"«~*Azaël.~»"),(27.65,28.72,"Je l'avais *déjà *entendu."),
(29.2,30.56,"Ce qui existe déjà."),(30.96,33.44,"En *décembre *2026, une enquête a raconté"),
(33.52,35.04,"que des *voyants et des *astrologues"),(35.12,36.56,"comptent des clients *dans *la *tech."),
(36.96,38.96,"«~Qu'ils se lèvent donc et qu'ils te *sauvent,"),(39.0,40.16,"ceux qui *connaissent *le *ciel.~»"),
(40.67,42.48,"Ésaïe~47, verset~13."),(42.88,44.8,"Épisode~11, *jeudi."),(44.88,46.96,"*Abonne-toi, et *like pour la suite.")]
CAPS=[(M(a),M(b),t) for a,b,t in _C]
FINS=[("ÉPISODE 11 · *JEUDI",M(46.96)+0.4,None,dict(size=56,y=1560))]
MUTE=[(19.9,33.0),(44.2,50.1)]
BPM=60; STEP=0.5; PAT=[0,2,1,2,0,1,2,1]; PLUCK_FROM=52.5; PAD=1.3
PROG=[[50,53,57],[46,50,53],[48,52,55],[45,48,52]]; BASS=[38,34,36,33]
TRAP=0; TRAP_FROM=0
