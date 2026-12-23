gcc -O3 -march=native -o brute brute.c;  ./brute 3 20 > brute.txt;  ./brute 21 24 > brute_21_24.txt
gcc -O3 -march=native -o orbits orbits.c;  for n in 5 6 10 12 20 24 40; do ./orbits $n; done > orbits.txt;  ./orbits 48 > orbits48.txt
python3 local.py > local.txt;  python3 direct.py > direct.txt;  for r in 86 135 149; do python3 direct_class.py $r; done > direct_class.txt;  python3 sweep13.py > sweep13.txt
