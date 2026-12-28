#!/usr/bin/env python3
"""Paroles calees Suno -> lyr.json. Usage : suno_lyr.py alignement.json lyr.json (sortie de audio-lyrics-alignment)"""
import json,sys,re
W=json.load(open(sys.argv[1]))["words"]; L=[]; cur=None
for w in W:
    parts=w["word"].split("\n")
    if cur is None: cur=[w["start_s"],w["end_s"],parts[-1]]; continue
    if len(parts)>1:
        cur[2]+=parts[0]; L.append(cur); cur=[w["start_s"],w["end_s"],parts[-1]]
    else: cur[2]+=w["word"]; cur[1]=w["end_s"]
L.append(cur)
L=[[round(a,2),round(b,2),re.sub(r"[,.]$","",t.strip())] for a,b,t in L if t.strip()]
for i in range(len(L)-1): L[i][1]=round(min(L[i][1]+0.4,max(L[i+1][0]-0.03,L[i][1]-0.05)),2)
json.dump(L,open(sys.argv[2],"w"),ensure_ascii=False,indent=0)
print(len(L),"lignes"); [print(x) for x in L]
