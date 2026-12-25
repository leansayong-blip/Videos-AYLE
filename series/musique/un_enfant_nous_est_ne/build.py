import json,sys
L=json.load(open('lyr.json'))
GOLD="{\\c&H46C8FF&}"; WH="{\\c&HFFFFFF&}"
HL=["Un enfant nous est né","Prince de la paix","Gloire à Dieu","lumière"]
def ass(t0,t1,name):
    def ts(s):
        s=max(0,s); h=int(s//3600); m=int(s%3600//60); return f"{h}:{m:02d}:{s%60:05.2f}"
    out=["[Script Info]","ScriptType: v4.00+","PlayResX: 1080","PlayResY: 1920","WrapStyle: 0","",
    "[V4+ Styles]","Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
    "Style: L,Inter ExtraBold,64,&H00FFFFFF,&H00FFFFFF,&H8C1E0A05,&H8C1E0A05,-1,0,0,0,100,100,0,0,3,14,0,2,70,70,300,1","",
    "[Events]","Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"]
    for a,b,x in L:
        if b<=t0 or a>=t1: continue
        b2=min(b+0.4,a+5.5)
        for h in HL: x=x.replace(h,GOLD+h+WH)
        out.append(f"Dialogue: 0,{ts(a-t0)},{ts(min(b2,t1)-t0-0.05)},L,,0,0,0,,{{\\fad(150,150)}}{x}")
    open(name,'w',encoding='utf-8').write("\n".join(out)+"\n")
ass(0,178.24,'full.ass'); ass(108.4,143.4,'s1.ass'); ass(25.5,60.5,'s2.ass')
