#!/usr/bin/env python3
"""Ajoute les liens (chaine principale, TikTok, Instagram) a une description YouTube Ayle&Co, avant les hashtags. Une seule fois."""
import sys,os
t=sys.stdin.read().rstrip(); b=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'bloc_ayleco.txt'),encoding='utf-8').read().strip()
if '@theonefromabove' in t: print(t); sys.exit()
L=t.split('\n'); k=len(L)
while k and (not L[k-1].strip() or all(w.startswith('#') for w in L[k-1].split())): k-=1
tags='\n'.join(l for l in L[k:] if l.strip())
print('\n'.join(L[:k]).rstrip()+'\n\n'+b+('\n\n'+tags if tags else ''))
