#!/bin/sh
# queue5.sh -- verification session: after queue4.sh, the trees of the cycles of type U11 by backward enumeration.
cd "$(dirname "$0")"
while [ ! -f out/check_edges.done ]; do sleep 5; done
timeout 1200 python3 u11_trees.py > out/u11_trees.txt 2> out/u11_trees.err
echo done > out/u11_trees.done
