# bases sans texte : 1=nom 2=segments "a-b,a-b" 3=fin du cadrage court (s, temps de sortie)
mk(){ n=$1; segs=$2; A=$3; f=""; i=0; c=""; D=$(python3 -c "print(round(sum(float(x.split(chr(45))[1])-float(x.split(chr(45))[0]) for x in \"$segs\".split(\",\")),3))");
 for s in ${segs//,/ }; do a=${s%-*}; b=${s#*-}; f="$f[0:v]trim=$a:$b,setpts=PTS-STARTPTS[s$i];"; c="$c[s$i]"; i=$((i+1)); done
 ffmpeg -v error -y -i src.mp4 -f lavfi -i "color=c=0x090d1a:s=1080x1920:r=30" -filter_complex "${f}${c}concat=n=$i:v=1,split=2[p][q];\
[p]crop=720:568:0:0,scale=1080:852:flags=lanczos,format=yuva420p[pa];[q]crop=720:732:0:0,scale=1080:1098:flags=lanczos,format=yuva420p[qa];\
movie=mA.png,loop=-1:1,format=gray[ma];movie=mB.png,loop=-1:1,format=gray[mb];[pa][ma]alphamerge[pm];[qa][mb]alphamerge[qm];\
[1:v][qm]overlay=0:0:shortest=1[x];[x][pm]overlay=0:0:enable='lt(t,$A)':shortest=1,drawbox=x=0:y=852:w=1080:h=248:color=0x090d1a:t=fill:enable='lt(t,$A)',eq=contrast=1.05:saturation=1.08,unsharp=5:5:0.5,format=yuv420p[v]" -map "[v]" -t $D -an -r 30 -c:v libx264 -crf 15 -preset veryfast b_$n.mp4; ffprobe -v error -show_entries format=duration -of csv=p=0 b_$n.mp4; }
python3 - <<'P'
import numpy as np
from PIL import Image
for n,h,r in(('mA',852,110),('mB',1098,130)):
    a=np.full((h,1080),255,np.float32);a[h-r:]=(np.linspace(1,0,r)**.9*255)[:,None];Image.fromarray(a.astype(np.uint8)).save(n+'.png')
P
mk s1 0-10.05,31.15-72.95 8.97
: s2 deja fait
mk s3 97.15-151.95 5
mk s4 151.95-225.3 5
mk s5 225.45-288.35 5
mk full 0-288.35 8.97
