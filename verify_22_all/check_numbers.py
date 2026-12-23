#!/usr/bin/env python3
"""check_numbers.py -- verification session.  Reads the author's stored outputs (proofs_22_all/out) and checks the
numbers quoted in PROOF_22_all.md, Sections 0 and 9, and the bookkeeping of Theorem 8(b), (c) for n = 40..256.
It does not recompute anything; it reads files (and data/fw_sweep.csv, proofs_open_c/out/g1)."""
import os, re, csv
here = os.path.dirname(os.path.abspath(__file__))
A = os.path.join(here, '..', 'proofs_22_all', 'out')
R = os.path.join(here, '..')
ok_all = True
def say(name, ok, extra=''):
    global ok_all
    ok_all &= bool(ok); print(f"{'ok       ' if ok else 'DEVIATION'} {name} {extra}")
def kv(path): return dict(l.strip().split('=', 1) for l in open(path) if '=' in l)

# ---- 9.1
g = {n: kv(os.path.join(A, f'g1neck22_{n}.txt')) for n in range(3, 40)}
say("R(n) = 1 in every stored g1neck22_N.txt, N = 3..39", all(g[n]['R'] == '1' and g[n]['classes_without_path_to_zero'] == '0' for n in g))
say("largest distance to {0} at most 2", all(int(g[n]['max_distance_to_zero']) <= 2 for n in g), str({n: int(g[n]['max_distance_to_zero']) for n in range(31, 40)}))
za = [n for n in g if g[n]['zero_alone'] == '1']
say("K = {{0}} exactly at 3,4,5,6,7,8,14,15,16,30,31,32", za == [3, 4, 5, 6, 7, 8, 14, 15, 16, 30, 31, 32], str(za))
say("all codes on K at the other n", all(g[n]['codes_on_K_all'] == '1' for n in g if n not in za))
tab = {'classes': [28, 36, 21, 30, 32, 74, 84, 121, 137], 'cycles': [658, 765, 553, 738, 958, 1830, 2928, 4225, 5279],
       'periodic_states': [3659, 11167, 10418, 20505, 21435, 63865, 32672, 50087, 35400], 'max_distance_to_zero': [1, 1, 2, 2, 2, 2, 2, 2, 2],
       'K_cycles': [1, 1, 474, 515, 431, 1779, 2739, 4143, 5240]}
for key, vals in tab.items():
    say(f"table of 9.1, row {key}, n = 31..39", [int(g[n][key]) for n in range(31, 40)] == vals)
# classes / edges files: consistency with the key=value files, and R(n), K recomputed from the edge files
okc = True; oke = True; okd = True
for n in range(3, 40):
    cl = [l.split() for l in open(os.path.join(A, f'classes22_{n}.txt'))]
    ed = [l.split() for l in open(os.path.join(A, f'edges22_{n}.txt'))]
    if len(cl) != int(g[n]['classes']) or len(ed) != int(g[n]['class_edges']): okc = False
    if sum(int(c[5]) for c in cl) != int(g[n]['cycles']) or sum(int(c[4]) * int(c[2]) for c in cl) != int(g[n]['periodic_states']): okc = False
    zero = [int(c[0]) for c in cl if int(c[1], 16) == 0]
    if len(zero) != 1: okc = False; continue
    z = zero[0]
    succ = {}; pred = {}
    for e in ed:
        a, b = int(e[0]), int(e[1]); succ.setdefault(a, set()).add(b); pred.setdefault(b, set()).add(a)
    dist = {z: 0}; fr = [z]
    while fr:
        nx = []
        for v in fr:
            for u in pred.get(v, ()):
                if u not in dist: dist[u] = dist[v] + 1; nx.append(u)
        fr = nx
    if len(dist) != len(cl): oke = False
    if any(dist[int(c[0])] != int(c[8]) for c in cl): okd = False
    K = {z}; fr = [z]
    while fr:
        v = fr.pop()
        for u in succ.get(v, ()):
            if u not in K: K.add(u); fr.append(u)
    if any((int(c[0]) in K) != (c[9] == '1') for c in cl): okd = False
    if sum(int(c[5]) for c in cl if int(c[0]) in K) != int(g[n]['K_cycles']): okd = False
say("classes22_N / edges22_N: counts of classes, edges, cycles, periodic states equal those of g1neck22_N.txt", okc)
say("R(n) recomputed from the stored edge files: every class has a path to the class of {0}, N = 3..39", oke)
say("distances and K recomputed from the stored edge files equal the stored columns", okd)
# against the repository
okr = True
for n in range(8, 31):
    old = kv(os.path.join(R, 'proofs_open_c', 'out', 'g1', f'g1_22_{n}.txt'))
    if old['cycles'] != g[n]['cycles'] or old['periodic_states'] != g[n]['periodic_states']: okr = False
say("cycles and periodic states equal proofs_open_c/out/g1/g1_22_N.txt, N = 8..30", okr)
fw = {}
for row in csv.DictReader(open(os.path.join(R, 'data', 'fw_sweep.csv'))):
    if row['rule'] == '22': fw[int(row['n'])] = row
okf = all(int(fw[n]['cycles']) == int(g[n]['cycles']) and int(fw[n]['n_stable']) == int(g[n]['K_cycles']) and
          int(fw[n]['kstar']) == (1 if g[n]['zero_alone'] == '1' else 0) for n in range(4, 21))
say("fw_sweep.csv, n = 4..20: cycles, number of selected cycles = K_cycles, k* = 1 iff zero alone", okf)
say("fw_sweep.csv: every k_v of rule 22 is 0 or 1, n = 4..20; k*(4) = 1", all(set(fw[n]['k_c'].split('-')) <= {'0', '1'} for n in fw) and fw[4]['kstar'] == '1', f"k* by n: { {n: int(fw[n]['kstar']) for n in sorted(fw)} }")

# ---- 9.2
rows = [l.split() for l in open(os.path.join(A, 'seed22_3_320.txt')) if not l.startswith('#')]
ret = [int(r[0]) for r in rows if r[1] == '1']; und = [int(r[0]) for r in rows if r[1] == '-1']
say("9.2: list of returning n", ret == [3, 4, 5, 6, 7, 8, 14, 15, 16, 30, 31, 32, 61, 62, 63, 64, 121, 125, 126, 127, 128, 241, 253, 254, 255, 256])
say("9.2: 27 undecided, 21 of them not 1 (mod 4), the six others 209, 293, 301, 305, 313, 317", len(und) == 27 and sum(1 for n in und if n % 4 != 1) == 21 and [n for n in und if n % 4 == 1] == [209, 293, 301, 305, 313, 317])
say("9.2: 218 decided ring sizes that are not 1 (mod 4)", sum(1 for r in rows if int(r[0]) % 4 != 1 and r[1] != '-1') == 218)
t = {int(r[0]): int(r[2]) for r in rows if r[1] == '1'}
say("9.2: return times at n = 1 (mod 4)", {n: t[n] for n in t if n % 4 == 1} == {5: 5, 61: 78, 121: 4437, 125: 142, 241: 1303564, 253: 270})
q = [l.split() for l in open(os.path.join(A, 'seed22_quick_321_4093.txt')) if not l.startswith('#')]
say("9.2: second file: n = 1 (mod 4), 321..4093; returns only at 509, 1021, 2045, 4093 at times 2^k + 14",
    [int(r[0]) for r in q] == list(range(321, 4094, 4)) and {int(r[0]): int(r[2]) for r in q if r[1] == '1'} == {509: 526, 1021: 1038, 2045: 2062, 4093: 4110})

# ---- 9.3 and Theorem 8
P = {}
cnt = {}
for fn in ('poor22.txt', 'poor22_165_256.txt', 'poor22_more.txt'):
    for l in open(os.path.join(A, fn)):
        if l.startswith('#') or not l.strip(): continue
        f = l.split(); n, ty, kind = int(f[0]), f[1], f[4]
        cnt.setdefault(fn, []).append((n, ty, kind, int(f[5])))
        if kind in ('Z', 'R') or (n, ty) not in P: P[(n, ty)] = kind
c1 = cnt['poor22.txt']; c2 = cnt['poor22_165_256.txt']
say("9.3: first file 127 pairs, 18 Z, 109 R, longest 134547133 at n = 161 (U7)", len(c1) == 127 and sum(1 for x in c1 if x[2] == 'Z') == 18 and sum(1 for x in c1 if x[2] == 'R') == 109 and max(c1, key=lambda x: x[3])[:2] == (161, 'U7') and max(x[3] for x in c1) == 134547133)
none2 = sorted((x[0], x[1]) for x in c2 if x[2] == 'NONE')
say("9.3: second file 78 pairs, 54 found; none for U11 at 165,...,253 (9), U8a at 192, 208, U4/U7 at 13", len(c2) == 78 and len(none2) == 24 and
    [n for n, ty in none2 if ty == 'U11'] == [165, 176, 187, 198, 209, 220, 231, 242, 253] and [n for n, ty in none2 if ty == 'U8a'] == [192, 208] and sum(1 for n, ty in none2 if ty in ('U4', 'U7')) == 13)
lens = {'U8a': 8, 'U8b': 8, 'U10': 10}
seedret = set(ret)
seed1 = {}
for fn in ('seed22_3_320.txt', 'seed22_209.txt', 'seed22_293_317.txt'):
    for l in open(os.path.join(A, fn)):
        if l.startswith('#'): continue
        f = l.split()
        if int(f[0]) not in seed1 or seed1[int(f[0])] == -1: seed1[int(f[0])] = int(f[1])
def family(n):
    return any(n in (2 ** k - 2, 2 ** k - 1, 2 ** k) for k in range(2, 12)) and n != 2
nb = nc = 0; unsettled = []; noret = 0; returns = []
for n in range(40, 257):
    r = family(n) if n % 4 != 1 else (seed1[n] == 1)
    if n % 4 == 1 and seed1[n] == -1: unsettled.append((n, 'seed'))
    if r: returns.append(n); continue
    noret += 1
    if n % 8 and n % 10:
        nb += 1; continue          # Theorem 8(b); n >= 44 whenever 11 divides n in this range
    need = [ty for ty, p in lens.items() if n % p == 0]
    if all(P.get((n, ty)) in ('Z', 'R') for ty in need): nc += 1
    else: unsettled.append((n, [ty for ty in need if P.get((n, ty)) not in ('Z', 'R')]))
say("9.3: n = 40..256: returns at 14, no return at 203; Theorem 8(b) at 162, 8(c) at 40, unsettled 208 (U8a)",
    returns == [61, 62, 63, 64, 121, 125, 126, 127, 128, 241, 253, 254, 255, 256] and noret == 203 and nb == 162 and nc == 40 and unsettled == [(208, ['U8a'])], f"returns {len(returns)}, no return {noret}, (b) {nb}, (c) {nc}, unsettled {unsettled}")
say("multiples of 11 in 40..256 not divisible by 8 or 10 are all >= 44 (Lemma II applies)", all(n >= 44 for n in range(40, 257) if n % 11 == 0))
# timing sentences
tl = open(os.path.join(A, 'batch_3_36.log')).read() + open(os.path.join(A, 'batch_37_38.log')).read() + open(os.path.join(A, 'batch_39.log')).read()
print("timing logs (for the sentence '2 s at n = 30, 8 minutes at n = 38, 18 minutes at n = 39'):")
for l in tl.splitlines():
    if re.search(r'\b(30|38|39)\b', l): print("   ", l[:160])
print("ALL OK" if ok_all else "SOME DEVIATION")
