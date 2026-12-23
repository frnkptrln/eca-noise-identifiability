#!/bin/bash
# direct computation from the definitions, both rules and their complements, n = 4..17 (18 and 146), n = 4..12 (183, 182)
cd "$(dirname "$0")"
: > out/direct.txt
for n in 4 5 6 7 8 9 10 11 12 13 14 15 16 17; do for r in 18 146; do ./direct $r $n >> out/direct.txt; done; done
: > out/direct_complements.txt
for n in 4 5 6 7 8 9 10 11 12; do for r in 183 182; do ./direct $r $n >> out/direct_complements.txt; done; done
echo done > out/direct.done
