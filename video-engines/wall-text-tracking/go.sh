
timeout 1500 python3 comp.py o view >r1.log 2>&1; grep Error r1.log
i=0;mkdir -p sq;for n in view ent kit bed big price cta;do for f in o/${n}_*.jpg;do ln -sf ../$f sq/$(printf %05d $i).jpg;i=$((i+1));done;done;echo frames $i
I=$(ffmpeg -hide_banner -i m.wav -i s.wav -filter_complex "[1]volume=.5[a];[0][a]amix=2:normalize=0,atrim=0:21.6,ebur128=framelog=quiet" -f null - 2>&1|awk '/I:/{v=$2}END{print v}')
F=../out.mp4
ffmpeg -v error -y -framerate 30 -i sq/%05d.jpg -i m.wav -i s.wav -filter_complex "[0]eq=contrast=1.05:saturation=1.08:gamma=1.02,fade=t=out:st=21:d=0.6,format=yuv420p[v];[2]volume=.5[a];[1][a]amix=2:normalize=0,atrim=0:21.6,volume=$(python3 -c "print(-15-($I))")dB,alimiter=limit=.7:level=0,afade=t=out:st=20:d=1.6[o]" -map "[v]" -map "[o]" -c:v libx264 -preset fast -crf 17 -c:a aac -b:a 192k -movflags +faststart $F
ffprobe -v error -show_entries stream=width,height,nb_frames:format=duration,size -of csv=p=0 $F; ffmpeg -hide_banner -i $F -af ebur128=peak=true:framelog=quiet -vf blackdetect=d=0.3,freezedetect=d=0.6 -f null - 2>&1 | grep -E "black_|freeze_|  I:|Peak:"
ffmpeg -v error -y -i $F -vf "fps=1.667,scale=200:-1,tile=12x3" -frames:v 1 m.jpg; echo FIN
