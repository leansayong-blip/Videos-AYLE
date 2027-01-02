import json,re,os
J=os.environ['JOB'];import sys;sys.path.insert(0,J);from conf import *
W=[[t,w] for t,w in json.load(open(J+'/w.json'))]
n=lambda s:re.sub(r"[^a-z0-9']",'',s.lower())
R=[];k=0
for L in open(J+'/rows.txt',encoding='utf-8'):
    L=L.rstrip('\n')
    if not L.strip() or L[0]=='#': continue
    c=[x.strip() for x in L.split('|')];assert len(c)==6,(len(c),L)
    join=c[0].startswith('&');en=c[0].lstrip('& ').split();ts=[]
    for w in en:
        g=n(W[k][1]);x=n(w)
        if g!=x and (x,g) not in {('new','you'),("can't",'can'),('new','new')}: raise SystemExit(f'ecart {k} {W[k]} / {w} : {L[:60]}')
        ts.append(W[k][0]);k+=1
    R.append(dict(s=ts[0],last=ts[-1],join=join,en=list(zip(ts,en)),fr=c[1],pt=c[2],zh=c[3],es=c[4],ja=c[5]))
assert k==len(W),(k,len(W))
for i,r in enumerate(R):
    nx=R[i+1]['s'] if i+1<len(R) else DUR
    r['e']=min(nx,r['last']+1.3);r['nx']=nx
if __name__=='__main__':
    print(len(R));
    for r in R: print(round(r['s'],2),round(r['nx']-r['s'],1),r['fr'])
