# Humour hommes : les cadeaux de Noel
D="/home/claude/work/v92"; VO=0.3; END=29.6
X="/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
GRADE=("colorbalance=rs=0.03:gs=0.01:bs=0.0:rh=0.04:gh=0.01,eq=contrast=1.06:saturation=1.05:brightness=0.0,vignette=PI/5,noise=alls=3:allf=t")
B=",eq=brightness=0.06:gamma=1.35"
T=[("h0","cdQ85Rb4SV8",0,None,1.00,1.12,",eq=brightness=0.04:gamma=1.2"),("h1","BVqlunjw5Qk",2.65,"fade",1.10,1.00,B),("h2","RMoAB6kn0lw",5.2,"fade",1.00,1.14,""),
("h3","f8fO4BUL3mY",7.25,"fade",1.00,1.12,B),("h4","5itE3YjbHbs",9.65,"fade",1.12,1.00,""),("h5","ZC9GARkO-po",10.9,"fadewhite",1.00,1.25,B),
("h6","3SBavF0odNw",13.8,"fade",1.00,1.14,""),("h7","AtMQf2ZUjIA",15.2,"fade",1.10,1.00,""),("h8","2oQ7ryQVu34",17.4,"fade",1.00,1.12,B),
("h9","3_QVPwjd1xg",19.0,"fade",1.00,1.12,""),("h10","AXQB5I46tso",21.1,"fadewhite",1.35,1.5,B),("h11","X_DoAwXXJP0",22.05,"fade",1.15,1.45,""),
("h12","Hia1xEsLzJU",26.0,"fade",1.00,1.12,B)]
PH={n:p for n,p,*_ in T}
SCENES=[(n,n,z0,z1,(T[i+1][2]-t if i+1<len(T) else None),tr,(0 if tr is None else 0.2),ex,("b" if n=="h10" else "c")) for i,(n,p,t,tr,z0,z1,ex) in enumerate(T)]
COVER=("Les cadeaux~?\n« On a le\n*temps.~»",2.6,dict(size=126,y=860,maxw=1000))
K=dict(size=92,y=560)
HOOKS=[("*1er *décembre",2.75,5.0,K),("*10 *décembre",5.25,7.1,K),("*20 *décembre",7.3,9.65,K),("*24 *décembre\n18~h~40",10.95,17.3,K),("*Minuit",19.05,21.0,K)]
CAPS=[(2.45,4.6,"Ça, c'est *lui, le 1er décembre."),
(6.0,6.6,"« *Large.~»"),(7.84,8.96,"« T'inquiète, j'ai *une~idée.~»"),(9.41,10.3,"Il n'a *pas d'idée."),
(12.76,13.5,"Il *court."),(13.56,14.8,"Les magasins *ferment."),
(14.96,15.6,"La *vendeuse~:"),(15.98,16.95,"« Il nous reste *ça.~»"),(17.17,17.7,"Lui~:"),(17.95,18.65,"« *Parfait.~»"),
(19.52,20.7,"J'ouvre mon *cadeau."),(20.84,21.72,"Une *poêle."),
(21.8,23.1,"Et lui, *très~fier~:"),(23.44,24.2,"« Attends..."),(24.32,25.75,"elle est *antiadhésive.~»")]
FINS=[("Tague celui qui n'a\n*encore *rien *acheté.",26.0,None,dict(size=78,y=1330,font=X))]
BPM=94; STEP=0.5; PAT=[0,2,1,2]; PLUCK_FROM=0.2; PAD=0.7
PROG=[[53,57,60],[50,53,57],[58,62,65],[48,52,55]]; BASS=[29,38,34,36]
TRAP=0.13; TRAP_FROM=2.6
