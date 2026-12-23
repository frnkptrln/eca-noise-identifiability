#!/bin/bash
# samples at the special ring sizes 63, 64, 127, 128: 20000 states per rule and kind, one process at a time
cd "$(dirname "$0")"
: > out/sample128.txt
for n in 63 64 127 128; do for r in 18 146; do for k in 0 1 2; do ./sample128 $n $r $k 20000 20261224 >> out/sample128.txt; done; done; done
T=$(awk '{for(i=1;i<=NF;i++){split($i,a,"="); if(a[1]=="cycles_searched") c+=a[2]; if(a[1]=="one_edge") e+=a[2]; if(a[1]=="two_edges") d+=a[2]; if(a[1]=="no_path_found") s+=a[2]; if(a[1]=="over_the_step_limit") o+=a[2]; if(a[1]=="cycle_too_long") t+=a[2]}} END{print "total: runs " NR ", cycles_searched " c ", one_edge " e ", two_edges " d ", no_path_found " s ", over_the_step_limit " o ", cycle_too_long " t}' out/sample128.txt)
echo "$T" >> out/sample128.txt
echo done > out/sample128.done
