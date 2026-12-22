#!/bin/sh
# Writes the files of out/ again (about 20 to 30 minutes on one core; graph37 for 30 cells needs 5 GB).   usage: sh run.sh [short]     short: a few minutes
set -e
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
B=$(mktemp -d)
for p in pictures graph37 lemma6 prop5 quiet_codes; do gcc -O2 -o "$B/$p" $p.c; done
S=${1:-long}
if [ "$S" = short ]; then L2=14; G=22; P=60; else L2=17; G=27; P=126; fi
"$B/pictures" lemma2 3 $L2 > out/lemma2_all_pictures.txt
{ "$B/pictures" lemma3 2 7 60; "$B/pictures" lemma3 4 13 40; "$B/pictures" lemma3 6 19 $([ "$S" = short ] && echo 27 || echo 40); [ "$S" = short ] || "$B/pictures" lemma3 8 25 31; } > out/lemma3_all_pictures.txt
{ "$B/pictures" inside 3 13; "$B/pictures" inside 14 23 6; } > out/lemma3_inside.txt
"$B/pictures" random 100000 > out/lemma3_random_pictures.txt
"$B/pictures" minballs 3 13 > "$B/a"; "$B/graph37" 3 13 minballs > "$B/b"; cmp "$B/a" "$B/b" && echo "least number of balls of every state, n = 3..13: the enumeration of all pictures and the parse in graph37.c agree ($(wc -l < "$B/a") states)" > out/minballs.txt
{ "$B/graph37" 3 $G balls; [ "$S" = short ] || "$B/graph37" 28 30; } > out/graph37.txt
"$B/lemma6" 6 28 > out/lemma6.txt
"$B/prop5" 8 $P 84 > out/prop5.txt
"$B/quiet_codes" > out/quiet_codes.txt
python3 table37.py > out/table37.txt
python3 lemma78.py 40 > out/lemma78.txt
python3 section6.py > out/section6.txt
python3 addition_c.py > out/addition_c.txt
# k_v from the definitions, with the program of 21 December 2026 (written for rules 154, 43, 142, 94, 26 and others, before this proof existed)
gcc -O2 -o "$B/defs" ../verify_paper_v3/defs.c
{ "$B/defs" 37 8 $([ "$S" = short ] && echo 15 || echo 18); "$B/defs" 91 8 12; } > out/indices_from_definitions.txt
rm -r "$B"
