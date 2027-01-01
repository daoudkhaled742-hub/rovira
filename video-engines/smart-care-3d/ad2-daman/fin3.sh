cd /tmp/claude-0/s/649671621308/scratchpad; rm -f fin2.log
until grep -q ALL go2.log 2>/dev/null; do sleep 10; done
grep -q 'rc=[1-9]' go2.log && { echo "FAIL render" > fin2.log; exit 1; }
(TH=2 python3 interp2.py GH,CRK,BUB,K,R,A,POP,PAP,G,HOLD,P,DET,O > j1.log 2>&1 & TH=2 python3 interp2.py L,PEEL,FREE,J,B,M,HEAT,N,H1,H2,CASH,T,U > j2.log 2>&1 & wait)
n=$(ls full2|wc -l); [ $n -eq 1605 ] || { echo "FAIL interp $n" > fin2.log; exit 1; }
(python3 comp2.py 0 802 q1.mp4 & python3 comp2.py 802 1605 q2.mp4 & wait)
printf "file q1.mp4\nfile q2.mp4\n" > l2.txt
ffmpeg -y -v error -f concat -safe 0 -i l2.txt -i mix2.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -shortest -movflags +faststart smart-care-daman.mp4 && echo OK > fin2.log || echo FAIL > fin2.log
