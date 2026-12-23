#!/bin/bash
# all cases of question 4; ./vr is verify64r.c, ./vo is verify64.c, both compiled unchanged; shim.so shortens only the 60 s wait
cd /home/claude/nacht/check/v64r; mkdir -p t; rm -f t/*
R(){ nice -n 15 bash -c "ulimit -v 2500000; LD_PRELOAD=./shim.so timeout 60 $1" 2>&1 | grep -v ' s: .* of the steps, '; echo "exit ${PIPESTATUS[0]}"; }
H(){ echo; echo "=== $*"; }
H "0 original program, short log"; R "./vo short.log 1 2"
H "1 fresh run, short log"; R "./vr short.log 1 2 t/r1"; cat t/r1
H "1b same record again, nothing left to compute"; R "./vr short.log 1 2 t/r1"; wc -l < t/r1
H "2 long log, killed three times (SIGKILL), then continued"
for d in 0.5 0.8 0.5; do nice -n 15 bash -c "ulimit -v 2500000; LD_PRELOAD=./shim.so exec ./vr long.log 1 2 t/r2" > t/o2 2>&1 & p=$!; sleep $d; kill -9 $p; wait $p 2>/dev/null; grep '^record' t/o2; echo "lines in the record after the kill: $(wc -l < t/r2)"; done
R "./vr long.log 1 2 t/r2"; echo "lines $(wc -l < t/r2), different segments $(awk '{print $2}' t/r2|sort -u|wc -l), not ok $(grep -vc '^ok ' t/r2)"
H "3 ok line with a wrong end state"; head -4 t/r1 > t/r3; sed -i '2s/.$/0/;2s/^\(.*\).\(.\)$/\1f\2/' t/r3; cat t/r3; R "./vr short.log 1 2 t/r3"
H "3b honest WRONG line in the record, right log"; (head -3 t/r1; sed -n '4s/^ok/WRONG/;4s/.$/0/p' t/r1) > t/r3b; cat t/r3b; R "./vr short.log 1 2 t/r3b"
H "3c ok and WRONG for the same segment"; (head -4 t/r1; sed -n '4s/^ok/WRONG/;4s/.$/0/p' t/r1) > t/r3c; tail -2 t/r3c; R "./vr short.log 1 2 t/r3c"
H "4 last line truncated, every length"; L=$(sed -n 4p t/r1); echo "line: $L"
for ((k=0;k<=${#L};k++)); do (head -3 t/r1; printf '%s' "${L:0:k}") > t/r4; o=$(R "./vr short.log 1 2 t/r4"); o2=$(R "./vr short.log 1 2 t/r4"); echo "$k chars: first start: $(grep -o '^record line does not fit\|^segments: .*record)' <<<"$o") ; next start: $(grep -o '^record line does not fit\|^segments: .*record)' <<<"$o2")"; done
H "5 log with one wrong state (mark 4)"; awk '/^m/{c++} c==4&&/^m/{sub(/.$/,"0")} 1' short.log > t/bad.log; diff short.log t/bad.log; R "./vr t/bad.log 1 2 t/r5"; cat t/r5
H "5b the same again with its record"; R "./vr t/bad.log 1 2 t/r5"
H "5c right log with the record of the wrong log"; R "./vr short.log 1 2 t/r5"
H "5d wrong log with the full record of the right log"; R "./vr t/bad.log 1 2 t/r1"
H "6 record of another log"; R "./vr other.log 1 2 t/r1"
H "6b log with a wrong START state, full record of the right log"; sed '/^s/s/4cee9faf4cee9faf/123456789abcdef1/' short.log > t/badstart.log; diff short.log t/badstart.log; R "./vr t/badstart.log 1 2 t/r1"
H "6c the same log, fresh"; R "./vr t/badstart.log 1 2 t/r6c"
H "6d same states under another chain number, record of chain 1"; sed 's/^\([sm]\) 1 /\1 2 /; s/^l 1 \(.*\) 1 6$/l 2 \1 2 6/' short.log > t/ch2.log; R "./vr t/ch2.log 2 2 t/r1"
H "7 wrong log with a record WRITTEN FROM THE LOG by awk, no computation"; awk '/^s/{a=0} /^[ml]/{printf "ok %d %s %s %s\n",n++,a,$3,$4; a=$3}' t/bad.log > t/r7; R "./vr t/bad.log 1 2 t/r7"
H "8 every line of a half record twice"; (head -5 t/r1; head -5 t/r1) > t/r8; R "./vr short.log 1 2 t/r8"
H "9 record not writable (/dev/full)"; R "./vr short.log 1 2 /dev/full"
