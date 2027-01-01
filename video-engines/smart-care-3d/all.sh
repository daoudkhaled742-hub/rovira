cd /tmp/claude-0/s/649671621308/scratchpad
printf '%s\n' U H1 K M O J T G Q S1 S2 A B | xargs -P2 -I{} sh -c 'echo "$(date +%T) start {}" >> go.log; python3 scenes.py {} 2 > r_{}.log 2>&1; echo "$(date +%T) done {} rc=$?" >> go.log; exit 0'
python3 - <<'P' || { echo "FAIL missing frames" > fin.log; exit 1; }
import os,sys
from scenes_meta import SH
m=[(n,i) for n,a,b,f in SH for i in range(max(2,round((b-a)*f)+1)) if not os.path.exists(f'fr/{n}/{i:04d}.png')]
print(m[:20]);sys.exit(bool(m))
P
(TH=2 python3 interp.py A,B,C,D,E,F,G,J,Q,R,L > i1.log 2>&1 & TH=2 python3 interp.py H2,H1,I,K,M,N,O,P,S1,S2,T,U > i2.log 2>&1 & wait); [ $(ls full | wc -l) -ge 1659 ] || { echo FAIL interp > fin.log; exit 1; }
(python3 comp.py 0 830 p1.mp4 & python3 comp.py 830 1659 p2.mp4 & wait)
printf "file p1.mp4\nfile p2.mp4\n" > l.txt
ffmpeg -y -v error -f concat -safe 0 -i l.txt -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -shortest -movflags +faststart smart-care-ad.mp4 && echo OK > fin.log || echo FAIL > fin.log
