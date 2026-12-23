for r in 22 94 122 45 30 35; do for n in 21 22 ; do ./kv $r $n g1 > out/g1_${r}_$n.txt; done; done
for n in 19 20 21 22 23 24; do ./kv 37 $n g1 > out/g1_37_$n.txt; done
for r in 22 45 30; do for n in 23 24; do ./kv $r $n g1 > out/g1_${r}_$n.txt; done; done
./kv 94 26 g1 > out/g1_94_26.txt
./kv 30 25 g1 > out/g1_30_25.txt
echo done2
