# bash mix.sh <صوت كامل wav> <خرج wav> : صوت -15.5، موسيقى هادئة تنزل تحت الكلام، مؤثرات خفيفة
D=$(python3 -c "import json;print(json.load(open('tl.json'))['daoud']['end'])")
lufs(){ ffmpeg -hide_banner -i "$1" -af ebur128=framelog=quiet -f null - 2>&1 | awk '/I:/{v=$2} END{print v}'; }
ffmpeg -v error -y -i $1 -af "volume=$(python3 -c "print(-15.2-($(lufs $1)))")dB,aresample=192000,alimiter=limit=0.80:attack=2:release=60:level=0,aresample=48000" -ac 2 _v.wav
g=$(python3 -c "print(-28.5-($(lufs mZ.wav)))")
ffmpeg -v error -y -i _v.wav -i mZ.wav -i sfx.wav -filter_complex "[1]aresample=48000,atrim=0:$D,volume=${g}dB,equalizer=f=2200:t=q:w=1:g=-3,afade=t=out:st=$(python3 -c "print($D-1.8)"):d=1.8[m];[0]asplit[v][k];[m][k]sidechaincompress=threshold=0.03:ratio=2.2:attack=30:release=450[md];[2]aresample=48000,volume=-9dB[s];[v][md][s]amix=inputs=3:normalize=0,alimiter=limit=0.84:level=0,atrim=0:$D[o]" -map "[o]" -ar 48000 $2
ffmpeg -hide_banner -i $2 -af ebur128=peak=true:framelog=quiet -f null - 2>&1 | grep -E "    (I|Peak):"
