#!/bin/sh
# run.sh -- verifying session, 23 December 2026.  The commands that wrote out/, collected in one place.
# In the night they were run from run_full.sh, run_basin.sh, run_g1own.sh, run_rest.sh, run_last.sh, run_census38.sh and by hand
# (logs: out/run_*.log),
# one process at a time, the long ones as  nice -n 15 bash -c 'ulimit -v 2500000; timeout SECONDS COMMAND'.
# This file was not run as one script.  Times on the shared machine: basin128 66 took 33 s, g1own 34 1 took 231 s,
# g1own 42 0 about 10 minutes (2 GB), g1own 44 0 about 11 minutes; the other times are in the logs.
set -e
cd "$(dirname "$0")"
gcc -O3 -march=native -o full full.c
gcc -O3 -march=native -o basin64 basin.c
gcc -O3 -march=native -DWIDE -o basin128 basin.c
gcc -O3 -march=native -o basin_nf64 basin_nf.c
gcc -O3 -march=native -o g1own g1own.c
gcc -O3 -march=native -DREVCHECK -o g1own_rev g1own.c
gcc -O3 -march=native -o thm2 thm2.c
gcc -O3 -march=native -o prop12 prop12.c
gcc -O3 -march=native -o chkclasses chkclasses.c
run() { nice -n 15 bash -c "ulimit -v 2500000; timeout $1 $2"; }
A=../proofs_122_even/out
# all 2^n states
for n in 4 6 8 10 12 14 16 18 20 22 24 26; do run 1500 "./full $n > out/full_$n.txt"; done
# self tests of the periodicity test and of the preimage search, and the two builds on the same input: out/selftest.txt
#   ./basin64 -t N and ./basin_nf64 -t N for N = 4, 6, ..., 20;  ./basin128 -t N and ./basin_nf128 -t N for N = 12, 14
#   (basin_nf128: gcc -O3 -march=native -DWIDE -o basin_nf128 basin_nf.c);  ./basin64 N 0 0 and ./basin128 N 0 0 compared for N = 4..26
# the basin of the zero state, backwards: complete runs
for n in 4 6 8 10 12 14 16 18 20 22 24 26 34 42 50; do run 900 "./basin64 $n 0 0 > out/basin_$n.txt"; done
run 1800 "./basin128 66 0 0 > out/basin_66.txt"
# ... stop at the first hit
for n in 28 30 32 36 38 40 44 46 48 52 54 56 58 60 62; do run 600 "./basin64 $n 1 0 > out/basin_$n.txt"; done
run 300 "./basin128 64 1 0 > out/basin_64.txt"
# ... n = 74, which the document leaves undecided: run_74.sh (./basin128 74 1 0, time limit 1750 s); the run reached the limit
#     without a hit and without an output; nothing is decided there (out/run_basin.log)
# ... every single flip by its orbit, Theorem 122:thm:checker not used
run 900 "./basin64 34 0 1 > out/basin_34_allflips.txt"
run 1500 "./basin64 42 0 1 > out/basin_42_allflips.txt"
for n in 34 42 50; do run 600 "./basin_nf64 $n 0 1 > out/basin_nf_$n.txt"; done
# the one-flip graph without an array over the states; with the census up to n = 36
for n in 4 6 8 10 12 14 16 18 20 22 24 26 28 30 32 34 36; do run 1800 "./g1own $n 1 > out/g1own_$n.txt"; done
for n in 38 40 42 44; do run 1800 "./g1own $n 0 > out/g1own_$n.txt"; done
# (a second run at n = 38 with the census, "./g1own 38 1", was started at 04:22:27 by run_census38.sh and stopped by hand
#  at 04:25:45: it could not end within the time limit; no output of it is stored)
# exactly one closed class, seen without the components, at the ring sizes with Z(n) (and at n = 26)
for n in 10 18 26 34 42; do run 1500 "./g1own_rev $n 0 > out/g1own_rev_$n.txt"; done
# Theorem 2 and its corollaries; Lemma 11 and Proposition 12
run 600 "./thm2 > out/thm2.txt"
run 600 "./prop12 > out/prop12.txt"
# the author's sample at n = 62 once more, with exact names of the cycles
gcc -O3 -march=native -o sample_keys sample_keys.c
run 300 "./sample_keys 62 2000 1 > out/sample_keys_62.txt"
# the author's lists of cycles
: > out/chkclasses.txt
for n in 4 6 8 10 12 14 16 18 20 22 24 26 28 30 32 34 36 38 40 42 44; do
  c=$(grep '^cycles=' $A/q122_$n.txt | cut -d= -f2); p=$(grep '^periodic_states=' $A/q122_$n.txt | cut -d= -f2)
  S=20000; [ $n -ge 36 ] && S=200000
  run 300 "./chkclasses $n $A/q122_$n.classes.txt $c $p $S >> out/chkclasses.txt"; echo "exit=$?" >> out/chkclasses.txt
done
# the author's witnesses of edges into {0} and CB
python3 check_witness.py > out/check_witness.txt
# the tables of the document against the stored outputs and against out/; the table of the report
python3 check_numbers.py > out/check_numbers.txt
python3 make_report_table.py > out/gtable.md
# out/author_rerun.txt and out/author_pytest.txt: see run_rest.sh (the author's programs rebuilt in a private directory)
# out/author_files.sha256: sha256sum of the files of ../proofs_122_even
