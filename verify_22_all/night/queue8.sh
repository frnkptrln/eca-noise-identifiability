#!/bin/sh
# queue8.sh -- verification session: after queue7.sh, the two samples of 9.4 run again with the author's program
# sample22.c (compiled into a private directory made with mktemp -d; the author's folder is not written) and
# compared with the stored outputs byte for byte.
cd "$(dirname "$0")"
while [ ! -f out/author_tests.done ]; do sleep 5; done
T=$(mktemp -d)
gcc -O3 -march=native -o "$T/sample22" ../proofs_22_all/scripts/sample22.c
for n in 61 62; do
  s=$(date +%s)
  timeout 900 "$T/sample22" $n 200000 20261223 > "$T/sample22_$n.txt"
  if cmp -s "$T/sample22_$n.txt" ../proofs_22_all/out/sample22_$n.txt; then echo "identical  sample22_$n.txt  ($(( $(date +%s) - s )) s)"; else echo "DIFFERENT  sample22_$n.txt  ($(( $(date +%s) - s )) s)"; fi
done > out/rerun_samples.txt 2> out/rerun_samples.err
echo done > out/rerun_samples.done
