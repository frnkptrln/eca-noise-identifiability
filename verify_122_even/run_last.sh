#!/bin/sh
# last job of the night: the second check of "exactly one closed class" at n = 42 (g1own.c built with -DREVCHECK),
# started only after run_rest.sh has ended and only before 04:50
cd "$(dirname "$0")"
while pgrep -f 'run_rest.sh' > /dev/null; do sleep 5; done
if [ "$(TZ=Europe/Berlin date +%H%M)" -lt 0450 ]; then
  while awk '{exit !($1>4.0)}' /proc/loadavg; do sleep 10; done
  s=$(date +%s)
  nice -n 15 bash -c "ulimit -v 2500000; timeout 1500 ./g1own_rev 42 0 > out/g1own_rev_42.txt"
  echo "n=42 g1own_rev exit=$? seconds=$(( $(date +%s) - s )) ended $(TZ=Europe/Berlin date +%H:%M:%S)" >> out/run_g1own.log
else
  echo "n=42 g1own_rev not started (after 04:50)" >> out/run_g1own.log
fi
