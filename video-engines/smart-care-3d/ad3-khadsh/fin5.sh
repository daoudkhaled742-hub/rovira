cd /tmp/claude-0/s/649671621308/scratchpad
until grep -q ALL go3.log 2>/dev/null; do sleep 10; done
grep -q 'rc=[1-9]' go3.log && { echo "FAIL render" > fin5.log; exit 1; }
(TH=2 python3 interp3.py BUY,FACE,SCR,CRO,ORB,ASK,STN,BRN,DOR,EYE,G,K > j1.log 2>&1 & TH=2 python3 interp3.py M,N,PEEL,WAT,L,R,WIN,INT,GFT,HOLD,O,P,HAP,JOY,U > j2.log 2>&1 & wait)
n=$(ls full3|wc -l); [ $n -eq 1506 ] || { echo "FAIL interp $n" > fin5.log; exit 1; }
(node ov3.cjs 0 753 ovc & node ov3.cjs 753 1506 ovc & wait) > ov3.log 2>&1
(python3 comp3.py 0 753 r1.mp4 & python3 comp3.py 753 1506 r2.mp4 & wait) > c3.log 2>&1
printf "file r1.mp4\nfile r2.mp4\n" > l3.txt
ffmpeg -y -v error -f concat -safe 0 -i l3.txt -i mix3.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -shortest -movflags +faststart smart-care-khadsh.mp4 && echo OK > fin5.log || echo FAIL > fin5.log
