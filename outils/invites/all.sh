# bash all.sh <dossier> : bases, voix, rendus dans out/
export JOB=$1; cd $JOB; mkdir -p out; log(){ echo "$(date +%T) $*" >> prog.txt; }
if [ ! -f base.ok ]; then python3 - <<'P'
import os,sys,subprocess;J=os.environ['JOB'];sys.path.insert(0,J)
from conf import *
import numpy as np
from PIL import Image
h=int(CROP[1]*1.5)//2*2;a=np.full((h,1080),255,np.float32);a[h-110:]=(np.linspace(1,0,110)**.9*255)[:,None];Image.fromarray(a.astype(np.uint8)).save(J+'/m.png')
for o,S in SEG.items():
    f='';D=sum(b-a for a,b in S)
    for i,(a,b) in enumerate(S): f+=f'[0:v]trim={a}:{b},setpts=PTS-STARTPTS[s{i}];'
    f+=''.join(f'[s{i}]' for i in range(len(S)))+f"concat=n={len(S)}:v=1,crop=720:{CROP[1]}:0:{CROP[0]},scale=1080:{h}:flags=lanczos,format=yuva420p[p];movie={J}/m.png,loop=-1:1,format=gray[m];[p][m]alphamerge[q];[1:v][q]overlay=0:0:shortest=1,eq=contrast=1.05:saturation=1.06,unsharp=5:5:0.5,format=yuv420p[v]"
    subprocess.run(['ffmpeg','-v','error','-y','-i',J+'/src.mp4','-f','lavfi','-i','color=c=0x090d1a:s=1080x1920:r=30','-filter_complex',f,'-map','[v]','-t',f'{D:.3f}','-an','-r','30','-c:v','libx264','-crf','15','-preset','veryfast',f'{J}/b_{o}.mp4'],check=True)
P
touch base.ok; fi; log bases
O=$(python3 -c "import sys;sys.path.insert(0,'$JOB');from conf import *;print(','.join(SEG))")
for l in fr en es pt zh ja; do
 [ $l != en ] && { python3 /home/claude/pv/dub2.py $l 2>/dev/null >> dub.txt; ffmpeg -v error -y -i src.mp4 -i dub_$l.wav -filter_complex "[0:a]aresample=48000,aformat=channel_layouts=stereo,volume=${BED:-0.16}[o];[1:a]aresample=48000,aformat=channel_layouts=stereo,highpass=f=80,acompressor=threshold=-20dB:ratio=3:attack=8:release=120,volume=1.5[d];[o][d]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.9[a]" -map "[a]" mix_$l.wav; }
 python3 /home/claude/pv/rend.py $l $O >> prog.txt 2>&1; log $l; done; log FINI
