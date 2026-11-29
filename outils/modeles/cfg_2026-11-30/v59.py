import sys; sys.path.insert(0,'/home/claude/work'); from mkcaps import caps
D="/home/claude/work/v59"; VO=0.3; END=73.6
GRADE=("colorbalance=rs=0.02:gs=0.0:bs=0.03,eq=contrast=1.07:saturation=1.05:brightness=0.0,vignette=PI/5.5,noise=alls=3:allf=t")
SCENES=[("s0","cap",1.00,1.08,4.4,None,0,",eq=gamma=1.05","c"),
("s1","flag",1.00,1.12,2.6,"fade",0.3,"","c"),
("s2","scotus",1.00,1.14,7.0,"fade",0.4,"","c"),
("s3","justice",1.15,1.00,6.9,"fade",0.4,"","c"),
("s4","plane",1.00,1.15,5.5,"fade",0.4,"","c"),
("s5","alaska",1.12,1.00,5.8,"fade",0.4,"","t"),
("s6","gavel",1.00,1.15,3.6,"fade",0.3,"","c"),
("s7","tower",1.00,1.15,8.2,"fade",0.4,"","c"),
("s8","lines",1.15,1.00,8.8,"fade",0.4,"","c"),
("s9","wh",1.00,1.15,8.6,"fade",0.4,"","c"),
("s10","cap2",1.12,1.00,6.2,"fade",0.4,"","c"),
("s11","flag2",1.00,1.15,None,"fade",0.5,"","c")]
COVER=("Your *rights\nare on the\n*docket",3.0,dict(size=104,y=880,maxw=960))
HOOKS=[("WE THE PEOPLE WEEKLY",0.0,4.2,dict(size=46,y=1240,stroke=5,maxw=960)),
("1 · SECOND AMENDMENT\nARGUED WEDNESDAY",4.7,20.4,dict(size=52,y=600,stroke=6,maxw=960)),
("2 · YOUR PROPERTY\nEIGHTH AMENDMENT CASE",21.0,35.3,dict(size=52,y=600,stroke=6,maxw=960)),
("3 · PERMITTING BILL\nSENATE 62-33 · NOT LAW YET",35.9,52.1,dict(size=50,y=600,stroke=6,maxw=960)),
("4 · EXECUTIVE ORDER\nCONTRACTORS & CONGRESS",52.9,67.2,dict(size=50,y=600,stroke=6,maxw=960))]
SEGS=[(0.0,1.83,"Your *rights are on the *docket this week."),
(2.30,3.72,"Here's what's happening in *Washington."),
(4.44,4.74,"One."),
(5.21,6.16,"The *Second *Amendment."),
(6.75,13.01,"On Wednesday, the *Supreme *Court hears a challenge to *assault *weapons *bans in Cook County, Illinois, and in Connecticut."),
(13.49,14.00,"The question:"),
(14.38,17.59,"can a state *ban some of the most *popular *rifles in America?"),
(18.04,19.94,"A ruling is expected by *next *summer."),
(20.69,20.97,"Two."),
(21.42,22.16,"Your *property."),
(22.72,25.95,"The Court is also taking up the case of an *Alaska *bush *pilot."),
(26.37,32.12,"The state *seized his *$95,000 *plane after a passenger brought beer into a dry village."),
(32.53,34.87,"Is that an *excessive *fine under the *Eighth *Amendment?"),
(35.62,35.90,"Three."),
(36.35,37.50,"Building in *America."),
(38.01,45.08,"The Senate passed a *permitting *reform bill, *62-33, to speed up approvals for energy and infrastructure projects."),
(45.44,48.00,"Critics say it weakens *environmental *protections."),
(48.41,50.26,"The *House is expected to vote *this *week."),
(50.68,51.72,"It is *not *law *yet."),
(52.58,52.87,"Four."),
(53.29,54.46,"*Checks *and *balances."),
(54.97,62.09,"An *executive *order signed November 20th requires *federal *contractors to tell the White House when *Congress asks them for information."),
(62.49,64.54,"Supporters call it *executive *privilege."),
(64.92,66.86,"Critics call it a *limit *on *oversight."),
(67.36,68.61,"Which one matters *most to you?"),
(69.08,71.79,"Tell us in the *comments, and *follow for next Monday's recap.")]
CAPS=caps(SEGS)
FINS=[]; BPM=84; STEP=0.5; PAT=[0,2,1,2,0,2,1,0]; PLUCK_FROM=4.4; PAD=0.9
PROG=[[57,60,64],[53,57,60],[48,52,55],[55,59,62]]; BASS=[33,29,24,31]
TRAP=0.05; TRAP_FROM=4.7
