for n in 4 8 16 32 64; do for s in e0 1e0; do ./orb 45 $n $s 4e9; done; done
for n in 10 20 40; do for j in 0 1 2 3 4; do ./orb 30 $n 11100 1e9 $j; done; done
for n in 12 24 48; do ./orb 30 $n e0 2e9; for j in 0 1 2 3 4 5 6 7 8 9 10 11; do ./orb 30 $n 111110000100 1e8 $j; done; done
for n in `seq 3 64`; do ./orb 22 $n e0 5e7; done
for n in `seq 3 2 91`; do ./orb 122 $n e0 5e8; done
