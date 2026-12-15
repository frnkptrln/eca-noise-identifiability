#!/bin/bash
# usage: run_g1.sh "RULES" "NS"   -- runs g1v for every rule and n (skips existing outputs), one process at a time
cd "$(dirname "$0")"
mkdir -p out/g1
for r in $1; do
  for n in $2; do
    p=out/g1/g1v_${r}_${n}
    if [ -s $p.txt ] && [ -s $p.cyc.gz ]; then continue; fi
    s=$(date +%s.%N)
    ./g1v $r $n $p 2> $p.log
    gzip -f $p.cyc
    e=$(date +%s.%N)
    echo "rule $r n $n: $(echo "$e - $s" | bc) s; $(grep labels $p.log | sed 's/.*labels done, //')"
  done
done
