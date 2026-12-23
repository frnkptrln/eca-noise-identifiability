#!/bin/sh
# backward enumeration of the basin of the zero state; one process at a time
cd "$(dirname "$0")"
waitload() { while [ "$(cut -d' ' -f1 /proc/loadavg | cut -d. -f1)" -ge 4 ]; do sleep 20; done; }
waitload
s=$(date +%s)
nice -n 15 bash -c "ulimit -v 2500000; timeout 1800 ./basin128 66 0 0 > out/basin_66.txt"
echo "n=66 exit=$? seconds=$(( $(date +%s) - s ))" >> out/run_basin.log
# n = 42 once more with every single flip tested by its orbit (Theorem 122:thm:checker not used)
waitload
s=$(date +%s)
nice -n 15 bash -c "ulimit -v 2500000; timeout 1500 ./basin64 42 0 1 > out/basin_42_allflips.txt"
echo "n=42 allflips exit=$? seconds=$(( $(date +%s) - s ))" >> out/run_basin.log
# the other even n from 28 to 62: stop at the first hit
for n in 28 30 32 36 38 40 44 46 48 52 54 56 58 60 62; do
  s=$(date +%s)
  nice -n 15 bash -c "ulimit -v 2500000; timeout 600 ./basin64 $n 1 0 > out/basin_$n.txt"
  echo "n=$n stopfirst exit=$? seconds=$(( $(date +%s) - s ))" >> out/run_basin.log
done
echo done >> out/run_basin.log
