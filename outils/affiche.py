"""Affiche + rendu des videos musique (style 2027). Zones sures : rien d'important sous y=1540 (interface TikTok) ni au-dessus de y=60 ;
titre entre y=240 et y=1680 (grille Instagram 3:4).
poster(cover, out, badge, l1, l2, hook, grad, flag) ; particules(out, couleur, montant) ; rendu(poster, part, son, debut, duree, ass, out)"""
import subprocess,os
import numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance,ImageChops
W,H=1080,1920
XB="/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"; BD="/usr/share/fonts/opentype/inter/Inter-Bold.otf"
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def _fit(t,path,maxw,maxs):
    s=maxs
    while ImageFont.truetype(path,s).getlength(t)>maxw: s-=2
    return ImageFont.truetype(path,s)
def _titre(im,t,f,y,grad,ombre):   # y = haut des majuscules ; renvoie la ligne de base
    w=f.getlength(t); x=(W-w)/2; cap=-f.getbbox('H',anchor='ls')[1]
    m=Image.new('L',(W,H),0); ImageDraw.Draw(m).text((x,y+cap),t,font=f,fill=255,anchor='ls')
    b=(0,y,W,y+cap)
    halo=m.filter(ImageFilter.GaussianBlur(28)).point(lambda v:int(v*.75)); im.paste(Image.new('RGB',(W,H),ombre),(0,0),halo)
    gros=m.filter(ImageFilter.MaxFilter(9))
    for k in range(12,0,-1): im.paste(tuple(int(c*.55) for c in ombre),(0,0),ImageChops.offset(gros,0,k))   # relief
    im.paste(ombre,(0,0),gros)
    a=np.zeros((H,W,3),np.uint8); g=np.clip((np.arange(H)-b[1])/max(1,b[3]-b[1]),0,1)[:,None]
    a[:]=((1-g)*np.array(grad[0])+g*np.array(grad[1]))[:,None,:]
    im.paste(Image.fromarray(a),(0,0),m)
    return b[3]
EMO="/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf"
def drapeau(cc):   # vrai drapeau national : 'PT','FR','GB','US','JP','CN' (police Noto, licence libre)
    t=''.join(chr(0x1F1E6+ord(c)-65) for c in cc); m=Image.new('RGBA',(200,200),(0,0,0,0))
    ImageDraw.Draw(m).text((20,20),t,font=ImageFont.truetype(EMO,109),embedded_color=True); return m.crop(m.getbbox())
ANTON=subprocess.run(['fc-match','-f','%{file}','Anton'],capture_output=True,text=True).stdout
CHO=subprocess.run(['fc-match','-f','%{file}','TeX Gyre Chorus'],capture_output=True,text=True).stdout
def matiere(cc,w,h):   # drapeau en aplat, pour remplir le mot
    q=4; w2,h2=w*q//2,h*q//2; m=Image.new('RGB',(w2,h2),(255,255,255)); d=ImageDraw.Draw(m)
    if cc=='PT':
        d.rectangle((0,0,w2,h2),fill=(228,22,28)); d.rectangle((0,0,int(w2*.42),h2),fill=(0,132,60))
    elif cc=='FR': d.rectangle((0,0,w2//3,h2),fill=(20,70,200)); d.rectangle((2*w2//3,0,w2,h2),fill=(236,30,44))
    elif cc=='JP': r=h2*.40; d.ellipse((w2/2-r*1.05,h2/2-r,w2/2+r*1.05,h2/2+r),fill=(215,0,40))
    elif cc=='CN': d.rectangle((0,0,w2,h2),fill=(226,28,24))
    elif cc=='GB': d.rectangle((0,0,w2,h2*.42),fill=(24,56,170)); d.rectangle((0,h2*.58,w2,h2),fill=(222,20,44))
    return m.resize((w,h),Image.LANCZOS)
def _lettrage(im,t,f,x,base,fill,bord,ep,prof,ombre,sp=0,halo=True,filet=False):
    """texte en relief ; fill = image, couleur ou (haut,bas)"""
    m=Image.new('L',(W,H),0); d=ImageDraw.Draw(m); px=x
    for c in t: d.text((px,base),c,font=f,fill=255,anchor='ls'); px+=f.getlength(c)+sp
    b=m.getbbox(); g=m.filter(ImageFilter.MaxFilter(ep*2+1)).filter(ImageFilter.GaussianBlur(.8))
    if halo: im.paste(ombre,(0,0),g.filter(ImageFilter.GaussianBlur(16)).point(lambda v:int(v*.8)))
    for k in range(prof,0,-1): im.paste(ombre,(0,0),ImageChops.offset(g,0,k))
    im.paste(bord,(0,0),g)
    if filet: im.paste((14,26,70),(0,0),m.filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur(.6)))   # separe le blanc du drapeau du contour blanc
    if isinstance(fill,Image.Image):
        c=Image.new('RGB',(W,H)); c.paste(fill.resize((b[2]-b[0],b[3]-b[1])),(b[0],b[1])); 
    else:
        h,l=(fill if isinstance(fill[0],tuple) else (fill,fill)); r=np.clip((np.arange(H)-b[1])/(b[3]-b[1]),0,1)[:,None,None]; c=Image.fromarray(((1-r)*np.array(h)+r*np.array(l)).repeat(W,1).astype('uint8'))
    # reflet : moitie haute plus claire
    im.paste(c,(0,0),m); br=Image.new('L',(W,H),0); ImageDraw.Draw(br).rectangle((b[0],b[1],b[2],b[1]+(b[3]-b[1])*.46),fill=26); im.paste((255,255,255),(0,0),ImageChops.multiply(m,br))
    return b
def _script(im,t,taille,cx,cy,angle,grad,ombre):
    f=ImageFont.truetype(CHO,taille*2); w=int(f.getlength(t))+160; h=taille*4; m=Image.new('L',(w,h),0); ImageDraw.Draw(m).text((80,h*.62),t,font=f,fill=255,anchor='ls',stroke_width=max(1,taille//40))
    m=m.rotate(angle,resample=Image.BICUBIC,expand=True); m=m.resize((m.width//2,m.height//2),Image.LANCZOS); M=Image.new('L',(W,H),0); M.paste(m,(int(cx-m.width/2),int(cy-m.height/2)))
    b=M.getbbox(); g=M.filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(1)); im.paste(ombre,(0,0),g.filter(ImageFilter.GaussianBlur(12))); im.paste(ombre,(0,0),ImageChops.offset(g,0,4)); im.paste(ombre,(0,0),g)
    r=np.clip((np.arange(H)-b[1])/(b[3]-b[1]),0,1)[:,None,None]; im.paste(Image.fromarray(((1-r)*np.array(grad[0])+r*np.array(grad[1])).repeat(W,1).astype('uint8')),(0,0),M); return b
def serie_langue(im,nom,cc):
    """nom = (haut, MOT, signature) : ('APPRENDS LE','PORTUGAIS','avec Ayle')"""
    haut,mot,sig=nom; om=(6,14,36); f=_fit(mot,ANTON,590,128); sp=11; w=f.getlength(mot)+sp*(len(mot)-1)
    dr=drapeau(cc); dr=dr.resize((int(dr.width*1.28),int(dr.height*1.28)),Image.LANCZOS).rotate(7,resample=Image.BICUBIC,expand=True)
    tot=dr.width+26+w; x0=(W-tot)/2; base=338; cap=-f.getbbox('H',anchor='ls')[1]
    fx,fy=int(x0),int(base-cap/2-dr.height/2-6); o=Image.new('L',(W,H),0); o.paste(dr.getchannel('A'),(fx+6,fy+12)); im.paste((0,0,0),(0,0),o.filter(ImageFilter.GaussianBlur(9))); im.paste(dr,(fx,fy),dr)
    tx=x0+dr.width+26; b=_lettrage(im,mot,f,tx,base,matiere(cc,int(w),cap),(255,255,255),7 if cc in ('FR','JP','GB') else 5,10,om,sp,filet=cc in ('FR','JP','GB'))
    g=ImageFont.truetype(XB,34); d=ImageDraw.Draw(im); px=tx+4; 
    for c in haut: d.text((px,b[1]-20),c,font=g,fill=(255,255,255),anchor='ls',stroke_width=4,stroke_fill=om); px+=g.getlength(c)+7
    _script(im,sig,78,min(b[2]-60,W-200),base+40,4,((255,240,170),(255,186,40)),om); return im
def serie_divine(im):
    om=(20,12,6); b=_script(im,'Mélodies Divines',122,W/2,272,0,((255,248,214),(255,184,58)),om); d=ImageDraw.Draw(im)
    g=ImageFont.truetype(BD,28); t='BY AYLE&CO'; w=sum(g.getlength(c)+9 for c in t)-9; x=(W-w)/2; y=b[3]+44
    for c in t: d.text((x,y),c,font=g,fill=(255,236,190),anchor='ls',stroke_width=3,stroke_fill=om); x+=g.getlength(c)+9
    for s in (-1,1):
        a=W/2+s*(w/2+34); z=W/2+s*(w/2+210); [d.line((a+(z-a)*k/60,y-10,a+(z-a)*(k+1)/60,y-10),fill=(255,int(205-k),int(110-k)),width=3 if k<40 else 2) for k in range(60)]
        q=11; d.polygon([(a,y-10-q),(a+4,y-14),(a+q,y-10),(a+4,y-6),(a,y-10+q),(a-4,y-6),(a-q,y-10),(a-4,y-14)],fill=(255,226,140))
    return im
def serie_humour(im):   # « TRAP HUMOUR by Ayle&Co »
    om=(22,4,40); f=ImageFont.truetype(ANTON,128); mot='TRAP HUMOUR'; sp=9; w=f.getlength(mot)+sp*(len(mot)-1); x=(W-w)/2; base=318
    b=_lettrage(im,mot,f,x,base,((255,120,220),(150,60,255)),(255,255,255),5,10,om,sp); _script(im,'by Ayle&Co',76,W-250,base+42,4,((255,240,170),(255,186,40)),om); return im
def poster(cover,out,badge,l1,l2,hook,grad=((255,232,120),(255,160,20)),flag='PT',ombre=(4,18,48),sat=1.12,y0t=268):
    im=Image.open(cover).convert('RGB').resize((W,H),Image.LANCZOS)
    im=ImageEnhance.Contrast(ImageEnhance.Color(im).enhance(sat)).enhance(1.06).filter(ImageFilter.UnsharpMask(2,60,2))
    yy,xx=np.mgrid[0:H,0:W]; v=np.clip(1-0.42*(((xx-W/2)/(W*.75))**2+((yy-H*.55)/(H*.68))**2),.5,1)
    haut=np.clip(1-yy/800,0,1)*.72; bas=np.clip((yy-1250)/670,0,1)*.74
    a=np.asarray(im).astype(float)*v[...,None]; o=np.array(ombre,float)
    for g in (haut,bas): a=a*(1-g[...,None])+o*g[...,None]
    im=Image.fromarray(a.clip(0,255).astype('uint8'))
    logo=Image.open(R+'/outils/logo/ayleco_overlay.png').convert('RGBA').resize((230,113)); im.paste(logo,((W-230)//2,40),logo)
    # logo de serie : TOUT EN BAS, EN PETIT (Leans 29/12) ; dessine en grand puis reduit
    k=.52; lw,lh=int(W*k),int(420*k); lx,ly=(W-lw)//2,1876-lh
    yy,xx=np.mgrid[0:H,0:W]; om=np.clip(1.25-(((xx-W/2)/430)**2+((yy-1790)/150)**2),0,1)*.80; im=Image.composite(Image.new('RGB',(W,H),ombre),im,Image.fromarray((om*255).astype('uint8')).filter(ImageFilter.GaussianBlur(22)))   # ombre douce : lisible sur toute image
    c=Image.new('RGB',(W,H)); c.paste(im.crop((lx,ly,lx+lw,ly+lh)).resize((W,420),Image.LANCZOS))
    c=serie_langue(c,badge,flag) if isinstance(flag,str) else (serie_humour(c) if badge=='HUMOUR' else serie_divine(c))
    im.paste(c.crop((0,0,W,420)).resize((lw,lh),Image.LANCZOS),(lx,ly))
    y=_titre(im,l1,_fit(l1,XB,920,170),y0t,((255,255,255),(214,226,245)),ombre)
    y=_titre(im,l2,_fit(l2,XB,960,170),y+46,grad,ombre)
    if hook:
        f=_fit(hook,BD,900,50); d=ImageDraw.Draw(im); d.text((W/2,y+46),hook,font=f,fill=(255,255,255),anchor='mt',stroke_width=5,stroke_fill=ombre)
    im.save(out,quality=95,subsampling=0)
def particules(out,coul=(255,205,110),n=46,seed=3,T=300):
    w,h=270,480; rng=np.random.default_rng(seed); p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{w}x{h}','-r','30','-i','-','-c:v','libx264','-crf','14','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
    x=rng.uniform(0,w,n); y=rng.uniform(0,h,n); s=rng.choice([1.1,1.6,2.4,5,8],n,p=[.35,.3,.2,.1,.05]); k=rng.integers(1,3,n); ph=rng.uniform(0,6.28,n); am=np.where(s>4,.16,.75)*rng.uniform(.5,1,n)
    yy,xx=np.mgrid[0:h,0:w]
    for t in range(T):
        a=np.zeros((h,w)); u=t/T
        for i in range(n):
            py=(y[i]-u*k[i]*h)%h; px=x[i]+7*np.sin(6.283*u*k[i]+ph[i]); al=am[i]*(.55+.45*np.sin(6.283*u*3*k[i]+ph[i]))
            R0=int(s[i]*4)+2; x0,x1=max(0,int(px)-R0),min(w,int(px)+R0); y0,y1=max(0,int(py)-R0),min(h,int(py)+R0)
            if x1>x0 and y1>y0: a[y0:y1,x0:x1]+=al*np.exp(-((xx[y0:y1,x0:x1]-px)**2+(yy[y0:y1,x0:x1]-py)**2)/(2*s[i]**2))
        p.stdin.write((a.clip(0,1)[...,None]*np.array(coul)).astype('uint8').tobytes())
    p.stdin.close(); p.wait()
def rendu(affiche,part,son,ss,du,ass,out):
    fr=int(du*30)
    fc=(f"[0:v]scale=1296:2304,zoompan=z='1.0+0.045*on/{fr}+0.002*(1+sin(on/22))':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=30,format=gbrp[b];"
        f"[1:v]scale=1080:1920:flags=bilinear,format=gbrp[p];[b][p]blend=all_mode=screen:shortest=1,format=yuv420p,ass={ass}[v];"
        f"[2:a]afade=t=in:st=0:d=0.4,afade=t=out:st={du-1.8}:d=1.8,loudnorm=I=-14:TP=-1.5:LRA=11[a]")
    subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-loop','1','-framerate','30','-t',str(du),'-i',affiche,'-stream_loop','-1','-t',str(du),'-i',part,'-ss',str(ss),'-t',str(du),'-i',son,'-filter_complex',fc,'-map','[v]','-map','[a]','-t',str(du),'-c:v','libx264','-preset','veryfast','-crf','23','-maxrate','4500k','-bufsize','9000k','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart',out],check=True)
