cd /home/claude/nacht/check/new_22_all/copy
P=proofs_22_all; ORIG=/home/claude/eca-noise-identifiability/proofs_22_all
t(){ # file, sed expr, label
 cp $ORIG/$1 $P/$1; sed -i -E "$2" $P/$1
 if cmp -s $ORIG/$1 $P/$1; then echo "NOCHANGE $3"; else
 r=$(nice -n 15 bash -c 'ulimit -v 2500000; timeout 120 python3 -m pytest proofs_22_all/test_22_all.py -q -p no:cacheprovider' 2>&1 | grep -E '^FAILED|passed|failed' | cut -c1-120 | tr '\n' '|')
 echo "$3 [$(diff $ORIG/$1 $P/$1 | grep -c '^>') line(s)] => $r"; fi
 cp $ORIG/$1 $P/$1; }
D=PROOF_22_all.md
t $D '227s/12285/12286/' 'DOC 12285->12286 (allowed words; a constant of the tests)'
t $D '441s/ 121, 125/ 123, 125/' 'DOC return size 121->123 in 9.2 (a constant of the tests)'
t $D '431s/\| 1 \| 1 \| 2/| 1 | 1 | 3/' 'DOC largest distance at n=33 2->3 (said to be read)'
t $D '336s/47357267/47357268/' 'DOC 47357267->8 (said unread)'
t $D '455s/54 of 78/55 of 78/' 'DOC 54->55 of 78 (said unread)'
t out/seed22_3_320.txt 's/^62 1 32 /62 1 33 /' 'OUT seed time n=62'
t out/seed22_3_320.txt 's/^61 1 78 /61 1 79 /' 'OUT seed time n=61 (n=1 mod 4)'
t out/g1neck22_33.txt 's/^max_distance_to_zero=.*/max_distance_to_zero=1/' 'OUT largest distance n=33 2->1'
t out/g1neck22_33.txt 's/^max_distance_to_zero=.*/max_distance_to_zero=3/' 'OUT largest distance n=33 2->3'
t out/g1neck22_33.txt 's/^K_cycles=474/K_cycles=475/' 'OUT cycles in K n=33 (said unread)'
t out/basin_depth.txt 's/^U11 22 11 660 9/U11 22 11 661 8/' 'OUT depth and states of U11 at 22'
t out/basin_depth.txt 's/^U10 20 20 86290 45/U10 20 20 86290 46/' 'OUT depth of U10 at 20'
t out/depth22.txt 's/remaining_edges=2403/remaining_edges=2404/' 'OUT 2403 (said unread)'
t out/check_units.txt 's/1,28,True/1,28,False/' 'OUT check_units (said unread)'
t out/sft_brute.txt 's/xor=([0-9]+)/xor=1\1/' 'OUT sft_brute xor'
