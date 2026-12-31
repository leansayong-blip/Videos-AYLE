import sys,subprocess,numpy as np,re
from PIL import Image,ImageDraw,ImageFont,ImageFilter
# (fin, EN "t mot|t mot", FR, PT, ZH, ES, JA) ; *mot* = jaune
P=[
(2.6,"0.1 This|1.2 makes you|1.6 stupid.","Ce téléphone te rend *bête*.","Isto deixa-te *estúpido*.","这东西让你*变笨*。","Esto te vuelve *tonto*.","これは君を*愚かにする*。"),
(5.05,"2.65 Lift your|3.05 phone|3.4 in the air.","Lève ton *téléphone* en l'air.","Levanta o teu *telemóvel*.","把你的*手机*举起来。","Levanta tu *teléfono*.","*スマホ*を上げてみて。"),
(6.88,"5.1 Have you|5.9 noticed this?","Tu as *remarqué* ?","Já *reparaste* nisto?","你有没有*发现*？","¿Te has *dado cuenta*?","*気づいた*ことある？"),
(8.85,"6.9 When you|7.35 stay on the|7.85 phone,|8.35 you swipe.","Quand tu restes sur ton téléphone, tu *fais défiler*.","Quando ficas no telemóvel, vais *deslizando*.","你一拿起手机，就*不停地刷*。","Cuando te quedas en el teléfono, *deslizas*.","スマホを見ていると、*スワイプ*する。"),
(10.85,"8.85 You came to|9.85 watch one|10.3 video,","Tu venais voir *une seule* vidéo,","Vieste ver *um* vídeo,","你本来只想看*一个*视频，","Viniste a ver *un* video,","動画を*1本だけ*見るつもりが、"),
(13.35,"10.85 but now|11.35 you've|11.85 watched 20|12.35 videos.","et tu en as déjà regardé *20*.","e já viste *20*.","结果已经看了*20个*。","y ya has visto *20*.","もう*20本*も見ている。"),
(16.35,"13.35 Now it's|13.85 four hours.|14.85 Now it's|15.35 five hours.","Ça fait quatre heures. Puis *cinq heures*.","Já lá vão quatro horas. Agora *cinco*.","四个小时过去了。*五个小时*了。","Ya van cuatro horas. Ahora *cinco*.","4時間たった。もう*5時間*だ。"),
(19.2,"16.35 If I ask you|17.35 what you|17.6 learned,|17.9 you learned|18.35 nothing","Si je te demande ce que tu as appris : *rien*.","Se te perguntar o que aprendeste: *nada*.","如果我问你学到了什么——*什么也没有*。","Si te pregunto qué aprendiste: *nada*.","何を学んだかと聞けば、*何もない*。"),
(21.85,"19.2 because it|19.6 was|19.85 happening|20.35 rapidly.","Parce que tout défilait *trop vite*.","Porque tudo passava *depressa demais*.","因为一切都*太快了*。","Porque todo pasaba *muy rápido*.","すべてが*速すぎた*から。"),
(24.85,"21.85 Now you're|22.35 training|22.85 your mind|23.85 not to be|24.35 able to","Tu entraînes ton *cerveau* à ne plus pouvoir","Estás a treinar a tua *mente* para não conseguir","你在训练你的*大脑*，","Estás entrenando tu *mente* para no poder","君は自分の*心*を訓練している。"),
(26.35,"24.85 spend time|25.35 on one|25.85 thing.","rester sur *une seule chose*.","ficar *numa só coisa*.","让它无法*专注于一件事*。","quedarse en *una sola cosa*.","*一つのこと*に向き合えないように。"),
(27.85,"26.35 because|26.85 social|27.35 media,","Parce que les *réseaux sociaux*,","Porque nas *redes sociais*,","因为*社交媒体*，","Porque en las *redes sociales*,","*SNS*では、"),
(30.35,"27.85 the more you|28.35 consume|28.85 those short-|29.35 form|29.85 contents,","plus tu consommes ces *contenus courts*,","quanto mais consomes esses *conteúdos curtos*,","你看的*短视频*越多，","cuanto más consumes esos *contenidos cortos*,","*短い動画*を見れば見るほど、"),
(32.7,"30.35 it kills|30.85 your ability|31.35 to focus.","plus ça *tue* ta concentration.","mais *matam* a tua concentração.","你的专注力就越被*扼杀*。","más *matan* tu concentración.","集中力が*殺されていく*。"),
(35.35,"32.75 Now you|33.35 wonder why|33.85 you can't|34.35 spend time|34.85 in prayer","Et tu te demandes pourquoi tu n'arrives pas à *prier*","E perguntas-te porque não consegues *orar*","然后你纳闷，为什么自己无法","Y te preguntas por qué no puedes *orar*","そして君は不思議に思う。なぜ"),
(37.3,"35.35 for long|35.85 amounts of|36.35 time.","*longtemps*.","durante *muito tempo*.","*长时间祷告*。","por *mucho tiempo*.","*長く祈れない*のかと。"),
(38.55,"37.35 Why you|37.85 can't spend|38.35 time","Pourquoi tu n'arrives pas à rester","Porque não consegues ficar","为什么你无法","Por qué no puedes quedarte","なぜ、"),
(40.95,"38.55 in the|38.85 presence of|39.35 God for long|40.35 amounts of|40.7 time.","longtemps dans la *présence de Dieu*.","muito tempo na *presença de Deus*.","长久待在*神的同在*里。","mucho tiempo en la *presencia de Dios*.","*神の臨在*の中に長くいられないのかと。"),
(42.85,"40.95 It is|41.35 because you|41.85 have trained|42.35 your mind","C'est parce que tu as *entraîné* ton esprit","É porque *treinaste* a tua mente","因为你已经把大脑*训练*成","Es porque *entrenaste* tu mente","それは君が自分の心を*慣らした*から。"),
(44.85,"42.85 not to focus|43.85 on one|44.35 thing.","à ne jamais se fixer sur *une chose*.","a não se focar *numa só coisa*.","无法专注于*一件事*。","para no enfocarse en *una sola cosa*.","*一つのこと*に集中しないように。"),
(46.65,"44.85 It gives you|45.35 multiple|46.35 emotions","Ça te donne plein d'*émotions*,","Isso dá-te *muitas emoções*,","它给你*各种情绪*，","Te da *muchas emociones*,","*いろいろな感情*を与えて、"),
(50.85,"46.65 and|46.85 it's satisfying|47.85 something|49.35 inside of|49.85 yourself.","et ça *satisfait* quelque chose en toi.","e *satisfaz* algo dentro de ti.","*满足*你里面的某种东西。","y *satisface* algo dentro de ti.","君の中の何かを*満たしている*。"),
(53.35,"50.85 You know, the|51.85 art of God's|52.85 presence","Tu sais, l'art de voir la *présence de Dieu*","Sabes, a arte de ter a *presença de Deus*","你知道吗，让*神的同在*","Sabes, el arte de que la *presencia de Dios*","*神の臨在*が"),
(55.35,"53.35 resting on|53.85 man requires|54.35 waiting.","reposer sur un homme demande d'*attendre*.","a repousar sobre alguém exige *esperar*.","停留在人身上，需要*等候*。","repose sobre alguien exige *esperar*.","人の上に留まるには、*待つこと*がいる。"),
(57.35,"55.35 It means I|55.85 may not feel|56.35 nine different|56.85 emotions,","Je ne ressentirai peut-être pas *neuf émotions*,","Talvez eu não sinta *nove emoções*,","也许我感受不到*九种情绪*，","Quizá no sienta *nueve emociones*,","*九つもの感情*は感じないかもしれない。"),
(58.85,"57.35 but I choose|58.35 to wait.","mais je choisis d'*attendre*.","mas escolho *esperar*.","但我选择*等候*。","pero elijo *esperar*.","それでも私は*待つ*ことを選ぶ。"),
(62.35,"58.85 When you've|59.35 made|59.85 yourself|60.85 accustomed","Quand tu t'es *habitué*","Quando te *habituaste*","当你已经*习惯*","Cuando te has *acostumbrado*","君がもう、"),
(64.85,"62.35 to being|62.85 satisfied by|63.85 multiple|64.35 emotions,","à être comblé par *mille émotions*,","a ser saciado por *mil emoções*,","被*各种情绪*满足，","a saciarte con *mil emociones*,","*多くの感情*で満たされることに慣れたら、"),
(66.35,"64.85 what do you|65.15 think|65.35 happens to|65.85 you","que se passe-t-il, à ton avis,","o que achas que acontece","你觉得会怎样，","¿qué crees que pasa","どうなると思う？"),
(67.85,"66.35 when you sit|66.85 down to|67.35 wait?","quand tu t'assois pour *attendre* ?","quando te sentas para *esperar*?","当你坐下来*等候*时？","cuando te sientas a *esperar*?","座って*待とう*とするとき。"),
(69.35,"67.85 Ideas start|68.35 to cross|68.85 your mind.","Des *idées* surgissent.","Começam a surgir *pensamentos*.","各种*念头*开始冒出来。","Empiezan a cruzarse *pensamientos*.","*雑念*が浮かんでくる。"),
(72.35,"69.35 You have this:|69.85 I gotta pick up|70.6 my|70.85 phone.","Et là : « Il faut que je prenne mon *téléphone*. »","E pensas: «Tenho de pegar no *telemóvel*.»","你会想：“我得拿起*手机*。”","Y piensas: «Tengo que tomar mi *teléfono*».","「*スマホ*を取らなきゃ」と。"),
(75.45,"72.35 And all of|72.85 the|73.35 entertainment|73.85 that we|74.35 consume,","Et tout ce *divertissement* qu'on consomme,","E todo o *entretenimento* que consumimos,","我们消费的所有*娱乐*，","Y todo el *entretenimiento* que consumimos,","私たちが消費する*娯楽*のすべては、"),
(77.85,"75.45 it is|75.85 usually|76.35 there to|76.85 push us away|77.35 from God.","est souvent là pour nous *éloigner de Dieu*.","costuma estar ali para nos *afastar de Deus*.","往往是为了使我们*远离神*。","suele estar ahí para *alejarnos de Dios*.","たいてい私たちを*神から遠ざける*ためにある。"),
(79.5,"77.85 Check|78.2 it.","*Vérifie*.","*Repara nisso*.","你*留意看看*。","*Compruébalo*.","*確かめてみて*。"),
]
T={'en':("WHY YOU CAN'T\n*PRAY* FOR LONG","Message:"),'fr':("POURQUOI TU N'ARRIVES\nPAS À *PRIER* LONGTEMPS","Message :"),'pt':("PORQUE NÃO CONSEGUES\n*ORAR* MUITO TEMPO","Mensagem:"),
'zh':("为什么你无法\n*长久祷告*","信息："),'es':("POR QUÉ NO PUEDES\n*ORAR* MUCHO TIEMPO","Mensaje:"),'ja':("なぜ長く\n*祈れない*のか","メッセージ：")}
IDX={'fr':2,'pt':3,'zh':4,'es':5,'ja':6}
W,H,Y=1080,1920,(255,214,51)
def F(l,s):
    if l in('zh','ja'): return ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc',s,index=2 if l=='zh' else 0)
    return ImageFont.truetype('/usr/share/fonts/opentype/inter/InterDisplay-ExtraBold.otf',s)
def FS(l,s):
    if l in('zh','ja'): return ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',s,index=2 if l=='zh' else 0)
    return ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-SemiBold.otf',s)
def toks(txt,l):
    """liste (mot, jaune, espace avant)"""
    out=[];trail=False
    if l in('zh','ja'):
        import budoux
        ps=budoux.load_default_japanese_parser() if l=='ja' else budoux.load_default_simplified_chinese_parser()
        flags=[];pl=''
        for k,part in enumerate(txt.split('*')): pl+=part;flags+=[k%2==1]*len(part)
        i=0
        for ph in ps.parse(pl):
            first=True
            j=0
            while j<len(ph):
                e=j
                while e<len(ph) and flags[i+e]==flags[i+j]: e+=1
                out.append([ph[j:e],flags[i+j],first]);first=False;j=e
            i+=len(ph)
        return out
    for k,part in enumerate(txt.split('*')):
        y=k%2==1
        if l in('zh','ja'):
            import unicodedata
            for ch in part:
                if out and (ch in '。，？：”」！、—ーっゃゅょ' or ch.isdigit() and out[-1][0][-1].isdigit()): out[-1][0]+=ch
                elif out and out[-1][0][-1] in '“「': out[-1][0]+=ch
                else: out.append([ch,y,False])
        else:
            for m in re.finditer(r'(\s*)(\S+)',part):
                out.append([m[2],y,bool(m[1]) or trail or not out]);trail=False
            if part: trail=part[-1].isspace()
    return out
def layout(d,tk,f,maxw):
    sp=0 if L in('zh','ja') else d.textlength(' ',font=f);lines=[[]];w=0
    units=[]
    for t in tk:
        if units and not t[2]: units[-1].append(t)
        else: units.append([t])
    for u in units:
        uw=sum(d.textlength(t[0],font=f) for t in u);g=sp if u[0][2] and lines[-1] else 0
        if w+g+uw>maxw and lines[-1]: lines.append([]);w=0;g=0
        for t in u: 
            lines[-1].append((t,w+(g if t is u[0] else 0)));w+=d.textlength(t[0],font=f)+(g if t is u[0] else 0)
    def lw(li): return li[-1][1]+d.textlength(li[-1][0][0],font=f)
    return lines,[lw(x) for x in lines]
def draw_block(tk,l,cy,size,maxw,maxl,colors,stroke=5,lh=1.16):
    img=Image.new('RGBA',(W,H),(0,0,0,0));d=ImageDraw.Draw(img)
    while True:
        f=F(l,size);lines,ws=layout(d,tk,f,maxw)
        bal=lines
        if len(lines)<=maxl: break
        size-=4
    n=len(lines)
    if n>1:   # equilibrer
        mw=maxw
        while mw>maxw*0.45:
            li2,w2=layout(d,tk,f,mw-20)
            if len(li2)>n: break
            mw-=20;lines,ws=li2,w2
    LH=size*lh;y0=cy-LH*len(lines)/2;k=0
    sh=Image.new('RGBA',(W,H),(0,0,0,0));sd=ImageDraw.Draw(sh);items=[]
    for i,(li,wd) in enumerate(zip(lines,ws)):
        for t,x in li: items.append((t[0],(W-wd)/2+x,y0+i*LH,colors(k,t)));k+=1
    for s,x,y,c in items: sd.text((x+3,y+6),s,font=f,fill=(0,0,0,210),stroke_width=stroke,stroke_fill=(0,0,0,210))
    img=sh.filter(ImageFilter.GaussianBlur(7));d=ImageDraw.Draw(img)
    for s,x,y,c in items: d.text((x,y),s,font=f,fill=c,stroke_width=stroke,stroke_fill=(6,9,18,255))
    return img
L=sys.argv[1]
logo=Image.open('/home/claude/videos-ayle/outils/logo/ayleco_overlay.png').convert('RGBA')
def credits(cy=1500):
    img=Image.new('RGBA',(W,H),(0,0,0,0));d=ImageDraw.Draw(img);f=FS(L,34);g=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-SemiBold.otf',34)
    a=T[L][1];b=' @ejaynewton';wa=d.textlength(a,font=f);wb=d.textlength(b,font=g);x=(W-wa-wb)/2
    d.text((x,cy),a,font=f,fill=(205,210,222,255),anchor='ls');d.text((x+wa,cy),b,font=g,fill=(255,255,255,255),anchor='ls')
    d.text((W/2,cy+48),'@greatgrace  ·  @433church',font=g,fill=(255,255,255,255),anchor='ms')
    s={'fr':'Voix doublée en français','pt':'Voz dobrada em português','zh':'中文配音','es':'Voz doblada al español','ja':'日本語吹き替え'}.get(L)
    if s and not (cy==1468): d.text((W/2,cy+98),s,font=FS(L,28),fill=(255,214,51,235),anchor='ms')
    return img
def title(cy,size): 
    tx=T[L][0]; ims=[]
    out=Image.new('RGBA',(W,H),(0,0,0,0));ls=tx.split('\n')
    for i,s in enumerate(ls):
        out.alpha_composite(draw_block(toks(s,L),L,cy+(i-.5)*size*1.12,size,1000,1,lambda k,t:(Y if t[1] else (255,255,255))+(255,),7))
    return out
TS={'en':112,'fr':84,'pt':84,'zh':128,'es':100,'ja':136}[L]
static=Image.new('RGBA',(W,H),(0,0,0,0));static.alpha_composite(logo,(36,90));static.alpha_composite(credits())
intro=static.copy();intro.alpha_composite(title(975,TS))
def cap(i,t):
    p=P[i];cy=1290
    if L=='en':
        ch=[c.split(' ',1) for c in p[1].split('|')];tk=[];own=[]
        for j,(a,s) in enumerate(ch):
            for w in s.split(' '): tk.append([w,False,True]);own.append(j)
        for j in range(len(tk)-1,0,-1):
            if tk[j-1][0].endswith('-'): tk[j][2]=False
        cur=max([j for j,(a,s) in enumerate(ch) if float(a)<=t+1e-6] or [0])
        return ('en',i,cur),lambda:draw_block(tk,L,cy,88,960,3,lambda k,_:(Y+(255,)) if own[k]==cur else ((255,255,255,255) if own[k]<cur else (255,255,255,120)))
    return (L,i),lambda:draw_block(toks(p[IDX[L]],L),L,cy,84 if L not in('zh','ja') else 82,960,3,lambda k,q:(Y if q[1] else (255,255,255))+(255,))
starts=[0]+[p[0] for p in P[:-1]]
N=2384;fw=W*H*3
rd=subprocess.Popen(['ffmpeg','-v','error','-i','base.mp4','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE,bufsize=fw)
only=len(sys.argv)>2
def dark(cut):
    a=np.zeros(H,np.float32);a[cut:]=.80;r=130;a[cut-r:cut]=np.linspace(0,.80,r)**1.4
    return a[:,None,None]
D1,D2=dark(850),dark(1098);NV=np.array([9,13,26],np.float32)
def over(fr,im):
    a=np.asarray(im,np.float32);al=a[...,3:]/255;return (fr*(1-al)+a[...,:3]*al)
def base_dark(fr,t):
    m=D1 if t<6.53 else D2;return fr*(1-m)+NV*m
# couverture : image 4.8 s, recadree sur lui
im=Image.open('f48.png').convert('RGB').crop((64,0,592,566)).resize((1080,1158),Image.LANCZOS)
from PIL import ImageEnhance
im=ImageEnhance.Contrast(ImageEnhance.Color(im).enhance(1.12)).enhance(1.08).filter(ImageFilter.UnsharpMask(3,70,2))
bg=np.zeros((H,W,3),np.float32)+NV;a=np.ones(H,np.float32);a[1158:]=0;a[958:1158]=np.linspace(1,0,200)**0.8
full=np.zeros((H,W,3),np.float32);full[:1158]=np.asarray(im,np.float32)
bg=bg*(1-a[:,None,None])+full*a[:,None,None]
cv=Image.new('RGBA',(W,H),(0,0,0,0));cv.alpha_composite(title(1230,int(TS*1.1)));cv.alpha_composite(credits(1468));cv.alpha_composite(logo,((W-388)//2-10,1530))
cover=over(bg,cv).clip(0,255).astype(np.uint8);Image.fromarray(cover).save(f'cover_{L}.jpg',quality=93)
if only:
    sheet=Image.new('RGB',(270*len(P)//2+270,960));n=0
    for i,p in enumerate(P):
        t=(starts[i]+p[0])/2;k,fn=cap(i,t);bg=Image.new('RGBA',(W,H),(20,26,44,255));bg.alpha_composite(intro if t<6.5 else static);bg.alpha_composite(fn())
        c=bg.convert('RGB').crop((0,1100,1080,1560)).resize((360,153));
        if i==0: sheet=Image.new('RGB',(360*5,153*7))
        sheet.paste(c,((i%5)*360,(i//5)*153))
    sheet.save(f'sheet_{L}.png');rd.kill();sys.exit()
wr=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-i',('son.m4a' if L=='en' else f'son_{L}.m4a'),'-map','0:v','-map','1:a','-c:v','libx264','-crf','20','-preset','veryfast','-maxrate','8M','-bufsize','16M','-pix_fmt','yuv420p','-c:a','copy','-movflags','+faststart','-shortest',f'gg_{L}.mp4'],stdin=subprocess.PIPE)
y0=60;cache={};last=None
for n in range(N):
    b=rd.stdout.read(fw)
    if len(b)<fw: break
    t=n/30
    if n<12: wr.stdin.write(cover.tobytes());continue
    i=next((j for j,p in enumerate(P) if t<p[0]),len(P)-1)
    k,fn=cap(i,t);key=(k,t<6.53)
    if key!=last:
        lay=(intro if t<6.53 else static).copy();lay.alpha_composite(fn());a=np.asarray(lay,np.float32)
        al=a[...,3:]/255;pre=a[...,:3]*al;m=D1 if t<6.53 else D2;mul=(1-m)*(1-al);add=NV*m*(1-al)+pre;last=key
    fr=np.frombuffer(b,np.uint8).reshape(H,W,3)
    wr.stdin.write((fr*mul+add).clip(0,255).astype(np.uint8).tobytes())
wr.stdin.close();wr.wait();print(L,'ok')
