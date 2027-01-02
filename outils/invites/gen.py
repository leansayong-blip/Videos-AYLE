import json
s=open('/home/claude/videos-ayle/series/ejaynewton/02_nos_vies_en_dieu/gen_textes.py').read();ns={};exec(s[:s.index("SP={")],ns)
A={'ej03':'@ejaynewton @433church','sh01':'@sherridanatkinson @sherridanshow'};out={}
for L in open('textes.txt',encoding='utf-8'):
    if L[0]=='#' or not L.strip(): continue
    k,t,a,b,q,h,x=[v.strip() for v in L.split('|')];p,l,o=k.split('/')
    g=x.split(',')+ns['TG'][l].split(',')
    if p=='sh01': g=[v for v in g if 'ewton' not in v and '433' not in v]+['Sherridan Atkinson','The Sherridan Show']
    tx=f"{a}\n{b}\n{q}\n{ns['CR'][l][0]}{A[p]}{ns['CR'][l][1]}\n{h}";ti=t+('' if o=='full' else ' #shorts')
    assert len(ti)<=100 and h.count('#')==5 and len(','.join(g))<480,k
    out[k]=dict(titre=ti,texte=tx,tags=g)
e=json.load(open('/home/claude/videos-ayle/series/ejaynewton/02_nos_vies_en_dieu/textes.json'))
for k,v in e.items(): out['ej02/'+k]=dict(titre=v['titre'],texte=v['yt_ig'],tags=v['tags'])
json.dump(out,open('tout.json','w'),ensure_ascii=False,indent=1);print(len(out))
