"""Par toi je suis fort (son Pro) : nouvelle affiche + paroles allumees mot par mot (mots.txt)."""
import sys,os,importlib.util
D=os.path.dirname(os.path.abspath(__file__)); os.chdir(D); sys.path.insert(0,D+'/../../../outils'); import affiche as A
L=[]
for l in open('mots.txt',encoding='utf-8'):
    if not l.strip(): continue
    c,fin=l.strip().rsplit('|',1); t=c.split(); d=[float(x) for x in t[::2]]; m=t[1::2]; e=d[1:]+[float(fin)]
    L.append([[a,b,min(z,b+1.6)] for a,b,z in zip(m,d,e)])
src=open('../je_ne_le_savais_pas/build.py',encoding='utf-8').read(); g={}
exec("import re\n"+src[src.index('def ts('):src.index('if __name__')],g); g['lignes']=L
def cadrer():   # descend le personnage : le ciel est etire, rien ne touche le titre
    from PIL import Image
    im=Image.open('cover_v2.jpg').convert('RGB'); o=Image.new('RGB',(1080,1920)); s=150
    o.paste(im.crop((0,0,1080,540)).resize((1080,540+s),Image.LANCZOS),(0,0)); o.paste(im.crop((0,540,1080,1920-s)),(0,540+s)); o.save('/tmp/cover_pt.jpg',quality=96)
def lumiere(src,out,T=300):   # rayon qui respire + etincelles qui montent des chaines, ajoutes aux poussieres dorees
    import subprocess,numpy as np
    w,h=270,480; raw=subprocess.run(['ffmpeg','-v','error','-i',src,'-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    F=np.frombuffer(raw,np.uint8).reshape(-1,h,w,3); yy,xx=np.mgrid[0:h,0:w].astype(float); r=np.random.default_rng(5)
    n=34; ox=r.choice([112,150,182],n)+r.normal(0,5,n); vx=r.uniform(-16,16,n); vy=r.uniform(60,190,n); ph=r.uniform(0,1,n); k=r.integers(2,5,n); sz=r.uniform(.6,1.2,n)
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{w}x{h}','-r','30','-i','-','-c:v','libx264','-crf','13','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
    q=yy/250; cx=228-78*q; larg=9+30*q; u=(xx-cx)/larg; fade=np.clip(1-yy/300,0,1)*np.clip(yy/25,0,1)
    for t in range(T):
        z=t/T*6.2832; a=np.zeros((h,w)); b=np.zeros((h,w))
        for m,(c,l,f) in enumerate(((-.55,.22,1),(0,.3,2),(.6,.2,3))): a+=np.exp(-((u-c-.12*np.sin(z+m*2))/l)**2)*(.5+.5*np.sin(f*z+m*2.1))
        a*=fade*34
        for i in range(n):
            v=(t/T*k[i]+ph[i])%1; px=ox[i]+vx[i]*v*1.6+3*np.sin(z*3+i); py=413-vy[i]*v; am=230*(1-v)**1.4*min(1,v*9)
            x0,x1,y0,y1=max(0,int(px)-5),min(w,int(px)+6),max(0,int(py)-5),min(h,int(py)+6)
            b[y0:y1,x0:x1]+=am*np.exp(-((xx[y0:y1,x0:x1]-px)**2+(yy[y0:y1,x0:x1]-py)**2)/(2*sz[i]**2))
        o=F[t].astype(float)+a[...,None]*np.array([1,.80,.45])+b[...,None]*np.array([1,.62,.22]); p.stdin.write(o.clip(0,255).astype('uint8').tobytes())
    p.stdin.close(); p.wait()
if __name__=="__main__":
    cadrer()
    A.poster('/tmp/cover_pt.jpg','poster_v2.jpg',None,'PAR TOI','JE SUIS FORT',"Quand tu n'as plus de force",flag=None,ombre=(3,8,30))
    if 'poster' in sys.argv: sys.exit()
    A.particules('/tmp/p0_pt.mp4',(255,200,110),60); lumiere('/tmp/p0_pt.mp4','/tmp/p_pt.mp4')
    for n,a,d in (('short_v2',203.45,33),('short_v2_55s',55,34.8),('full_v2',0,268)):
        if len(sys.argv)>1 and n not in sys.argv: continue
        g['ass'](a,a+d,n+'.ass'); A.rendu('poster_v2.jpg','/tmp/p_pt.mp4','song.mp3',a,d,n+'.ass',n+'.mp4')
