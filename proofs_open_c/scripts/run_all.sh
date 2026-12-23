#!/bin/bash
# Reproduces every file in proofs_open_c/out/. Run from proofs_open_c/scripts:  bash run_all.sh REPO_ROOT
# One process at a time. Needs gcc, Python 3 with networkx (direct.py only). Per-cycle and edge files go to
# $SCRATCH (default /tmp/proofs_open_c_scratch, up to about 1 GB); memory: 4 GB for the label array at n = 30, plus the
# lists of cycles and edges.
# Times on the session's machine (2 shared cores), estimated from the single runs: about 15 minutes in all, most of it the n = 64 search of rule 26
# (2 min), rule 45 at n = 27 (84 s) and n = 30 (119 s), and n = 30 of the other rules (10 to 28 s each).
set -e
REPO=${1:-../..}
SCR=${SCRATCH:-/tmp/proofs_open_c_scratch}; mkdir -p $SCR
O=../out; mkdir -p $O/g1 $O/r94 $O/r26 $O/r122 $O/r22
gcc -O3 -march=native -o g1ring g1ring.c
gcc -O3 -march=native -o r26search r26search.c

# one-flip graphs of the seven rules (summaries in out/g1, per-cycle files in $SCR)
for r in 22 26 37 45 73 94 122; do for n in $(seq 8 30); do
  [ "$r" = 45 ] && [ "$n" = 29 ] && continue
  ./g1ring $r $n $SCR/cyc_${r}_${n}.txt > $O/g1/g1_${r}_${n}.txt
done; done
for n in $(seq 3 7); do ./g1ring 122 $n $SCR/cyc_122_${n}.txt > $O/g1/g1_122_${n}.txt; done
python3 make_summary.py $O $REPO                                    # -> out/summary_g1.md

# rule 94 (PROOF_94.md)
python3 check94_rotations.py 200 3000000 1000 > $O/r94/check94_rotations.txt
python3 count94_doubled.py $SCR 8 10 11 13 14 16 17 19 20 22 23 25 26 28 29 > $O/r94/g1_count_doubled_in_K.txt
python3 direct.py 94 3 4 > $O/r94/direct94_n3_4.txt
python3 direct.py 94 5 6 7 8 > $O/r94/direct94_n5_8.txt             # the two test runs of direct.py named in Section 4 of PROOF_94.md
python3 direct.py 35 6 7 > $O/r94/direct35_n6_7.txt

# rule 26 (PROOF_26.md)
for n in 6 8 10 12 14 16 18 20 22 24 26 28 30; do
  ./g1ring 26 $n $SCR/c26_$n.txt $SCR/e26_$n.txt 7 > /dev/null
  python3 analyze26.py $n $SCR/c26_$n.txt $SCR/e26_$n.txt 6 > $O/r26/analyze26_n$n.txt
done
for n in 8 16 32 64; do ./r26search $n seed2 > $O/r26/search${n}_seed2.txt; done
for n in 14 22 28; do
  { ./r26search $n seed2; ./r26search $n dom2 4; ./r26search $n domrand 20000 1; } > $O/r26/validate_search_n$n.txt
done
for n in 32 34 36 38 40 42 46; do timeout 60 ./r26search $n domrand 200000 11 > $O/r26/search${n}_domrand.txt; done
timeout 400 ./r26search 64 domrand 4000000 23 > $O/r26/search64_domrand_s23.txt
timeout 120 ./r26search 64 dom2 3 > $O/r26/search64_dom2_f3.txt
for n in 16 22 64; do for d in 3 8; do ./r26search $n randstates 200000 7 $d; done; done > $O/r26/randstates_16_22_64.txt

# rule 122 (PROOF_122.md)
python3 -u check122.py 30 $SCR > $O/r122/check122.txt
python3 direct.py 122 3 4 5 6 7 8 9 10 | grep -E "^rule|k_v" > $O/r122/direct122_n3_10.txt

# rule 22 (COMPUTED_22_37_45_73.md)
for n in $(seq 3 30); do ./g1ring 22 $n $SCR/c22_$n.txt $SCR/e22_$n.txt > /dev/null; done
python3 dist22.py $SCR $(seq 3 30) > $O/r22/dist22.txt

# every checking script ends with ALL OK; list the outputs where it does not
grep -L "ALL OK" $O/r94/check94_rotations.txt $O/r94/g1_count_doubled_in_K.txt $O/r122/check122.txt \
  $O/r26/analyze26_n*.txt || true
echo done
