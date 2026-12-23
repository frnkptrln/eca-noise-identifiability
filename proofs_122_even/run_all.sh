#!/bin/sh
# Writes all files of out/ again. One process at a time; every longer job runs with nice, a memory limit of 2.5 GB
# and a time limit. On the shared machine of the night of 22 to 23 December 2026 (2 cores, about 60 % of one core
# for this job): Part 1 about 20 minutes (11 without the basin of all states at n = 50); in Part 2 the basin at
# n = 66 about 7 minutes and the graph at n = 44 about 14 minutes. A job that reaches its time limit leaves an empty file (the document says which runs ended).
# "./run_all.sh part1" runs Part 1 only.
set -e
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
B=$(mktemp -d)
for p in q122 basin122 basinz122 ttest122 sample122; do gcc -O3 -march=native -o "$B/$p" scripts/$p.c; done
run() { nice -n 15 sh -c "ulimit -v 2500000; timeout $1 $2"; }

# ---- Part 1
# one-flip graphs of rule 122 without an array over all states, even n = 4..42
for n in $(seq 4 2 42); do
  run 1800 "$B/q122 $n out/q122_$n.classes.txt out/q122_$n.witness.txt 32 > out/q122_$n.txt"
done
python3 scripts/make_summary.py > out/summary_122_even.md
# the same program against the stored graphs of proofs_open_c (all 2^n states), n = 3..30
python3 scripts/compare_g1.py "$B/q122" > out/compare_g1.txt
# the basin of {0} and CB, all states of the basin, even n = 4..26 and n = 34, 42, 50 (at n = 28, 30, 32 the basin of
# the zero state is too large for this program; n = 50 took 8.5 minutes)
for n in $(seq 4 2 26) 34 42 50; do run 1200 "$B/basin122 $n > out/basin122_$n.txt"; done
# is a periodic state next to the basin of the zero state?  (one representative per rotation class; stops at the first hit)
for n in $(seq 4 2 64); do run 600 "$B/basinz122 $n 1 0 1 > out/basinz122_$n.txt" || true; done
# the same program without the stop, the whole basin of the zero state, even n = 4..26 (for the comparison with basin122)
for n in $(seq 4 2 26); do run 600 "$B/basinz122 $n 1 > out/basinzfull122_$n.txt"; done
# Theorem 2 and its corollaries, even n = 4..122
run 1800 "$B/ttest122 4 122 > out/ttest122.txt"
# sampled: cycles at n = 62 and single flips that lead to the zero state
run 1800 "$B/sample122 62 2000 1 > out/sample122_62.txt"
# states without 010 by their number of odd runs, n = 4..18 (pure Python)
run 1800 "python3 scripts/kinks122.py 18 > out/kinks122.txt"
python3 scripts/make_tables.py > out/basin_table.md
python3 scripts/kappa_cycles.py > out/kappa_cycles.txt

# ---- Part 2 (long)
if [ "$1" != "part1" ]; then
  run 1800 "$B/basinz122 66 1 0 1 > out/basinz122_66.txt" || true
  run 1800 "$B/q122 44 out/q122_44.classes.txt out/q122_44.witness.txt 32 > out/q122_44.txt" || true
  python3 scripts/make_summary.py > out/summary_122_even.md
  python3 scripts/kappa_cycles.py > out/kappa_cycles.txt
  # n = 74: reached the time limit of 1300 s in the night (empty file, nothing decided)
  run 1300 "$B/basinz122 74 1 0 1 > out/basinz122_74.txt" || true
  python3 scripts/make_tables.py > out/basin_table.md
fi
# trial of the tests that read the document: every number of the compared phrases, changed in a copy in memory, must make a test fail
python3 scripts/mutate_doc.py > out/mutate_doc.txt
rm -r "$B"
