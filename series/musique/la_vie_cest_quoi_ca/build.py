import json
from PIL import Image,ImageDraw,ImageFont
W,H=1080,1920
L=[x for x in json.load(open('lyr.json')) if not x[2].startswith('[')]
XB="/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
MED="/usr/share/fonts/opentype/inter/InterDisplay-Medium.otf"
def poster():
    bg=Image.open('cover.jpg').convert('RGB').resize((W,H))
    ov=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(ov)
    for y in range(820): d.line([(0,y),(W,y)],fill=(8,0,20,int(170*(1-y/820))))
    for y in range(H-450,H): d.line([(0,y),(W,y)],fill=(8,0,20,int(180*((y-(H-450))/450))))
    im=Image.alpha_composite(bg.convert('RGBA'),ov); d=ImageDraw.Draw(im)
    def ctext(t,f,y,fill,sp=0,stroke=0):
        w=d.textlength(t,font=f)+sp*(len(t)-1); x=(W-w)/2
        for ch in t:
            d.text((x+4,y+6),ch,font=f,fill=(0,0,0,160)); d.text((x,y),ch,font=f,fill=fill,stroke_width=stroke,stroke_fill=(20,0,40,255)); x+=d.textlength(ch,font=f)+sp
    f1=ImageFont.truetype(XB,124)
    ctext("LA VIE,",f1,240,(255,255,255,255),stroke=3)
    ctext("C'EST QUOI ÇA ?",ImageFont.truetype(XB,104),380,(255,196,40,255),stroke=3)
    ctext("AYLE &CO",ImageFont.truetype(MED,38),515,(240,240,240,235),sp=14)
    ctext("TRAP HUMOUR",ImageFont.truetype(MED,30),H-150,(235,235,235,215),sp=10)
    logo=Image.open('/home/claude/videos-ayle/outils/logo/ayleco_overlay.png').convert('RGBA')
    im.alpha_composite(logo.resize((300,147)),((W-300)//2,60))
    im.convert('RGB').save('poster.jpg',quality=95)
def ass(t0,t1,name):
    def ts(s):
        s=max(0,s); h=int(s//3600); m=int(s%3600//60); return f"{h}:{m:02d}:{s%60:05.2f}"
    out=["[Script Info]","ScriptType: v4.00+","PlayResX: 1080","PlayResY: 1920","WrapStyle: 0","",
    "[V4+ Styles]","Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
    "Style: L,Inter ExtraBold,66,&H00FFFFFF,&H00FFFFFF,&H8C1A0028,&H8C1A0028,-1,0,0,0,100,100,0,0,3,14,0,2,70,70,300,1","",
    "[Events]","Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"]
    for a,b,x in L:
        if b<=t0 or a>=t1: continue
        b2=min(b,a+5.0)
        x=x.replace("La vie, c'est quoi ça ?","{\\c&H28C4FF&}La vie, c'est quoi ça ?{\\c&HFFFFFF&}")
        out.append(f"Dialogue: 0,{ts(a-t0)},{ts(b2-t0-0.05)},L,,0,0,0,,{{\\fad(120,120)}}{x}")
    open(name,'w',encoding='utf-8').write("\n".join(out)+"\n")
if __name__=="__main__": poster()
