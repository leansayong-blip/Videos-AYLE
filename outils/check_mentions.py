#!/usr/bin/env python3
"""Refuse un titre/une legende qui parle de la fabrication par IA. Usage : check_mentions.py fichier.txt (ou stdin)"""
import re,sys
t=open(sys.argv[1]).read() if len(sys.argv)>1 else sys.stdin.read()
IA=r"(?:l['’]\s*|une\s+|an?\s+)?(?:ia|i\.a\.|ai|intelligence artificielle|artificial intelligence)\b"
P=[r"\b(?:aide|assistance|help)\s+(?:de\s+|d['’]\s*|of\s+)"+IA,
   r"\b(?:g[ée]n[ée]r\w+|cr[ée]{2,3}s?|r[ée]dig\w+|r[ée]alis\w+|faite?s?|produite?s?|[ée]crite?s?|assist\w+|made|generated|created|written|powered)\s+(?:en partie\s+)?(?:par|avec|gr[âa]ce [àa]|with|by|using)\s+"+IA,
   r"\b(?:contenu|image|images|vid[ée]o|musique|voix|personnage|pr[ée]sentateur)\s+(?:en partie\s+)?IA\b"]
bad=[m.group(0) for x in P for m in re.finditer(x,t,re.I)]
bad+=re.findall(r"\b(?:elevenlabs|vidiq|kling|suno|claude|chatgpt|unsplash|pexels|reddit|ai-generated)\b",t,re.I)
bad+=re.findall(r"#(?:ia|ai|aigenerated|aiart|madewithai)\b",t,re.I)
n=len(re.findall(r"#\w+",t))
if n>5: bad.append(f"{n} hashtags, maximum 5")
if bad: print("REFUSE :",bad); sys.exit(1)
print("OK")
