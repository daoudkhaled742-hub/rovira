cd /tmp/claude-0/s/649671621308/scratchpad; rm -f fin6.log
until grep -q ALL go4.log 2>/dev/null; do sleep 10; done
grep -q 'rc=[1-9]' go4.log && { echo "FAIL render" > fin6.log; exit 1; }
(TH=2 python3 interp4.py BUY,FACE,SCR,CRO,ORB,ASK,STN,BRN,DOR,EYE,G,K > j1.log 2>&1 & TH=2 python3 interp4.py M,N,PEEL,WAT,L,R,WIN,INT,GFT,HOLD,O,P,HAP,JOY,U > j2.log 2>&1 & wait)
n=$(ls full4|wc -l); [ $n -eq 1506 ] || { echo "FAIL interp $n" > fin6.log; exit 1; }
(python3 comp4.py 0 753 q1.mp4 & python3 comp4.py 753 1506 q2.mp4 & wait) > c4.log 2>&1
printf "file q1.mp4\nfile q2.mp4\n" > l4.txt
ffmpeg -y -v error -f concat -safe 0 -i l4.txt -i mix3.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -shortest -movflags +faststart smart-care-khadsh-shop.mp4 && echo OK > fin6.log || echo FAIL > fin6.log
