# ecoute.py <dossier> <langue> : ce que l'on entend vraiment, groupe par groupe, a cote du texte voulu
import os,sys,re,subprocess,difflib
J,l=sys.argv[1:3];os.environ['JOB']=J
if J.endswith('gg2'): sys.path.insert(0,J)
else: sys.path.insert(0,'/home/claude/pv')
from rows import R
import sherpa_onnx,soundfile as sf
d='/home/claude/asr/sherpa-onnx-whisper-base/'
subprocess.run(f'ffmpeg -v error -y -i {J}/dub_{l}.wav -ac 1 -ar 16000 {J}/ec_{l}.wav',shell=True);a,sr=sf.read(f'{J}/ec_{l}.wav',dtype='float32')
rec=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=d+'base-encoder.int8.onnx',decoder=d+'base-decoder.int8.onnx',tokens=d+'base-tokens.txt',language=l,task='transcribe',num_threads=1)
n=lambda s:re.sub(r'[\W_]','',s.lower());i=0;low=[]
while i<len(R):
    g=[R[i]]
    while i+len(g)<len(R) and (g[-1]['join'] or R[i+len(g)]['nx']-g[0]['s']<14): g.append(R[i+len(g)])
    s=g[0]['s'];e=g[-1]['nx'];t=' '.join(re.sub(r'\{[^~}]*~([^}]*)\}',r'\1',x[l].lstrip('@')).replace('*','') for x in g)
    st=rec.create_stream();st.accept_waveform(sr,a[int(s*sr):int(e*sr)]);rec.decode_stream(st);h=st.result.text
    q=difflib.SequenceMatcher(None,n(t),n(h)).ratio();low.append(q)
    if q<.85: print(f'{s:.0f}s {q:.2f}\n  voulu   {t}\n  entendu {h}')
    i+=len(g)
print('==',J[-3:],l,'moyenne',round(sum(low)/len(low),2),'mini',round(min(low),2))
