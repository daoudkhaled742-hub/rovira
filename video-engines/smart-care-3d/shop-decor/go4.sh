cd /tmp/claude-0/s/649671621308/scratchpad; export CAR=blue
printf '%s\n' "BUY 0 28" "FACE 0 14" "SCR 0 23" "CRO 0 17" "EYE 0 44" "ORB 0 22" "ASK 0 16" "STN 0 20" "BRN 0 15" "DOR 0 32" "HAP 0 34" "JOY 0 22" "WIN 0 20" "INT 0 27" "GFT 0 26" "WAT 0 34" "G 0 11" "K 2 27" "M 0 29" "N 0 30" "PEEL 0 24" "L 0 22" "R 3 11" "HOLD 7 23" "O 0 23" "P 0 31" "U 0 43" | xargs -P2 -L1 sh -c 'for k in 1 2 3; do python3 scenes4.py $0 2 frs $1 $2 > r4_$0.log 2>&1; rc=$?; [ $rc -eq 0 ] && break; done; echo "$(date +%T) $0 rc=$rc" >> go4.log'
echo ALL >> go4.log
