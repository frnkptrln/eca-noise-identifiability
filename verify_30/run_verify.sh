#!/bin/sh
# Writes the files of verify_30/out/ again.  One process at a time.  Deletes nothing.  n = 48 (out/orbit48.txt) is run only if the second argument is "48".   usage: run_verify.sh [FOLDER_FOR_BINARIES] [48]
set -e
cd "$(dirname "$0")"; T=${1:-$(mktemp -d)}; mkdir -p "$T" out; CF="-O3 -march=native -Wall -Wno-misleading-indentation -Wno-unused-variable -Wno-unused-but-set-variable"
for f in states30 graph30 orbit30v flips30 kv30 close30; do gcc $CF -o "$T/$f" $f.c -lm; done; for R in 86 135 149; do gcc $CF -DRULE=$R -o "$T/kv$R" kv30.c -lm; done
for n in $(seq 3 20); do "$T/states30" $n; done > out/states30.txt
python3 -B lemma30.py ../proofs_30/PROOF_30.md > out/lemma30.txt
{ python3 -B cases30.py 16 5; } > out/cases30.txt
{ for n in $(seq 3 16); do "$T/kv30" $n; done; for R in 86 135 149; do for n in $(seq 3 11); do echo "rule $R: $("$T/kv$R" $n)"; done; done; python3 -B kv_small.py "$T/kv30" 9; } > out/kv30.txt
for n in 10 12 20 24 40; do "$T/orbit30v" $n; done > out/orbit30v.txt
for n in $(seq 4 32); do "$T/flips30" $n; done > out/flips30.txt
for n in $(seq 3 26); do "$T/graph30" $n; done > out/graph30.txt
if [ "$2" = 48 ]; then "$T/orbit30v" 48 > out/orbit48.txt; fi
for a in "20 9" "24 9" "40 12" "48 14" "28 9 300" "32 9 300" "36 9 200" "40 10 100" "44 12 24"; do "$T/close30" $a; done > out/close30.txt
python3 -B small30.py 24 > out/small30.txt
python3 -B compare30.py > out/compare30.txt
# the author's tests on a copy in a new temporary folder: do they notice wrong statements?
M=$(mktemp -d); cp -r ../proofs_30 "$M/"; python3 -B mutate30.py "$M" > out/mutate30.txt
echo done
