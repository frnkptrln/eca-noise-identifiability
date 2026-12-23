#!/bin/sh
# Writes the files of verify_73/out/ again (about 7 minutes on one core, up to 5 GB of memory for n = 30), except out/kv73_n16.txt, which is
# one more run of kv73 with the argument 16 (about 8 minutes).  Deletes nothing.
# usage: run_verify.sh [FOLDER_FOR_BINARIES]
set -e
cd "$(dirname "$0")"; T=${1:-$(mktemp -d)}; mkdir -p "$T" out; CF="-O3 -march=native -Wall -Wno-misleading-indentation -Wno-unused-variable -Wno-unused-function"
for f in steps73 graph73 kv73 moves73 odd73 symbrute73 brent73 route73; do gcc $CF -o "$T/$f" $f.c; done; gcc $CF -DRULE=109 -o "$T/kv109" kv73.c
for n in $(seq 3 20); do "$T/steps73" $n; done > out/steps73.txt
python3 -B table73.py ../proofs_73/PROOF_73.md > out/table73.txt
for n in $(seq 3 30); do "$T/graph73" $n; done > out/graph73.txt
{ for n in $(seq 3 15); do "$T/kv73" $n; done; for n in $(seq 3 12); do echo "rule 109: $("$T/kv109" $n)"; done; python3 -B kv_small.py "$T/kv73" 9; } > out/kv73.txt
{ for n in $(seq 4 40); do "$T/moves73" $n paths; done; for n in $(seq 41 63); do "$T/moves73" $n 4b; done; } > out/moves73.txt
{ for N in $(seq 2 13); do "$T/odd73" all $N; done; for N in $(seq 2 18); do "$T/odd73" lemma7 $N; done; } > out/odd73.txt
python3 -B dist73.py > out/dist73.txt
python3 -B sft73.py > out/sft73.txt
python3 -B parts8.py 12 > out/parts8.txt
python3 -B sym73.py > out/sym73.txt
python3 -B claim66.py > out/claim66.txt
for N in $(seq 2 2 30); do "$T/symbrute73" $N; done > out/symbrute73.txt
python3 -B seeds73.py 2001 300 > out/seeds73.txt
"$T/brent73" 3 126 200000000 > out/brent73.txt
"$T/route73" 10 63 20000 > out/route73.txt
python3 -B compare73.py > out/compare73.txt
# the author's tests on a copy in a new temporary folder: do they notice wrong statements?
M=$(mktemp -d); mkdir -p "$M/proofs_open_c/out"; cp -r ../proofs_73 "$M/"; cp -r ../proofs_open_c/out/g1 "$M/proofs_open_c/out/"; python3 -B mutate73.py "$M" > out/mutate73.txt
