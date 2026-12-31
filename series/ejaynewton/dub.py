import sys,re,numpy as np,sherpa_onnx,soundfile as sf
src=open('/home/claude/gg/mk.py').read();ns={};exec(src[src.index('P=['):src.index("T={")],ns);P=ns['P']
IDX={'fr':2,'pt':3,'zh':4,'es':5,'ja':6}
G=[(0,1),(1,2),(2,3),(3,4),(4,5),(5,6),(6,7),(7,8),(8,9),(9,11),(11,13),(13,14),(14,16),(16,18),(18,20),(20,21),(21,22),(22,24),(24,25),(25,26),(26,28),(28,30),(30,31),(31,32),(32,33),(33,34),(34,35)]
st=[.1]+[p[0] for p in P]
def tts(l):
    m=sherpa_onnx
    if l=='zh':
        d='d_kokoro-multi-lang-v1_0/kokoro-multi-lang-v1_0/'
        c=m.OfflineTtsConfig(model=m.OfflineTtsModelConfig(kokoro=m.OfflineTtsKokoroModelConfig(model=d+'model.onnx',voices=d+'voices.bin',tokens=d+'tokens.txt',data_dir=d+'espeak-ng-data',lexicon=d+'lexicon-us-en.txt,'+d+'lexicon-zh.txt'),num_threads=2),rule_fsts=d+'number-zh.fst')
    else:
        d='d_sherpa-onnx-supertonic-3-tts-int8-2026-05-11/sherpa-onnx-supertonic-3-tts-int8-2026-05-11/'
        c=m.OfflineTtsConfig(model=m.OfflineTtsModelConfig(supertonic=m.OfflineTtsSupertonicModelConfig(d+'duration_predictor.int8.onnx',d+'text_encoder.int8.onnx',d+'vector_estimator.int8.onnx',d+'vocoder.int8.onnx',d+'tts.json',d+'unicode_indexer.bin',d+'voice.bin'),num_threads=2))
    return m.OfflineTts(c)
def gen(T,l,txt,sid,speed):
    if l=='zh': a=T.generate(txt,sid=sid,speed=speed)
    else:
        g=sherpa_onnx.GenerationConfig();g.sid=sid;g.speed=speed;g.num_steps=16
        try: g.extra={'lang':l}
        except Exception as e: print(e)
        a=T.generate(txt,g)
    return np.array(a.samples,np.float32),a.sample_rate
def trim(x,sr):
    e=np.abs(x);i=np.where(e>.012)[0]
    return x[max(0,i[0]-int(.02*sr)):i[-1]+int(.06*sr)] if len(i) else x
if __name__=='__main__':
    l=sys.argv[1];T=tts(l)
    if sys.argv[2]=='voix':
        t={'fr':"Si je te demande ce que tu as appris : rien.",'zh':'如果我问你学到了什么，什么也没有。'}[l]
        print(T.num_speakers)
        for s in (range(10) if l!='zh' else range(49,53)):
            x,sr=gen(T,l,t,s,1.0);x=trim(x,sr)
            n=int(.04*sr);f=[]
            for k in range(0,len(x)-n,n):
                w=x[k:k+n]
                if np.sqrt((w**2).mean())<.03: continue
                ac=np.correlate(w,w,'full')[n-1:];lo,hi=int(sr/320),int(sr/70);j=lo+ac[lo:hi].argmax()
                if ac[j]>.4*ac[0]: f.append(sr/j)
            print(s,round(len(x)/sr,2),'pitch',round(float(np.median(f))));sf.write(f'v_{l}_{s}.wav',x,sr)
        sys.exit()
    sid=int(sys.argv[2]);out=None
    for a,b in G:
        txt=' '.join(P[k][IDX[l]].replace('*','') for k in range(a,b))
        if l in('zh','ja'): txt=txt.replace(' ','').replace('——','，').replace('“','').replace('”','').replace('「','').replace('」','')
        txt=re.sub('[«»]','',txt).strip();txt=re.sub(r'\s+',' ',txt)
        if txt[-1] in ',，、': txt=txt[:-1]+(',' if l not in('zh','ja') else '，')
        s=st[a];win=P[b-1][0]-s-.05
        if b==len(P): win+=.0
        base=.92;x,sr=gen(T,l,txt,sid,base);x=trim(x,sr);d0=len(x)/sr
        sp=base
        if d0>win: sp=min(base*d0/win*1.03,1.45)
        elif d0<win*.7 and l!='zh': sp=.84
        if sp!=base: x,sr=gen(T,l,txt,sid,sp);x=trim(x,sr)
        if out is None: out=np.zeros(int(79.6*sr),np.float32)
        i=int(s*sr);n=min(len(x),len(out)-i);out[i:i+n]+=x[:n]
        print(f'{s:6.2f} fen {win:.1f} nat {d0:.1f} vit {sp:.2f} -> {len(x)/sr:.1f} {txt}')
    sf.write(f'dub_{l}.wav',out/np.abs(out).max()*.9,sr)
