#!/bin/sh
# Writes the files of verify_45/out/ again (about 7 minutes on one core, up to 5 GB of memory for n = 30).  One process at a time.  Deletes nothing.   usage: run_verify.sh [FOLDER_FOR_BINARIES]
set -e
cd "$(dirname "$0")"; T=${1:-$(mktemp -d)}; mkdir -p "$T" out; CF="-O3 -march=native -Wall -Wno-misleading-indentation -Wno-unused-variable -Wno-unused-but-set-variable"
for f in states45 graph45 orbit45v flips45 kv45 close45 same45; do gcc $CF -o "$T/$f" $f.c -lm; done; for R in 101 75 89; do gcc $CF -DRULE=$R -o "$T/kv$R" kv45.c -lm; done
for n in $(seq 3 22); do "$T/states45" $n; done > out/states45.txt
python3 -B lemma45.py ../proofs_45/PROOF_45.md > out/lemma45.txt
python3 -B cases45.py 16 > out/cases45.txt
{ for n in $(seq 3 16); do "$T/kv45" $n; done; for R in 101 75 89; do for n in $(seq 3 11); do echo "rule $R: $("$T/kv$R" $n)"; done; done; python3 -B kv_small.py "$T/kv45" 9; } > out/kv45.txt
for n in 4 8 16 32 12 20 24 28 36; do "$T/orbit45v" $n; done > out/orbit45v.txt
{ "$T/same45" 16 1000; "$T/same45" 32 3000000; } > out/same45.txt
for n in $(seq 4 30); do "$T/flips45" $n; done > out/flips45.txt
{ for a in "8 2000" "12 5000" "16 20000" "20 20000" "24 5000" "28 2000"; do "$T/close45" $a; done; for n in 4 8 12 16 20 24 28 32 36 40 44; do "$T/close45" $n seeds; done; } > out/close45.txt
{ for n in $(seq 3 26); do "$T/graph45" $n; done; for n in 12 18 24 27 28 29 30; do "$T/graph45" $n rot; done; } > out/graph45.txt
for n in 28 30; do "$T/graph45" $n; done > out/graph45_full.txt
python3 -B compare45.py > out/compare45.txt
# the author's tests on a copy in a new temporary folder: do they notice wrong statements?
M=$(mktemp -d); mkdir -p "$M/proofs_open_c/out" "$M/data"; cp -r ../proofs_45 "$M/"; cp -r ../proofs_open_c/out/g1 "$M/proofs_open_c/out/"; cp -r ../data/ring_size "$M/data/"; python3 -B mutate45.py "$M" > out/mutate45.txt
