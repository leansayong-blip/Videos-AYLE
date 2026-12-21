import json,subprocess,sys
from PIL import Image,ImageDraw,ImageFont,ImageFilter
W,H=1080,1920
L=[x for x in json.load(open('lyr.json')) if not x[2].startswith('[')]
SERIF="/usr/share/fonts/truetype/google-fonts/Lora-Variable.ttf"
XB="/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
MED="/usr/share/fonts/opentype/inter/InterDisplay-Medium.otf"
def poster():
    bg=Image.open('cover.jpg').convert('RGB').resize((W,H))
    ov=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(ov)
    for y in range(800):  # assombrir le haut pour le titre
        d.line([(0,y),(W,y)],fill=(0,0,10,int(160*(1-y/800))))
    for y in range(H-500,H):
        d.line([(0,y),(W,y)],fill=(0,0,10,int(170*((y-(H-500))/500))))
    im=Image.alpha_composite(bg.convert('RGBA'),ov); d=ImageDraw.Draw(im)
    def ctext(t,f,y,fill,sp=0):
        w=d.textlength(t,font=f)+sp*(len(t)-1); x=(W-w)/2
        for ch in t: 
            d.text((x+2,y+3),ch,font=f,fill=(0,0,0,140)); d.text((x,y),ch,font=f,fill=fill); x+=d.textlength(ch,font=f)+sp
    f1=ImageFont.truetype(SERIF,108); f1.set_variation_by_axes([700])
    ctext("Par toi",f1,250,(255,255,255,255))
    ctext("je suis fort",f1,370,(244,205,120,255))
    ctext("AYLE &CO",ImageFont.truetype(MED,38),515,(235,235,235,235),sp=14)
    ctext("CHANT DE LOUANGE",ImageFont.truetype(MED,30),H-150,(230,230,230,210),sp=10)
    logo=Image.open('/home/claude/videos-ayle/outils/logo/ayleco_overlay.png').convert('RGBA')
    lg=logo.resize((300,147)); im.alpha_composite(lg,((W-300)//2,60))
    im.convert('RGB').save('poster.jpg',quality=95)
def ass(t0,t1,name):
    def ts(s):
        s=max(0,s); h=int(s//3600); m=int(s%3600//60); return f"{h}:{m:02d}:{s%60:05.2f}"
    out=["[Script Info]","ScriptType: v4.00+","PlayResX: 1080","PlayResY: 1920","WrapStyle: 0","",
    "[V4+ Styles]","Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
    "Style: L,Lora,72,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,-1,0,0,0,100,100,0,0,1,4,3,2,70,70,300,1","",
    "[Events]","Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"]
    for a,b,x in L:
        if b<=t0 or a>=t1: continue
        b2=min(b,a+6.0)
        x=x.replace("fort","{\\c&H78CDF4&}fort{\\c&HFFFFFF&}").replace("Jésus","{\\c&H78CDF4&}Jésus{\\c&HFFFFFF&}")
        out.append(f"Dialogue: 0,{ts(a-t0)},{ts(b2-t0-0.1)},L,,0,0,0,,{{\\fad(250,250)}}{x}")
    open(name,'w',encoding='utf-8').write("\n".join(out)+"\n")
if __name__=="__main__":
    poster()
