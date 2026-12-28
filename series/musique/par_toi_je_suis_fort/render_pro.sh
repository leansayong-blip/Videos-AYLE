#!/bin/bash
# $1 nom, $2 debut, $3 duree, $4 ass
n=$1; ss=$2; du=$3; a=$4; fr=$(python3 -c "print(int($du*30))")
ffmpeg -nostdin -v error -y -loop 1 -framerate 30 -t $du -i poster.jpg -ss $ss -t $du -i song.mp3 -filter_complex "[0:v]scale=1296:2304,zoompan=z='1+0.08*on/$fr':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=30,ass=$a,format=yuv420p[v];[1:a]afade=t=in:st=0:d=0.6,afade=t=out:st=$(python3 -c "print($du-1.8)"):d=1.8[a]" -map "[v]" -map "[a]" -c:v libx264 -preset veryfast -crf 20 -c:a aac -b:a 192k -movflags +faststart $n.tmp.mp4 && mv $n.tmp.mp4 $n.mp4
