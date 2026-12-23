#!/bin/sh
# own one-flip graph without an array over all states; one process at a time
# even n = 4..36 with the census of all basins, n = 38..44 without it
# before a job that is expected to run for more than a minute: wait while the load is above 4
cd "$(dirname "$0")"
waitload() { while awk '{exit !($1>4.0)}' /proc/loadavg; do sleep 10; done; }
job() { # n census long
  [ -s out/g1own_$1.txt ] && grep -q '^max_steps_of_a_single_flip' out/g1own_$1.txt && return
  [ "$3" = 1 ] && waitload
  s=$(date +%s)
  nice -n 15 bash -c "ulimit -v 2500000; timeout 1800 ./g1own $1 $2 > out/g1own_$1.txt"
  echo "n=$1 census=$2 exit=$? seconds=$(( $(date +%s) - s )) ended $(TZ=Europe/Berlin date +%H:%M:%S)" >> out/run_g1own.log
}
for n in 4 6 8 10 12 14 16 18 20 22 24 26 28 30 32; do job $n 1 0; done
job 34 1 1
for n in 42 44 40 38; do job $n 0 1; done
job 36 1 1
echo done >> out/run_g1own.log
