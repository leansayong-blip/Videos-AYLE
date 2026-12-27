D="/home/claude/work/v104"; VO=0.3; END=91.5
X="/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
GRADE=("colorbalance=rs=0.0:gs=0.0:bs=0.03:rh=0.03,eq=contrast=1.06:saturation=0.97:brightness=0.0,vignette=PI/4.8,noise=alls=3:allf=t")
B=",eq=brightness=0.05:gamma=1.2"
T=[("u0",0,None,1.00,1.10,""),("u1",1.0,"fade",1.10,1.00,""),("u2",2.45,"fade",1.00,1.12,""),("u3",4.4,"fade",1.10,1.00,""),
("u4",6.3,"fadeblack",1.00,1.12,""),("u5",9.2,"fade",1.12,1.00,""),("u6",11.6,"fade",1.00,1.12,B),("u7",14.0,"fade",1.00,1.10,B),
("u24",18.3,"fade",1.10,1.00,""),
("u8",22.9,"fadeblack",1.00,1.12,""),("u10",25.0,"fade",1.12,1.00,""),("u11",28.5,"fade",1.00,1.12,B),("u9",32.8,"fade",1.10,1.00,""),("u12",35.7,"fade",1.00,1.12,""),
("u13",39.7,"fadeblack",1.00,1.10,""),("u14",42.1,"fade",1.10,1.00,""),("u15",45.9,"fade",1.00,1.12,""),("u16",48.9,"fade",1.12,1.00,""),("u17",52.4,"fade",1.00,1.12,B),
("u18",54.9,"fadeblack",1.00,1.12,""),("u19",58.3,"fade",1.12,1.00,""),("u25",61.5,"fade",1.00,1.12,""),
("u20",65.0,"fadeblack",1.00,1.12,B),("u26",67.8,"fade",1.10,1.00,B),("u21",70.1,"fade",1.00,1.12,B),("u22",72.9,"fade",1.12,1.00,""),("u23",75.3,"fade",1.00,1.12,""),
("u27",77.3,"fade",1.00,1.12,""),("u28",83.5,"fade",1.12,1.00,",eq=brightness=-0.08")]
SCENES=[(n,n,z0,z1,(T[i+1][1]-t if i+1<len(T) else None),tr,(0 if tr is None else 0.3),ex,"c") for i,(n,t,tr,z0,z1,ex) in enumerate(T)]
COVER=("Your *gas.\nYour *food.\nYour kids' *phones.",2.0,dict(size=100,y=820,maxw=1000))
c=dict(size=56,y=600,stroke=6); s=dict(size=50,y=600,stroke=6)
HOOKS=[("WE THE PEOPLE WEEKLY",0.0,4.2,dict(size=46,y=560,stroke=5)),
("1 · THE FARM BILL",6.4,11.5,c),("NOW LAW · SIGNED WED.",11.7,17.9,c),("COUNTRY OF ORIGIN · BEEF",18.4,22.6,s),
("2 · FOOD STAMPS",23.0,28.4,c),("STATES PAY BACK FRAUD",28.6,32.7,c),("EXECUTIVE ORDER · NOT A LAW",32.9,39.4,s),
("3 · YOUR RIGHT TO CARRY",39.8,45.8,s),("NEW YORK · PARK BAN",45.9,48.8,c),("NO DECISION YET",48.9,54.6,c),
("4 · YOUR PAYCHECK",55.0,58.2,c),("16 STATES · JAN. 1",58.3,61.4,c),("MICHIGAN · $13.73 → $15",61.5,64.8,s),
("5 · YOUR KIDS",65.1,69.9,c),("ALABAMA · APP STORES",70.0,75.2,c),("CHALLENGED IN COURT",75.3,77.2,c)]
CAPS=[(0.2,0.95,"Your *gas."),(1.19,1.81,"Your *food."),(2.24,3.21,"Your kids' *phones."),(4.21,5.51,"Here's what *changed this week."),
(6.11,6.45,"*One."),(6.91,8.46,"The *farm~bill is now *law."),(8.95,10.9,"The President signed it on *Wednesday,"),(10.95,13.2,"after the Senate passed it, *88~to~9."),
(13.72,16.83,"It makes *E15~gasoline legal all year round,"),(17.16,17.55,"*for~good."),(18.04,19.9,"And *foreign~beef must once again"),(19.95,21.98,"show its *country~of~origin at the store."),
(22.67,22.94,"*Two."),(23.5,24.16,"*Food~stamps."),(24.72,27.2,"The same day, an *executive~order"),(27.25,29.6,"told the Agriculture Department"),(29.65,32.09,"to make states *pay~back benefits lost to fraud."),
(32.5,35.01,"It orders an *end to self-certification."),(35.45,38.79,"States must verify *identity,\nand *immigration~status."),
(39.43,39.73,"*Three."),(40.2,41.22,"Your *right~to~carry."),(41.83,45.22,"In New York, carrying a gun\nin a *public~park is still *banned."),
(45.67,48.2,"Gun owners asked the *Supreme~Court to strike it down."),(48.67,49.59,"The *briefs are in."),(50.03,52.66,"The justices could look at it\nas soon as *January~8th."),(53.2,54.03,"*No~decision yet."),
(54.64,54.98,"*Four."),(55.4,56.12,"Your *paycheck."),(56.72,59.98,"On Friday, the *minimum~wage goes up in *16~states."),(60.37,64.04,"In Michigan, from *$13.73\nto *$15 an hour."),
(64.77,65.05,"*Five."),(65.55,66.21,"Your *kids."),(66.79,69.48,"In *Alabama, a new law is set to start Friday."),
(69.9,72.2,"App stores must *check~ages,"),(72.25,74.58,"and get a *parent's~consent\nbefore a minor downloads an app."),(75.02,76.3,"It's being *challenged in court."),
(77.05,77.53,"*Gas."),(77.91,78.34,"*Food."),(78.74,79.21,"*Guns."),(79.59,79.98,"*Pay."),(80.41,80.93,"*Parents."),(81.47,82.63,"*One~Constitution."),
(83.24,84.87,"So, which one hits home *for~you?"),(85.33,86.22,"Tell me in the *comments."),(86.5,88.3,"And *follow for next week's rundown.")]
FINS=[("Gas, food, guns,\npay or parents:\n*which *one~?",88.7,None,dict(size=80,y=960,font=X))]
BPM=92; STEP=0.5; PAT=[0,1,2,1,0,2,1,2]; PLUCK_FROM=4.0; PAD=1.0
PROG=[[50,53,57],[46,50,53],[48,52,55],[45,48,52]]; BASS=[26,22,24,21]
TRAP=0.04; TRAP_FROM=4.0
