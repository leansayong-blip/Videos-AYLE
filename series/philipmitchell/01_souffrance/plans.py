import subprocess
# debut, y, mode : m = 720x640, z = zoom 639x568 depuis x (plans dont le texte incruste est plus haut), p, still
P=[(0,50,'m'),(5.4,70,'z81'),(7.2333,0,'z60'),(9.8333,70,'z81'),(10.2333,0,'m'),(11.1667,0,'z40'),(13.3333,100,'m'),(15.5667,0,'still'),(19.7333,20,'m'),(22.0667,50,'m'),(24.8,0,'p'),(28.5,60,'m'),(33.8333,50,'z40'),(34.6333,80,'m'),(55.4,0,'m'),(57.0667,55,'z81'),(58.9,60,'m'),(61.5,100,'m'),(63.45,None,None)]
f='';n=len(P)-1
for i in range(n):
    a,y,m=P[i];b=P[i+1][0];N=round(b*30)-round(a*30)
    if m=='still': f+=f"[1:v]scale=1278:1136:flags=lanczos,zoompan=z='1+0.0006*on':d={N}:x='iw/2-iw/zoom/2':y='ih*0.75-ih/zoom*0.75':s=720x640:fps=30,setsar=1,format=yuv420p[s{i}];"
    else:
        c=f'crop=720:640:0:{y}' if m=='m' else ('crop=568:505:70:0,scale=720:640:flags=lanczos' if m=='p' else f'crop=639:568:{m[1:]}:{y},scale=720:640:flags=lanczos')
        f+=f"[0:v]trim=start_frame={round(a*30)}:end_frame={round(b*30)},setpts=PTS-STARTPTS,{c},setsar=1,fps=30,format=yuv420p[s{i}];"
f+=''.join(f'[s{i}]' for i in range(n))+f'concat=n={n}:v=1,pad=720:1280:0:0[v]'
subprocess.run(['ffmpeg','-v','error','-y','-ss','15.95','-i','orig.mp4','-frames:v','1','-vf','crop=639:568:40:712','st.png'],check=True)
subprocess.run(['ffmpeg','-v','error','-y','-i','orig.mp4','-i','st.png','-filter_complex',f,'-map','[v]','-map','0:a','-c:v','libx264','-crf','12','-preset','veryfast','-c:a','copy','src.mp4'],check=True)
