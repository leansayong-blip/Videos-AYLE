import sys,os,re,subprocess,shutil
sys.path[:0]=['/home/claude/pv'];from rows import *;os.chdir(os.environ['JOB'])
L=sys.argv[1];OUTS=sys.argv[2].split(',');TEST=len(sys.argv)>3
src=open('/home/claude/gg/mk.py').read();a=src.index("W,H,Y=");b=src.index("TS={");T={}
exec("import numpy as np,unicodedata\nfrom PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance\n"+src[a:src.index("L=sys.argv[1]")].replace(r"(\s*)(\S+)",r"( *)([^ ]+)")+src[src.index("logo=Image"):b].replace('.get(L)\n','.get(L);s="  ·  ".join(x for x in (s,globals().get("EXT",{}).get(L)) if x)\n').replace('@433church',ACC[1]).replace('@ejaynewton',ACC[0]))
LAB={'en':'Message:','fr':'Message :','pt':'Mensagem:','zh':'信息：','es':'Mensaje:','ja':'メッセージ：'}[L]
AC={o:9999 for o in SEG}
CJK=L in('zh','ja')
def clean(s): return re.sub(r'\{([^~}]*)~[^}]*\}',r'\1',s.lstrip('@')).replace(' :','\u00a0:').replace(' ?','\u00a0?').replace('« ','«\u00a0').replace(' »','\u00a0»')
def title2(t,cy,cap):
    d=ImageDraw.Draw(Image.new('RGB',(8,8)));ls=t.split('\n');s=cap
    while max(d.textlength(x.replace('*',''),font=F(L,s)) for x in ls)>1000: s-=2
    o=Image.new('RGBA',(W,H),(0,0,0,0))
    for i,x in enumerate(ls): o.alpha_composite(draw_block(toks(x,L),L,cy+(i-.5)*s*1.14,s,1060,1,lambda k,q:(Y if q[1] else (255,255,255))+(255,),7))
    return o
TY=int(CROP[1]*1.5)+globals().get("TYO",118);SY=max(1290,TY+272)
NV=np.array([9,13,26],np.float32)
# sources du fond
if L=='en': snd=AUD
else: snd=f'mix_{L}.wav'
for o in OUTS:
    T[L]=(TI[o][L],LAB);dd=f'/tmp/pv_{PRE}_{L}_{o}';shutil.rmtree(dd,ignore_errors=True);os.makedirs(dd)
    st=Image.new('RGBA',(W,H),(0,0,0,0));st.alpha_composite(logo,(36,90));_c=credits();_s=globals().get("CRO",0);st.alpha_composite(_c.transform(_c.size,Image.AFFINE,(1,0,0,0,1,-_s)) if _s else _c)
    it=st.copy();it.alpha_composite(title2(TI[o][L],TY,112 if CJK else 96))
    ct,cx,cy0,cw=COV[o]
    fr=subprocess.run(['ffmpeg','-v','error','-ss',str(ct),'-i','src.mp4','-frames:v','1','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE).stdout
    im=Image.fromarray(np.frombuffer(fr,np.uint8).reshape(1280,720,3)).crop((cx,cy0,cx+cw,cy0+round(cw*1158/1080))).resize((1080,1158),Image.LANCZOS)
    im=ImageEnhance.Contrast(ImageEnhance.Color(im).enhance(1.12)).enhance(1.08).filter(ImageFilter.UnsharpMask(3,70,2))
    al=np.ones(H,np.float32);al[1158:]=0;al[938:1158]=np.linspace(1,0,220)**.8;full=np.zeros((H,W,3),np.float32);full[:1158]=np.asarray(im,np.float32)
    bg=Image.fromarray((NV*(1-al[:,None,None])+full*al[:,None,None]).clip(0,255).astype(np.uint8)).convert('RGBA')
    bg.alpha_composite(title2(TI[o][L],1222 if CJK else 1245,132 if CJK else 112));bg.alpha_composite(credits(1468));bg.alpha_composite(logo,((W-388)//2-10,1530));bg.convert('RGB').save(f'cover_{o}_{L}.jpg',quality=93)
    # etats (debut sortie, cle, dessin)
    ev=[];off=0;A=AC.get(o,5)
    for sa,sb in SEG[o]:
        for r in R:
            if r['s']<sa-.3 or r['s']>=sb-.2: continue
            t0=max(r['s']-.05,sa)-sa+off
            if L=='en':
                ch=[];
                for ts,w in r['en']:
                    if ch and (ts-ch[-1][0]<.34 and len(' '.join(ch[-1][1]))+len(w)<13): ch[-1][1].append(w)
                    else: ch.append([ts,[w]])
                tk=[[w,False,True] for c in ch for w in c[1]];own=[j for j,c in enumerate(ch) for _ in c[1]]
                for j,c in enumerate(ch):
                    ev.append((max(c[0]-.05,sa)-sa+off,lambda tk=tk,own=own,j=j:draw_block(tk,L,SY,88,960,3,lambda k,_:(Y+(255,)) if own[k]==j else ((255,255,255,255) if own[k]<j else (255,255,255,120)))))
                e=r['e']
            elif r[L]:
                ev.append((t0,lambda x=clean(r[L]):draw_block(toks(x,L),L,SY,82 if CJK else 84,960,3,lambda k,q:(Y if q[1] else (255,255,255))+(255,))))
                e=min(r['nx'],r['last']+2.2)
            else: e=r['s']
            e=min(e,sb)
            if r['nx']-e>.25 or not r[L]: ev.append((e-sa+off,None))
        off+=sb-sa
    dur=off;ev.sort(key=lambda x:x[0]);cur=None;ts=sorted({0,.4}|{max(0,x[0]) for x in ev if x[0]<dur-.03});seq=[];cache={}
    for i,t in enumerate(ts):
        f=None
        for q in ev:
            if q[0]<=t+1e-6: f=q[1]
        te=ts[i+1] if i+1<len(ts) else dur
        if te-t<.001: continue
        if t<.4-1e-6: seq.append(('cov',te-t));continue
        k=(id(f) if f else 0,t<A-1e-6)
        if k not in cache:
            im=(it if t<A-1e-6 else st).copy()
            if f: im.alpha_composite(f())
            n=f'{len(cache):04d}';im.save(f'{dd}/{n}.png',compress_level=1);cache[k]=n
        seq.append((cache[k],te-t))
    bg.save(f'{dd}/cov.png',compress_level=1)
    if TEST:
        ks=sorted(cache.values());ims=[Image.open(f"{dd}/{n}.png") for n in ks[::max(1,len(ks)//40)]][:40];S=Image.new('RGB',(270*8,115*5),(20,26,44))
        for i,m in enumerate(ims):
            g=Image.new('RGBA',(W,H),(20,26,44,255));g.alpha_composite(m);S.paste(g.convert('RGB').crop((0,1120,1080,1580)).resize((270,115)),((i%8)*270,(i//8)*115))
        S.save(f'sh_{o}_{L}.png');continue
    with open(f'{dd}/l.txt','w') as g:
        g.write('ffconcat version 1.0\n')
        for n,du in seq: g.write(f"file {n}.png\nduration {du:.4f}\n")
        g.write(f"file {seq[-1][0]}.png\n")
    fa='';c=''
    for i,(sa,sb) in enumerate(SEG[o]): fa+=f"[2:a]atrim={sa}:{sb},asetpts=PTS-STARTPTS,afade=t=in:d=0.03,afade=t=out:st={sb-sa-.05:.3f}:d=0.05[a{i}];";c+=f'[a{i}]'
    cmd=['ffmpeg','-v','error','-y','-i',f'b_{o}.mp4','-f','concat','-safe','0','-i',f'{dd}/l.txt','-i',snd,'-filter_complex',
     f"[1:v]fps=30,format=rgba[ov];[0:v][ov]overlay=0:0:eof_action=repeat:shortest=0,format=yuv420p[v];{fa}{c}concat=n={len(SEG[o])}:v=0:a=1,afade=t=out:st={dur-.35:.3f}:d=0.35,loudnorm=I=-14.5:TP=-1.2:LRA=10,aresample=48000[a]",
     '-map','[v]','-map','[a]','-t',f'{dur:.3f}','-r','30','-c:v','libx264','-crf','23','-preset','veryfast','-maxrate','4M','-bufsize','8M','-c:a','aac','-b:a','192k','-movflags','+faststart',f'out/{PRE}_{o}_{L}.mp4']
    subprocess.run(cmd,check=True);shutil.rmtree(dd);print(o,L,round(dur,1),len(cache),flush=True)
