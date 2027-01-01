cd /tmp/claude-0/s/649671621308/scratchpad; export CAR=blue
while pgrep -f "bash go3.sh" >/dev/null; do sleep 5; done
xargs -P2 -L1 sh -c 'python3 scenes2.py $0 2 frb $1 $2 > b_$0.log 2>&1; echo "$(date +%T) $0 rc=$?" >> go2.log; exit 0' < jobs.txt
# every frame the edit needs must exist
while read n a b; do for i in $(seq $a $b); do f=$(printf "frb/%s/%04d.png" $n $i); [ -s $f ] || echo "missing $f rc=1" >> go2.log; done; done < jobs.txt
echo ALL >> go2.log
