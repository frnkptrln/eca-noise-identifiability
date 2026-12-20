#!/bin/bash
# Reruns the whole verification of proofs_open_c (one process at a time; about 10 minutes on two shared cores;
# g1v needs 3 bytes per state, i.e. 3.2 GB at n = 30).
set -e
cd "$(dirname "$0")"
gcc -O3 -march=native -o g1v g1v.c
gcc -O3 -march=native -o r94rot r94rot.c
gcc -O3 -march=native -o r26big r26big.c
gcc -O3 -march=native -o r26flips r26flips.c
# outputs of g1v: .txt (summary) and .cyc (per-cycle records, gzipped after each run)
# 1. own one-flip graphs (all states), tested against a second implementation at n = 3..14
mkdir -p out/small out/g1
for r in 22 26 37 45 73 94 122; do for n in 3 4 5 6 7 8 9 10 11 12 13 14; do ./g1v $r $n out/small/g1v_${r}_${n} 2>/dev/null; gzip -f out/small/g1v_${r}_${n}.cyc; done; done
specs=""; for r in 22 26 37 45 73 94 122; do for n in 3 4 5 6 7 8 9 10 11 12 13 14; do specs="$specs $r:$n"; done; done
python3 xcheck_small.py out/small $specs > out/xcheck_small.txt
./run_g1.sh "22 26 37 73 94 122" "$(seq -s ' ' 3 30)"
./run_g1.sh "45" "$(seq -s ' ' 3 24) 26 28 30"
python3 analyze_g1.py > out/g1_checks.txt
# 2. k_v, k* from the definitions (no Theorem A)
python3 direct_v.py 94:3 94:4 94:5 94:6 94:7 94:8 122:3 122:4 122:5 122:6 122:7 122:8 122:9 122:10 122:11 122:12 26:4 26:6 26:8 45:4 45:5 45:6 45:7 45:8 45:9 73:4 73:5 73:6 73:7 73:8 73:9 73:10 22:3 22:4 22:5 22:6 22:7 22:8 22:9 22:10 37:4 37:5 37:6 37:7 37:8 37:9 37:10 > out/direct_small.jsonl
python3 direct_v.py 122:13 122:14 122:15 122:16 26:10 26:12 94:9 94:10 94:11 > out/direct_more.jsonl
# 3. Theorem R: dynamics and algebra
./r94rot selftest > out/r94rot_selftest.txt
./r94rot 8 254 200000000 > out/r94rot_pass1.txt
python3 alg94.py 1000 > out/alg94.txt
# 4. rule 26 beyond enumeration, witnesses of the edges into cycles with 111
{ ./r26big selftest; for n in 8 16 32 64; do ./r26big seed2 $n; done; ./r26big carrier 8 62; ./r26big fam2 64 3
  for n in 14 22 28; do ./r26big rand $n 20000 101; done
  for n in 32 34 36 38 40 42 46; do ./r26big rand $n 200000 202; done
  ./r26big rand 64 4000000 303; } > out/r26big.txt 2>&1
for n in 14 22 32 64; do ./r26big domcheck $n 20000 7; done > out/r26big_domcheck.txt
{ ./r26big randstate 64 200000 404 3; ./r26big randstate 64 200000 505 8; ./r26big randstate 22 200000 606 8; ./r26big randstate 16 200000 707 8; } > out/r26big_randstate.txt
for n in 8 14 20 22 26; do ./r26flips $n; done > out/r26flips.txt
# 5. small checks, label numbers, comparison (last)
python3 small_checks.py > out/small_checks.txt
python3 label_numbers.py > out/label_numbers.txt
python3 compare.py > out/compare.txt
