#!/bin/sh
# second part of the runs of the verifying session; one process at a time
# (the first script, run_g1own.sh, was stopped while g1own 42 was running; that run is awaited here)
cd "$(dirname "$0")"
V=$(pwd); A=$V/../proofs_122_even
waitload() { while awk '{exit !($1>4.0)}' /proc/loadavg; do sleep 10; done; }
stamp() { TZ=Europe/Berlin date +%H:%M:%S; }
while pgrep -f '^./g1own 42 0' > /dev/null; do sleep 5; done
if grep -q '^max_steps_of_a_single_flip' out/g1own_42.txt; then echo "n=42 census=0 run ended (awaited) at $(stamp)" >> out/run_g1own.log; else echo "n=42 census=0 run did NOT end properly, $(stamp)" >> out/run_g1own.log; fi
job() { # n census
  [ -s out/g1own_$1.txt ] && grep -q '^max_steps_of_a_single_flip' out/g1own_$1.txt && return
  waitload; s=$(date +%s)
  nice -n 15 bash -c "ulimit -v 2500000; timeout 1800 ./g1own $1 $2 > out/g1own_$1.txt"
  echo "n=$1 census=$2 exit=$? seconds=$(( $(date +%s) - s )) ended $(stamp)" >> out/run_g1own.log
}
job 44 0; job 40 0; job 38 0
# the author's programs, built from the stored sources in a private directory; outputs compared byte for byte
B=$(mktemp -d)
for p in q122 basinz122; do gcc -O3 -march=native -o "$B/$p" "$A/scripts/$p.c"; done
: > out/author_rerun.txt
for n in 4 6 8 10 12 14 16 18 20 22 24 26 28 30 32 34 36 38 40; do
  [ $n -ge 38 ] && waitload
  nice -n 15 bash -c "ulimit -v 2500000; timeout 1200 $B/q122 $n $B/c.txt $B/w.txt 32 > $B/o.txt"
  r=same; cmp -s $B/o.txt $A/out/q122_$n.txt || r=DIFFERENT; cmp -s $B/c.txt $A/out/q122_$n.classes.txt || r=DIFFERENT; cmp -s $B/w.txt $A/out/q122_$n.witness.txt || r=DIFFERENT
  echo "q122 n=$n D=32, rebuilt from the stored source: summary, classes and witness files $r as stored ($(stamp))" >> out/author_rerun.txt
done
for n in 10 18 34 42 50; do
  nice -n 15 bash -c "ulimit -v 2500000; timeout 1200 $B/basinz122 $n 1 0 1 > $B/z.txt"
  r=same; cmp -s $B/z.txt $A/out/basinz122_$n.txt || r=DIFFERENT
  echo "basinz122 n=$n, rebuilt from the stored source: output $r as stored ($(stamp))" >> out/author_rerun.txt
done
# the author's tests, from a private working directory, without caches in the author's folder
( cd "$B" && PYTHONDONTWRITEBYTECODE=1 nice -n 15 timeout 1200 python3 -m pytest "$A/test_122_even.py" -q -p no:cacheprovider > "$V/out/author_pytest.txt" 2>&1; echo "exit status of pytest: $?" >> "$V/out/author_pytest.txt" )
# own test of Lemma 11 and Proposition 12
nice -n 15 ./prop12 > out/prop12.txt
# own graph with the census at n = 36
job 36 1
# the author's q122 at n = 42 (about four minutes), only if started before 04:40
if [ "$(TZ=Europe/Berlin date +%H%M)" -lt 0440 ]; then
  waitload
  nice -n 15 bash -c "ulimit -v 2500000; timeout 1200 $B/q122 42 $B/c.txt $B/w.txt 32 > $B/o.txt"
  r=same; cmp -s $B/o.txt $A/out/q122_42.txt || r=DIFFERENT; cmp -s $B/c.txt $A/out/q122_42.classes.txt || r=DIFFERENT; cmp -s $B/w.txt $A/out/q122_42.witness.txt || r=DIFFERENT
  echo "q122 n=42 D=32, rebuilt from the stored source: summary, classes and witness files $r as stored ($(stamp))" >> out/author_rerun.txt
fi
rm -r "$B"
echo "done $(stamp)" >> out/run_g1own.log
