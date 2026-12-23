#!/usr/bin/env python3
"""compare_flips.py -- verification session.  The stored flips of 9.3 (proofs_22_all/out/poor22*.txt, kind Z or R)
against out/flips_recheck.txt (my program flip.c): Z must be ZERO, R must be a cycle whose states jointly contain
all eight codes (computed on the whole cycle, not concluded from the number of rotations)."""
import os, re
here = os.path.dirname(os.path.abspath(__file__))
A = os.path.join(here, '..', 'proofs_22_all', 'out')
mine = {}
for l in open(os.path.join(here, 'out', 'flips_recheck.txt')):
    m = re.match(r'n=(\d+) word=(\d+) j=(-?\d+) (\w+)(.*)', l)
    n, word, j, kind, rest = int(m.group(1)), m.group(2), int(m.group(3)), m.group(4), m.group(5)
    mine[(n, word, j)] = (kind, rest)
tot = 0; bad = []; z = r = 0; steps_same = 0; minrot = 10 ** 9; byfile = {}
for fn in ('poor22.txt', 'poor22_165_256.txt', 'poor22_more.txt'):
    for l in open(os.path.join(A, fn)):
        if l.startswith('#') or not l.strip(): continue
        f = l.split()
        if f[4] not in ('Z', 'R'): continue
        tot += 1; key = (int(f[0]), f[2], int(f[3]))
        if key not in mine: bad.append((key, 'missing')); continue
        kind, rest = mine[key]
        if f[4] == 'Z':
            if kind != 'ZERO': bad.append((key, kind))
            else: z += 1
        else:
            if kind != 'CYCLE' or ' rich ' not in rest: bad.append((key, kind + rest))
            else:
                r += 1
                minrot = min(minrot, int(re.search(r'rotations_of_a_state=(\d+)', rest).group(1)))
                if int(re.search(r'steps=(\d+)', rest).group(1)) == int(f[5]): steps_same += 1
        byfile[fn] = byfile.get(fn, 0) + 1
print(f"stored flips with kind Z or R: {tot} ({byfile}); confirmed Z (orbit reaches the zero state): {z}; confirmed R (cycle with all eight codes): {r}; deviations: {bad}")
print(f"least number of rotations of a state of an end cycle of kind R: {minrot}; R flips with the same number of steps as stored: {steps_same} of {r}")
