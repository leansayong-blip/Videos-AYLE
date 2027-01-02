cd /home/claude/gg2; log(){ echo "$(date +%T) $*" >> prog.txt; }
mix(){ ffmpeg -v error -y -i en.m4a -i dub_$1.wav -filter_complex "[0:a]aresample=48000,volume=0.13*3[o];[1:a]aresample=48000,aformat=channel_layouts=stereo,highpass=f=80,acompressor=threshold=-20dB:ratio=3:attack=8:release=120,volume=1.5[d];[o][d]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.9[a]" -map "[a]" mix_$1.wav; }
bash base2.sh >> prog.txt 2>&1; log bases
python3 dub2.py fr 2>/dev/null >> dub.txt; mix fr; log fr_voix
python3 rend.py fr s1,s2,s3,s4,s5,full >> prog.txt 2>&1; log fr
python3 rend.py en s1,s2,s3,s4,s5,full >> prog.txt 2>&1; log en
for l in es pt zh ja; do python3 dub2.py $l 2>/dev/null >> dub.txt; mix $l; log ${l}_voix; python3 rend.py $l s1,s2,s3,s4,s5,full >> prog.txt 2>&1; log $l; done; log FINI
