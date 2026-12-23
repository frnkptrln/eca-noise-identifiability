#!/bin/sh
# queue4.sh -- verification session: after queue3.sh, every stored class and edge line of the author checked by simulation.
cd "$(dirname "$0")"
while [ ! -f out/seed_quick.done ]; do sleep 5; done
for n in $(seq 3 39); do timeout 600 ./check_edges $n ../proofs_22_all/out/classes22_$n.txt ../proofs_22_all/out/edges22_$n.txt; done > out/check_edges_3_39.txt 2> out/check_edges.err
echo done > out/check_edges.done
