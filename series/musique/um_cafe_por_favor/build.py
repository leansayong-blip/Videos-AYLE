"""Um café, por favor : affiche + sous-titres bilingues (portugais en jaune, français en blanc).
cover.jpg = image Kling. Son : song.mp3 (Suno a3f69013). Ensuite : ./render.sh full 0 141 full.ass ; ./render.sh short 76.4 35.2 short.ass"""
from PIL import Image,ImageDraw,ImageFont
W,H=1080,1920
XB="/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
MED="/usr/share/fonts/opentype/inter/InterDisplay-Medium.otf"
def R(o):  # refrain, decalage par rapport au refrain 1
    return [(38.05+o,40.45+o,"Um café, por favor","Un café, s'il vous plaît"),
            (40.45+o,43.2+o,"Um café, por favor","Un café, s'il vous plaît"),
            (43.25+o,45.7+o,"E um pastel de nata","Et un pastel de nata"),
            (45.75+o,47.9+o,"","Et je suis comblé"),
            (48.0+o,50.5+o,"Obrigado, obrigado","Merci, merci"),
            (50.5+o,53.0+o,"","Merci, je reviendrai")]
L=[(9.3,14.1,"Bom dia !","Bonjour !"),(14.2,19.0,"Bom dia !","Bonjour !"),
 (19.7,24.4,"","J'arrive à Lisbonne, soleil sur la rue"),(24.6,28.7,"","J'ouvre la porte d'un café inconnu"),
 (29.0,33.8,"Queria um café","Je voudrais un café"),(33.9,38.0,"Por favor","S'il vous plaît"),
 *R(0),
 (58.4,63.0,"Quanto custa?","Combien ça coûte ?"),(63.0,67.5,"Um euro e cinquenta","Un euro cinquante"),
 (67.6,72.2,"Onde é a casa de banho?","Où sont les toilettes ?"),(72.25,76.8,"A conta, por favor","L'addition, s'il vous plaît"),
 *R(38.8),
 (96.0,98.45,"Obrigado","Un homme dit"),(98.5,100.9,"Obrigada","Une femme dit"),
 (100.95,103.3,"Obrigado","Un homme dit"),(103.35,105.85,"Obrigada","Une femme dit"),
 *R(67.8),
 (123.1,126.4,"Até logo!","À bientôt !"),(126.45,129.5,"Até logo!","À bientôt !")]
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../../outils')); import affiche as A
def poster(): A.poster('cover.jpg','poster.jpg',('APPRENDS LE','PORTUGAIS','avec Ayle'),'UM CAFÉ','POR FAVOR','Commande ton café à Lisbonne')
def ass(t0,t1,name):
    def ts(s):
        s=max(0,s); m=int(s//60); return f"0:{m:02d}:{s%60:05.2f}"
    out=["[Script Info]","ScriptType: v4.00+","PlayResX: 1080","PlayResY: 1920","WrapStyle: 0","",
    "[V4+ Styles]","Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
    "Style: L,Inter ExtraBold,82,&H00FFFFFF,&H00FFFFFF,&H64381400,&H64381400,-1,0,0,0,100,100,0,0,3,16,0,2,70,70,390,1","",
    "[Events]","Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"]
    for a,b,pt,fr in L:
        if b<=t0 or a>=t1: continue
        y="{\\c&H32CEFF&}"; w="{\\c&HFFFFFF&\\fs58}"
        if pt and fr.endswith(" dit"): x="{\\fs58}"+fr+" :\\N{\\fs82\\c&H32CEFF&}"+pt
        elif pt: x=y+pt+"\\N"+w+fr
        else: x="{\\fs62}"+fr
        out.append(f"Dialogue: 0,{ts(a-t0)},{ts(min(b,t1)-t0-0.04)},L,,0,0,0,,{{\\fad(120,100)}}{x}")
    open(name,'w',encoding='utf-8').write("\n".join(out)+"\n")
if __name__=="__main__":
    poster(); ass(0,141,'full.ass'); ass(76.4,111.6,'short.ass')
    ass(19.5,53.5,'short2.ass')  # J'arrive à Lisbonne + refrain 1
    # short3 = couplet 2 (58.2-76.80) + refrain final (105.834-121.4), raccord sur le temps (12 mesures)
    L[:]=[(a-58.2,min(b,76.80)-58.2,p,f) for a,b,p,f in L if 58.2<=a<76.7]+[(a-105.834+18.6,b-105.834+18.6,p,f) for a,b,p,f in L if 105.8<=a<121]
    ass(0,34.1,'short3.ass')
    import shutil; P='/tmp/affiche_'+os.path.basename(os.getcwd())+'.jpg'; shutil.copy('poster.jpg',P)
    A.particules('/tmp/p_um.mp4',(255,225,160),40)
    for n,son,a,d in (('full','song.mp3',0,141),('short','song.mp3',76.4,35.2),('short2','song.mp3',19.5,34),('short3','short3.mp3',0,34.1)): A.rendu(P,'/tmp/p_um.mp4',son,a,d,n+'.ass',n+'.mp4')
