import sys
def caps(segs, off=0.0, maxc=34):
    out=[]
    for s,e,t in segs:
        words=t.split(); chunks=[]; cur=[]
        for w in words:
            if cur and len(" ".join(cur+[w]).replace('*',''))>maxc: chunks.append(cur); cur=[w]
            else: cur.append(w)
        chunks.append(cur)
        tot=sum(len(" ".join(c).replace('*','')) for c in chunks); t0=s
        for c in chunks:
            d=(e-s)*len(" ".join(c).replace('*',''))/tot
            out.append((round(t0+off,2),round(t0+d+off-0.04,2)," ".join(c))); t0+=d
    return out
