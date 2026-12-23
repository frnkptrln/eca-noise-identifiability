#!/bin/bash
# The complete edge sets of G1 up to rotation: the author's big18.c (compiled from proofs_18_146/scripts and run in a
# private directory) against necklace.c of this folder.  The edge files stay in the private directory.
# usage: run_edges.sh DIR NMIN NMAX [a|v]      DIR: a private directory (mktemp -d); a: only big18.c, v: only necklace.c
#        then:  python3 compare_edges.py DIR 4 32 > out/compare_edges.txt
# On the night of 23 December the ring sizes were run in pieces of less than a minute each (the machine was loaded).
cd "$(dirname "$0")"
S=$1
[ -x "$S/big18_author" ] || gcc -O3 -march=native -o "$S/big18_author" ../proofs_18_146/scripts/big18.c
for n in $(seq $2 $3); do
  [ "$4" = v ] || "$S/big18_author" $n "$S/a_classes_$n.txt" "$S/a_edges_$n.txt" > "$S/a_big18_$n.txt"
  [ "$4" = a ] || ./necklace $n "$S/v_classes_$n.txt" "$S/v_edges_$n.txt" > /dev/null
done
