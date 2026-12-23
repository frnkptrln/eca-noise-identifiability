#!/usr/bin/env python3
"""compare_edges.py DIR NMIN NMAX -- the complete edge sets of G1 up to rotation, rules 18 and 146:
the author's big18.c (run again here; DIR/a_classes_N.txt, DIR/a_edges_N.txt) against necklace.c of this folder
(DIR/v_edges_N.txt).  Classes are named by their keys.  Also: every edge of the author's file joins existing classes,
the class file and the summary written by this run of big18.c are the stored ones, and the class file written by this
run of necklace.c is the one stored in out/necklace/."""
import os, sys
here = os.path.dirname(os.path.abspath(__file__))
d, nmin, nmax = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
bad = 0; tot = 0
for n in range(nmin, nmax + 1):
    cls = [l.split() for l in open(os.path.join(d, f'a_classes_{n}.txt'))]
    stored = open(os.path.join(here, '..', 'proofs_18_146', 'out', 'big18', f'classes_{n}.txt')).read()
    same_cls = open(os.path.join(d, f'a_classes_{n}.txt')).read() == stored
    same_cls = same_cls and open(os.path.join(d, f'a_big18_{n}.txt')).read() == open(os.path.join(here, '..', 'proofs_18_146', 'out', 'big18', f'big18_{n}.txt')).read()
    same_mine = open(os.path.join(d, f'v_classes_{n}.txt')).read() == open(os.path.join(here, 'out', 'necklace', f'classes_{n}.txt')).read()
    key = {int(c[0]): c[10] for c in cls}; ncls = len(cls); key[ncls] = 'ones'
    ea = {18: set(), 146: set()}; invalid = 0
    for l in open(os.path.join(d, f'a_edges_{n}.txt')):
        r, a, b = map(int, l.split())
        if not (0 <= a <= ncls and 0 <= b <= ncls) or (r == 18 and (a == ncls or b == ncls)) or a == b: invalid += 1; continue
        ea[r].add((key[a], key[b]))
    ev = {18: set(), 146: set()}
    for l in open(os.path.join(d, f'v_edges_{n}.txt')):
        r, a, b = l.split(); ev[int(r)].add((a, b))
    stored_big = open(os.path.join(here, '..', 'proofs_18_146', 'out', 'big18', f'big18_{n}.txt')).read().split('\n')
    ce = [int(l.split('=')[1]) for l in stored_big if l.strip().startswith('class_edges=')]
    ok = same_cls and same_mine and invalid == 0 and ea[18] == ev[18] and ea[146] == ev[146] and ce == [len(ea[18]), len(ea[146])]
    bad += not ok; tot += len(ea[18]) + len(ea[146])
    print(f'n={n} classes={ncls} author_files_as_stored={int(same_cls)} class_file_of_necklace_as_stored_here={int(same_mine)} edges_18={len(ea[18])} edges_146={len(ea[146])} stored_class_edges={ce} edges_with_a_wrong_endpoint={invalid} only_author_18={len(ea[18] - ev[18])} only_here_18={len(ev[18] - ea[18])} only_author_146={len(ea[146] - ev[146])} only_here_146={len(ev[146] - ea[146])}')
print('ring sizes:', nmin, '..', nmax, '; edges compared:', tot, '; ring sizes with a difference:', bad)
sys.exit(1 if bad else 0)
