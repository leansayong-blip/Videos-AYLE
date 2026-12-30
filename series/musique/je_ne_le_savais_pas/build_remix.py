"""Je ne le savais pas (Remix) : son choisi par Leans le 30/12 (Suno 29860f4c). Affiche validee, paroles mot par mot (mots_remix.txt)."""
import sys,os,shutil
D=os.path.dirname(os.path.abspath(__file__)); os.chdir(D); sys.path.insert(0,D+'/../../../outils'); import affiche as A
L=[]
for l in open('mots_remix.txt',encoding='utf-8'):
    c,fin=l.rstrip('\n').rsplit('|',1); t=c.split(); d=[float(x) for x in t[::2]]; m=t[1::2]; e=d[1:]+[float(fin)]
    L.append([[a,b,min(z,b+1.6)] for a,b,z in zip(m,d,e)])
src=open('build.py',encoding='utf-8').read(); g={}
exec("import re\n"+src[src.index('def ts('):src.index('if __name__')],g); g['lignes']=L
if __name__=="__main__":
    P='/tmp/affiche_js.jpg'; shutil.copy('poster.jpg',P); A.particules('/tmp/p_js.mp4',(255,190,90),54)
    for n,a,d in (('remix_s1_maison',139.75,33.5),('remix_s2_echelle',45.12,35.8),('remix_s3_pierres',83.9,28.3),('remix_s4_debut',11.6,29.6),('remix_full',0,227.4)):
        if len(sys.argv)>1 and n not in sys.argv: continue
        g['ass'](a,a+d,n+'.ass'); A.rendu(P,'/tmp/p_js.mp4','song_remix.mp3',a,d,n+'.ass',n+'.mp4'); print(n,flush=True)
