#!/bin/sh
# Writes all files of out/ again.  About four minutes on one core.
# Memory: big18 at n = 32 holds two bitmaps of 2^32 bits (1.1 GB); g1ring at n = 29 holds 4 * 2^29 bytes (2.2 GB).
# On a shared machine: nice -n 15 sh -c 'ulimit -v 2500000; ./run_all.sh'
set -e
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
B=$(mktemp -d)
gcc -O3 -march=native -o "$B/big18" scripts/big18.c
gcc -O3 -march=native -o "$B/g1ring" ../proofs_open_c/scripts/g1ring.c
gcc -O3 -march=native -o "$B/sample64" scripts/sample64.c
mkdir -p out/big18 out/g1ring
# cycles and one-flip graph up to rotation, n = 4..32 (Sections 6 and 8)
for n in $(seq 4 32); do
  "$B/big18" $n out/big18/classes_$n.txt "$B/edges_$n.txt" > out/big18/big18_$n.txt
  cp out/big18/classes_$n.txt "$B/classes_$n.txt"
done
python3 scripts/kinkedges.py "$B" 7 8 15 16 31 32 > out/kinks.txt
# the same graph from labels of all 2^n states, n = 4..29, with the program of proofs_open_c
for n in $(seq 4 29); do for r in 18 146; do
  "$B/g1ring" $r $n > out/g1ring/g1_${r}_$n.txt
done; done
# samples of cycles at n = 63 and 64 and paths from them to {0} (Section 6)
: > out/sample64.txt
for n in 63 64; do for r in 18 146; do for m in 0 1; do
  "$B/sample64" $n $r $m 50000 20261223 >> out/sample64.txt
done; done; done
# the cycles that random sampling finds at n = 30, 31, 32 against the list of big18 (Section 8)
: > out/cover.txt
for n in 30 31 32; do
  "$B/sample64" $n 18 0 2000000 20261223 "$B/keyA_$n.txt" > /dev/null
  "$B/sample64" $n 18 1 2000000 20261223 "$B/keyB_$n.txt" > /dev/null
  python3 scripts/cover.py $n out/big18/classes_$n.txt "$B/keyA_$n.txt" "$B/keyB_$n.txt" >> out/cover.txt
done
# paths to {0} from every class of the list of big18 at the special n and at n = 30, found again by sample64
# (Section 8; n = 30, 31, 32 are the ring sizes that g1ring does not reach)
: > out/paths.txt
for n in 4 7 8 15 16 30 31 32; do for r in 18 146; do
  "$B/sample64" $n $r 2 0 1 out/big18/classes_$n.txt >> out/paths.txt
done; done
# the construction of the proof of Theorem 12 on all cycles with kinks, n = 4..17
python3 scripts/kinkpath.py 4 17 > out/kinkpath.txt
# and on cycles reached from random states at n = 31, 32, 63, 64
: > out/kinkpath_sample.txt
python3 scripts/kinkpath.py sample 31 2000 1 >> out/kinkpath_sample.txt
python3 scripts/kinkpath.py sample 32 1500 2 >> out/kinkpath_sample.txt
python3 scripts/kinkpath.py sample 63 1000 3 >> out/kinkpath_sample.txt
python3 scripts/kinkpath.py sample 64 300 4 >> out/kinkpath_sample.txt
# orbits of e_0 and of e_0 + e_1 (Lemmas 5 and 6)
python3 scripts/seeds.py 3 64 > out/seeds.txt
# gamma, selected cycles and k_v from the definitions, rules 18, 146, 183, 182 (Theorem 2, Corollary 3)
python3 scripts/direct_check.py 3 11 > out/direct_check.txt
# the table of Section 8 and the comparison with data/fw_sweep.csv and with g1ring
python3 scripts/make_table.py > out/table.txt
rm -r "$B"
