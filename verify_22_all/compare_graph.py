#!/usr/bin/env python3
"""compare_graph.py -- verification session.  My out/neck_graph_N.txt (program neck_graph.c) against the author's
proofs_22_all/out/g1neck22_N.txt and classes22_N.txt: necklaces, classes, cycles, periodic states, class edges,
R(n), largest distance, classes and cycles in K, codes on K; and the classes that lack a code against Theorem 5."""
import os, re, sys
here = os.path.dirname(os.path.abspath(__file__))
A = os.path.join(here, '..', 'proofs_22_all', 'out')
keys = ['necklaces', 'classes', 'cycles', 'periodic_states', 'class_edges', 'R', 'max_distance_to_zero', 'K_classes', 'K_cycles']
words = {'01': 'U2', '0011': 'U4', '0001011': 'U7', '0001101': "U7'", '00000011': 'U8a', '00001001': 'U8a', '00111111': 'U8a',
         '00000101': 'U8b', '00011011': 'U8b', '0000001001': 'U10', '0000111111': 'U10', '00001001111': 'U11', '00001111001': "U11'"}
plen = {'U2': 2, 'U4': 4, 'U7': 7, "U7'": 7, 'U8a': 8, 'U8b': 8, 'U10': 10, 'U11': 11, "U11'": 11}
lack = {'U2': '000,001,011,100,110,111,', 'U4': '000,010,101,111,', 'U7': '111,', "U7'": '111,', 'U8a': '101,', 'U8b': '111,', 'U10': '101,', 'U11': '101,', "U11'": '101,'}
canon = lambda s: min(s[i:] + s[:i] for i in range(len(s)))
cw = {canon(w): t for w, t in words.items()}
done = []; dev = []; t5 = []
for n in range(3, 40):
    p = os.path.join(here, 'out', f'neck_graph_{n}.txt')
    if not os.path.exists(p) or os.path.getsize(p) == 0: continue
    lines = open(p).read().splitlines()
    mine = dict(t.split('=') for t in lines[0].split())
    theirs = dict(l.strip().split('=', 1) for l in open(os.path.join(A, f'g1neck22_{n}.txt')) if '=' in l)
    for k in keys:
        if mine[k] != theirs[k]: dev.append((n, k, mine[k], theirs[k]))
    mask = int(mine['codes_on_K_mask']); digits = ''.join(str(v) for v in range(8) if (mask >> v) & 1)
    if digits != theirs['codes_on_K']: dev.append((n, 'codes_on_K', digits, theirs['codes_on_K']))
    # Theorem 5 on my list of classes that lack a code
    types = set()
    for l in lines[1:]:
        m = re.match(r'poor n=\d+ word=(\d+) cycles=\d+ len=\d+ lacks=(\S+) dist=(-?\d+) inK=(\d)', l)
        w = canon(m.group(1))
        if w not in cw or lack[cw[w]] != m.group(2): t5.append((n, l))
        else: types.add(cw[w])
    want = {t for t, q in plen.items() if n % q == 0}
    if types != want: t5.append((n, 'types present', sorted(types), 'expected', sorted(want)))
    done.append(n)
print("ring sizes compared:", done)
print("deviations from the author's g1neck22_N.txt:", dev if dev else "none")
print("classes that lack a code, against Theorem 5 (words, codes lacking, and each type present exactly where its word length divides n):", t5 if t5 else "no deviation")
