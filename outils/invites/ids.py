# ids.py cle=postId ... : note les posts programmes ; heure=... pour changer un creneau
import json,sys
p='/home/claude/pv/cal.json';C=json.load(open(p))
for a in sys.argv[1:]:
    k,v=a.split('=')
    for c in C:
        if c['cle']==k:
            if v[:2]=='20': c['quand']=v
            else: c['postId']=v;c['statut']='PROGRAMME'
for c in C:
    if c['quand'] in('2027-01-04T12:15:00+01:00','2027-01-11T12:15:00+01:00'): c['quand']=c['quand'].replace('12:15','12:00')
json.dump(C,open(p,'w'),indent=1);open('/home/claude/videos-ayle/planning/invites_calendrier.json','w').write(json.dumps(C,indent=1));print(sum(c['statut']=='PROGRAMME' for c in C),'/',len(C))
