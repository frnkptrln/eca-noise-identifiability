#!/bin/sh
# after run_last.sh: the graph at n = 38 once more, with the census, into a file of its own (the run without the
# census, out/g1own_38.txt, stays); started only before 04:31, time limit 1790 s
cd "$(dirname "$0")"
while pgrep -f 'run_last.sh' > /dev/null; do sleep 5; done
if [ "$(TZ=Europe/Berlin date +%H%M)" -lt 0431 ]; then
  s=$(date +%s)
  nice -n 15 bash -c "ulimit -v 2500000; timeout 1790 ./g1own 38 1 > out/g1own_38_census.txt"
  echo "n=38 census=1 (second run, own file) exit=$? seconds=$(( $(date +%s) - s )) ended $(TZ=Europe/Berlin date +%H:%M:%S)" >> out/run_g1own.log
else
  echo "n=38 census not started (after 04:31)" >> out/run_g1own.log
fi
