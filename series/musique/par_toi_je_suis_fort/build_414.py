"""Par toi je suis fort (version Pro 4:14, Suno 3e87866d, choisie par Leans) : affiche + paroles qui s'allument mot par mot (words.json = audio-lyrics-alignment)."""
import json,sys,os,re; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../../outils')); import affiche as A
lignes=[]; cur=None
for w in json.load(open('words.json'))['words']:
    parts=w['word'].split('\n')
    if cur and len(parts)>1 and parts[0].strip(): cur[-1][0]+=parts[0]
    if cur is None or len(parts)>1: cur=[]; lignes.append(cur)
    t=parts[-1]
    if not t.strip(): continue
    if cur and not t.startswith(' '): cur[-1][0]+=t; cur[-1][2]=w['end_s']
    else: cur.append([t.strip(),w['start_s'],w['end_s']])
lignes=[l for l in lignes if l]
for l in lignes:   # ponctuation francaise : jamais de ligne qui commence par « : » ou finit par « « »
    for i,x in enumerate(l):
        if x[0].startswith(': ') and i: l[i-1][0]+='\\h:'; x[0]=x[0][2:]
        for a,b in (('« ','«\\h'),(' »','\\h»'),(' ?','\\h?')): x[0]=x[0].replace(a,b)
def ts(s): s=max(0,s); return f"0:{int(s//60):02d}:{s%60:05.2f}"
def ass(t0,t1,nom):
    o=["[Script Info]","ScriptType: v4.00+","PlayResX: 1080","PlayResY: 1920","WrapStyle: 0","","[V4+ Styles]",
    "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
    "Style: L,Inter ExtraBold,76,&H0055D2FF,&H00FFFFFF,&H00200A04,&H90000000,-1,0,0,0,100,100,0,0,1,7,4,2,80,80,390,1","","[Events]","Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"]
    for i,l in enumerate(lignes):
        a=l[0][1]-.15; b=l[-1][2]+.6
        if i+1<len(lignes): b=min(b,lignes[i+1][0][1]-.18)
        if l[0][1]<t0-.05 or l[0][1]>=t1: continue
        x="{\\fad(120,120)}{\\k15}"; p=l[0][1]
        for m,s,e in l:
            m=re.sub(r"[,.]$","",m) if m is l[-1][0] else m
            if s>p: x+="{\\k%d}"%round((s-p)*100)
            x+="{\\kf%d}%s "%(max(8,round((e-s)*100)),m); p=max(e,s+.08)
        o.append(f"Dialogue: 0,{ts(a-t0)},{ts(min(b,t1)-t0)},L,,0,0,0,,{x.strip()}")
    open(nom,'w',encoding='utf-8').write("\n".join(o)+"\n")
if __name__=="__main__":
    A.poster('cover_414.jpg','poster_414.jpg',None,'PAR TOI','JE SUIS FORT',"Quand tu n'as plus de force",flag=None,ombre=(8,8,34))
    import shutil; P='/tmp/affiche_'+os.path.basename(os.getcwd())+'.jpg'; shutil.copy('poster_414.jpg',P)
    A.particules('/tmp/p_pt.mp4',(255,200,100),54,seed=8)
    for n,a,d in (('full_414',0,253.9),('short1_414',29.3,35.2),('short2_414',185.8,31.2)):
        ass(a,a+d,n+'.ass'); A.rendu(P,'/tmp/p_pt.mp4','song_414.mp3',a,d,n+'.ass',n+'.mp4')
