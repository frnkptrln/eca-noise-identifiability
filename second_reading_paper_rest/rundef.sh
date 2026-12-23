for r in 35 49 59 115 22 94 122 73 109 37 91 45 75 89 101 30 86 135 149; do for n in 3 4 5 6 7 8 9 10 11 12; do
timeout 40 ./kv $r $n def > out/def_${r}_$n.txt || echo "timeout $r $n"; done; done
for r in 35 22 94 122 73 37 45 30; do for n in `seq 13 20`; do timeout 60 ./kv $r $n g1 > out/g1_${r}_$n.txt || echo "timeout g1 $r $n"; done; done
echo done
