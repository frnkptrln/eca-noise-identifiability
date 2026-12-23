#!/bin/sh
# all-states runs, even n = 4..26, one process at a time; before a run with n >= 22 wait until the load is at most 4
cd "$(dirname "$0")"
waitload() { while [ "$(cut -d' ' -f1 /proc/loadavg | cut -d. -f1)" -ge 4 ]; do sleep 20; done; }
for n in 4 6 8 10 12 14 16 18 20 22 24 26; do
  [ -s out/full_$n.txt ] && grep -q '^FAILS=' out/full_$n.txt && continue
  if [ $n -ge 22 ]; then waitload; fi
  nice -n 15 bash -c "ulimit -v 2500000; timeout 1500 ./full $n > out/full_$n.txt"
done
echo done > out/full_done.flag
