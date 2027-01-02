import json
CR={'fr':('Message : ',' (voix doublée en français)'),'en':('Message: ',''),'es':('Mensaje: ',' (voz doblada al español)'),'pt':('Mensagem: ',' (voz dobrada em português)'),'zh':('信息： ',' （中文配音）'),'ja':('メッセージ： ',' （日本語吹き替え）')}
TG={'fr':"Dieu,Jésus,foi,bible,prière,prédication,chrétien,louange,évangile,message chrétien,Ejay Newton,433 Church",'en':"God,Jesus,faith,bible,prayer,sermon,christian,christian motivation,preaching,gospel,EJ Newton,Ejay Newton,433 Church",'es':"Dios,Jesús,fe,biblia,oración,prédica,cristianos,predicación,evangelio,mensaje cristiano,Ejay Newton,433 Church",'pt':"Deus,Jesus,fé,bíblia,oração,pregação,cristão,evangelho,mensagem cristã,Ejay Newton,433 Church",'zh':"神,耶稣,信仰,圣经,祷告,讲道,基督教,基督徒,福音,Ejay Newton,433 Church",'ja':"神,イエス・キリスト,信仰,聖書,祈り,説教,クリスチャン,福音,Ejay Newton,433 Church"}
SP={'s1':{'fr':'robots,intelligence artificielle,2027','en':'robots,artificial intelligence,human skin robots,2027','es':'robots,inteligencia artificial,2027','pt':'robôs,inteligência artificial,2027','zh':'机器人,人工智能,2027','ja':'ロボット,人工知能,2027'},'s2':{'fr':'Noël,chercher Jésus','en':'Christmas,seek Jesus','es':'Navidad,buscar a Jesús','pt':'Natal,procurar Jesus','zh':'圣诞节,寻求耶稣','ja':'クリスマス,イエスを求める'},'s3':{'fr':'janvier,Janus,Alpha et Oméga,Jean 1:1','en':'January,Janus,Alpha and Omega,John 1:1','es':'enero,Jano,Alfa y Omega,Juan 1:1','pt':'janeiro,Jano,Alfa e Ómega,João 1:1','zh':'一月,雅努斯,阿拉法和俄梅戛','ja':'1月,ヤヌス,アルファとオメガ'},'s4':{'fr':'déclaration,nouveau commencement,famille','en':'declaration,new beginning,family prayer','es':'declaración,nuevo comienzo,familia','pt':'declaração,novo começo,família','zh':'宣告,新的开始,家庭','ja':'宣言,新しい始まり,家族'},'s5':{'fr':'restauration,temps perdu,espérance','en':'restoration,lost time,hope','es':'restauración,tiempo perdido,esperanza','pt':'restauração,tempo perdido,esperança','zh':'恢复,时间,盼望','ja':'回復,時間,希望'}}
SP['full']=SP['s1'];out={}
for L in open('textes.txt',encoding='utf-8'):
    if L[0]=='#' or not L.strip(): continue
    k,t,a,b,q,h=[x.strip() for x in L.split('|')];l,o=k.split('/')
    cr=lambda m:CR[l][0]+m+CR[l][1]
    base=f"{a}\n{b}\n{q}\n";tags=(SP[o][l]+','+TG[l]).split(',')
    d=dict(titre=t+('' if o=='full' or len(t)>91 else ' #shorts'),yt_ig=base+cr('@ejaynewton @433church')+'\n'+h,tiktok=base+cr('@ejaynewton @433church')+'\n'+h,tags=tags)
    assert len(d['titre'])<=100 and len(','.join(tags))<480 and h.count('#')==5;out[k]=d
assert len(out)==36;json.dump(out,open('textes.json','w'),ensure_ascii=False,indent=1);print('ok',len(out))
