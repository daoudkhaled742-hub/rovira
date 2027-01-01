cd /tmp/claude-0/s/649671621308/scratchpad; export CAR=blue
printf '%s\n' "EYE 0 44" "BUY 0 28" "HAP 0 34" "CRO 0 17" "FACE 0 14" "WAT 0 34" "DOR 0 32" "ORB 0 22" "ASK 0 16" "SCR 0 23" "JOY 0 22" "GFT 0 26" "WIN 0 20" "INT 0 27" "STN 0 20" "BRN 0 15" | xargs -P2 -L1 sh -c 'for k in 1 2; do python3 scenes3.py $0 2 frb $1 $2 > r3_$0.log 2>&1; rc=$?; [ $rc -eq 0 ] && break; done; echo "$(date +%T) $0 rc=$rc" >> go3.log'
echo ALL >> go3.log
