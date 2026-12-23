#!/bin/bash
# the one-flip graph on all 2^n states, both rules, n = 4..26, one process at a time
cd "$(dirname "$0")"
: > out/g1.txt
for n in $(seq 4 26); do for r in 18 146; do ./g1 $r $n >> out/g1.txt; done; done
echo done > out/g1.done
