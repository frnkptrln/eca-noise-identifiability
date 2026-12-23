#!/bin/bash
# independent recomputation of the cycles and of G1 up to rotation, n = 4..32, one process at a time
cd "$(dirname "$0")"
mkdir -p out/necklace
: > out/necklace.txt
for n in $(seq 4 32); do ./necklace $n out/necklace/classes_$n.txt >> out/necklace.txt; done
echo done > out/necklace.done
