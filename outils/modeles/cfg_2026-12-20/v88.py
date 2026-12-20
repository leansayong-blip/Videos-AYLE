D="/home/claude/work/v88"; VO=0.3; END=91.0
X="/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
GRADE=("colorbalance=rs=0.0:gs=0.0:bs=0.03:rh=0.03,eq=contrast=1.06:saturation=0.97:brightness=0.0,vignette=PI/4.8,noise=alls=3:allf=t")
B=",eq=brightness=0.05:gamma=1.2"
T=[("u0","GMCDmnG08X8",0,None,1.00,1.12,""),("u1","H0ZWsZwXQbo",4.2,"fade",1.10,1.22,B),("u2","MCWONeEXhC4",6.1,"fade",1.12,1.00,""),
("u3","RhbUv7-vJBU",10.4,"fade",1.00,1.10,""),("u4","RnfF8SXkzRw",12.8,"fade",1.00,1.12,B),("u5","tn57JI3CewI",16.4,"fade",1.12,1.00,""),
("u6","5HBpbWsdpck",20.2,"fadeblack",1.00,1.12,B),("u7","FOo_vxuJojA",22.25,"fade",1.00,1.12,""),("u8","8jGkxU-7fF0",25.6,"fade",1.10,1.00,B),
("u9","79u0CB2SN8g",27.9,"fade",1.00,1.14,B),("u10","8YVkyzsxUfc",30.1,"fade",1.00,1.12,B),("u11","inZjsGJeM-4",32.8,"fade",1.12,1.00,""),
("u12","SBN9x6Tecxs",36.7,"fadeblack",1.00,1.12,B),("u13","V12FTtOFhRk",39.2,"fade",1.00,1.10,""),("u14","IUvaoYbd2-g",42.2,"fade",1.12,1.00,B),
("u15","iAJtavX5H_8",45.05,"fade",1.00,1.14,B),
("u16","lp3jbK-jk8U",49.2,"fadeblack",1.00,1.10,B),("u17","phoEG7SinuM",51.2,"fade",1.10,1.00,""),("u18","1svnTpeM9D4",54.2,"fade",1.00,1.12,B),
("u19","ogQdCTIIohk",57.2,"fade",1.00,1.08,""),("u20","9i5eqBarv-k",58.75,"fade",1.00,1.12,""),
("u21","LjW3RlMZDwg",61.95,"fadeblack",1.00,1.10,""),("u22","CKSdGSrmHnQ",64.9,"fade",1.10,1.00,""),("u23","VtHK0R6sARg",67.9,"fade",1.00,1.12,""),
("u24","bswh789RNDw",70.8,"fade",1.00,1.12,""),("u25","QI6NLgN5XnM",74.3,"fade",1.10,1.00,""),
("u26","Ck7fJZQE0z0",76.3,"fade",1.00,1.14,""),("u27","C7Si9ZH0kDI",81.4,"fade",1.00,1.12,""),("u28","nZFVpmPUBjI",85.2,"fade",1.00,1.10,",eq=brightness=-0.08")]
PH={n:p for n,p,*_ in T}
SCENES=[(n,n,z0,z1,(T[i+1][2]-t if i+1<len(T) else None),tr,(0 if tr is None else 0.3),ex,"c") for i,(n,p,t,tr,z0,z1,ex) in enumerate(T)]
COVER=("The President\nsaid *no.\n*Congress *didn't.",2.0,dict(size=104,y=860,maxw=1000))
c=dict(size=56,y=600,stroke=6)
HOOKS=[("WE THE PEOPLE WEEKLY",0.0,4.0,dict(size=46,y=560,stroke=5)),
("1 · THE VETO OVERRIDE",4.3,10.3,c),("HOUSE 415-5 · SENATE 98-1",10.5,15.9,c),("NOW LAW",16.4,19.9,c),
("2 · YOUR MAGAZINES",20.3,27.7,c),("NEW JERSEY · 10-ROUND LIMIT",27.9,32.6,c),("CASE ACCEPTED · NO RULING YET",32.9,36.3,dict(size=50,y=600,stroke=6)),
("3 · FAITH IN THE CLASSROOM",36.8,44.9,dict(size=52,y=600,stroke=6)),("LAWS STAY · NO PRECEDENT",45.1,48.8,dict(size=54,y=600,stroke=6)),
("4 · YOUR NEXT CAR",49.3,57.1,c),("PASSED · NOT SIGNED (SUN.)",57.3,61.6,dict(size=54,y=600,stroke=6)),
("5 · FARM BILL · 88-9",62.1,74.2,c),("PASSED · NOT SIGNED (SUN.)",74.4,76.1,dict(size=54,y=600,stroke=6))]
CAPS=[(1.8,3.45,"Congress made it *law *anyway."),
(4.02,5.35,"One. *The *veto."),(5.86,9.77,"On Thursday, the House voted *415~to~5 to override it."),
(10.24,12.22,"The Senate, *98~to~1."),
(12.65,15.89,"The new law lets victims and state attorneys general *go~to~court,"),
(16.2,19.41,"to force the release of more *federal~files on Jeffrey Epstein."),
(20.07,21.6,"Two. Your *magazines."),
(22.07,24.9,"On Wednesday, the *Supreme~Court agreed to decide"),(24.95,27.35,"if states can ban *large-capacity magazines."),
(27.68,29.52,"New Jersey stops you at *ten~rounds."),(29.87,32.24,"A federal appeals court *struck that limit down."),
(32.62,35.87,"Now the justices will say how far the *Second~Amendment goes."),
(36.59,38.5,"Three. *Faith in the classroom."),
(39.0,41.6,"On Monday, the Court *refused to hear challenges"),(41.65,44.48,"to the *Ten~Commandments laws in Texas and Louisiana."),
(44.84,46.14,"The laws *stay in effect."),(46.51,48.25,"But that sets *no national precedent."),
(49.02,50.55,"Four. Your *next~car."),
(51.01,53.6,"Congress passed a bill to *ban the sale"),(53.65,56.7,"of connected vehicles tied to *China, for at least 15 years."),
(56.99,58.06,"It is *not law yet."),(58.47,61.13,"As of Sunday, it was waiting for the President's *signature."),
(61.84,64.15,"Five. Your *food, and your *fuel."),
(64.65,67.29,"The *farm~bill cleared the Senate, 88~to~9."),
(67.67,70.29,"It would allow *E15~gasoline all year,"),(70.58,73.76,"and delay a *food~stamp bill headed for the states by two years."),
(74.1,75.26,"It needs a *signature, too."),
(76.12,76.95,"A *veto."),(77.11,78.0,"A *gun~case."),(78.24,79.0,"A *classroom."),(79.29,79.95,"A *car."),(80.24,80.85,"A *farm."),
(81.2,82.4,"*One~Constitution."),
(82.84,84.6,"So, which one hits home *for~you?"),(85.03,85.95,"Tell me in the *comments."),(86.27,87.86,"And *follow for next week's rundown.")]
FINS=[("Veto, guns, faith,\ncar or farm:\n*which *one~?",88.0,None,dict(size=80,y=960,font=X))]
BPM=88; STEP=0.5; PAT=[0,2,1,2,0,2,1,0]; PLUCK_FROM=4.0; PAD=1.0
PROG=[[57,60,64],[55,59,62],[53,57,60],[52,56,59]]; BASS=[33,31,29,28]
TRAP=0.045; TRAP_FROM=4.0
