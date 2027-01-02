import sys,re,numpy as np,soundfile as sf,os
J=os.environ['JOB'];os.chdir('/home/claude/tts');sys.path[:0]=['/home/claude/tts','/home/claude/pv']
from dub import tts,gen,trim
from rows import R,VO,DUR
l=sys.argv[1];T=tts(l);V=(VO[1],47) if l=='zh' else (VO[0],1);out=None;bad=[]
G=[];cur=[]
for r in R:
    cur.append(r)
    if not r['join']: G.append(cur);cur=[]
for g in G:
    tx=[x[l] for x in g];
    if not tx[0]: continue
    sid=V[1] if tx[0][0]=='@' else V[0]
    s=g[0]['s'];w=g[-1]['nx']-s-.08
    t=('' if l in('zh','ja') else ' ').join(x.lstrip('@') for x in tx).replace('*','')
    t=re.sub(r'\{[^~}]*~([^}]*)\}',r'\1',t);t=re.sub('[«»“”「」]','',t)
    if l in('zh','ja'): t=t.replace(' ','')
    t=re.sub(r'\s+',' ',t).strip()
    if t[-1] in ',，、': t=t[:-1]+('。' if l in('zh','ja') else '.')
    b=.95;x,sr=gen(T,l,t,sid,b);x=trim(x,sr);d=len(x)/sr;sp=b
    if d>w: sp=min(b*d/w*1.03,1.5)
    elif d<w*.72: sp=.85
    if sp!=b: x,sr=gen(T,l,t,sid,sp);x=trim(x,sr)
    if len(x)/sr>w*1.02:  # dernier recours : etirement leger
        import subprocess;f=min(len(x)/sr/w,1.25);sf.write(f'/tmp/pv_st_{l}.wav',x,sr);subprocess.run(['ffmpeg','-v','error','-y','-i',f'/tmp/pv_st_{l}.wav','-af',f'atempo={f:.3f}',f'/tmp/pv_st2_{l}.wav']);x,_=sf.read(f'/tmp/pv_st2_{l}.wav',dtype='float32')
    if len(x)/sr>w+.05 or sp>1.3: bad.append((round(s,1),round(w,1),round(len(x)/sr,1),round(sp,2),t))
    rms=np.sqrt((x**2).mean());x=x*(.09/rms)
    if out is None: out=np.zeros(int((DUR+4)*sr),np.float32)
    i=int(s*sr);out[i:i+len(x)]+=x[:len(out)-i]
sf.write(f'{J}/dub_{l}.wav',(out/np.abs(out).max()*.95),sr)
print('==',l,len(G));[print('  serre',b) for b in bad]
