# attend la fin d'Ejay 03, refait sa voix FR, puis Philip Mitchell, puis Ejay 01 sans l'ancien credit
cd /home/claude; until grep -q FINI gg3/prog.txt; do sleep 5; done
export JOB=/home/claude/gg3; cd $JOB; python3 ../pv/dub2.py fr 2>/dev/null >> dub.txt; ffmpeg -v error -y -i src.mp4 -i dub_fr.wav -filter_complex "[0:a]aresample=48000,aformat=channel_layouts=stereo,volume=0.16[o];[1:a]aresample=48000,aformat=channel_layouts=stereo,highpass=f=80,acompressor=threshold=-20dB:ratio=3:attack=8:release=120,volume=1.5[d];[o][d]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.9[a]" -map "[a]" mix_fr.wav; python3 ../pv/rend.py fr full,s1,s2 >> prog.txt; echo FR2 >> prog.txt
bash /home/claude/pv/all.sh /home/claude/ph1
