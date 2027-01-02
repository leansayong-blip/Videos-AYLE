import json,datetime as D
days=[D.date(2027,1,3)+D.timedelta(i) for i in range(9)]
V=['ej03/s2','ej02/s1','sh01/s1','ej02/s4','ej03/full','ej02/s3','sh01/full','ej02/full','ej03/s1','ej02/s5','ej02/s2']
rot=dict(fr=0,en=2,es=4,pt=6,zh=8,ja=10);Q={}
for l,r in rot.items():
    q=V[r:]+V[:r]
    if l in('zh','ja'): q=['sh01/s1' if l=='zh' else 'ej03/s2']+[x for x in q if x!=('sh01/s1' if l=='zh' else 'ej03/s2')]+['ej01/v']
    Q[l]=q
base={'07:15':'zh','08:30':'ja','12:15':'fr','15:00':'es','17:15':'pt','22:15':'en'}
S=[]
for d in days:
    for h,l in base.items(): S.append([d,h,l])
ex={'23:15':['ja','zh','ja','zh','ja','zh','es','pt','en'],'19:45':['fr','pt','es','en',None,None,'fr',None,None]}
for h,L in ex.items():
    for d,l in zip(days,L):
        if l: assert not(h=='19:45' and d.weekday()==3);S.append([d,h,l])
S.sort(key=lambda x:(x[0],x[1]))
# choix : premiere video de la file de la langue dont le contenu n'est pas deja sorti ce jour-la
used={};C=[]
for d,h,l in S:
    u=used.setdefault(d,[]);q=Q[l];c=min(q,key=lambda v:(u.count(v)*3+q.index(v)*.4));q.remove(c);u.append(c);C.append(dict(quand=f'{d}T{h}:00+01:00',cle=f"{c.split('/')[0]}/{l}/{c.split('/')[1]}",postId='',statut='a programmer'))
assert not any(Q.values());json.dump(C,open('cal.json','w'),indent=1);print(len(C))
j='lun mar mer jeu ven sam dim'.split()
for d in days: print(j[d.weekday()],d.strftime('%d/%m'),' | '.join(c['quand'][11:16]+' '+c['cle'] for c in C if c['quand'][:10]==str(d)))
