cd /tmp/claude-0/s/649671621308/scratchpad
printf '%s\n' CRK BUB POP PAP DET CASH | CAR=black xargs -P2 -I{} sh -c 'python3 scenes2.py {} 2 > r_{}.log 2>&1; echo "$(date +%T) {} rc=$?" >> go2.log; exit 0'
