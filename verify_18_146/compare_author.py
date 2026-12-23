#!/usr/bin/env python3
"""compare_author.py -- verification of proofs_18_146, written by the verifying session.
Compares the stored outputs of the author (proofs_18_146/out) with the outputs of this folder:
  out/necklace.txt, out/necklace/classes_N.txt  (necklace.c, n = 4..32: cycles and G1 up to rotation, own method)
  out/g1.txt                                    (g1.c, n = 4..26: all 2^n states, all edges of G1)
  out/direct.txt, out/direct_complements.txt    (direct.c: gamma and k_v from the definitions)
and checks the stored outputs for internal consistency, and the table of the document against the outputs of this folder."""
import os, re, sys
here = os.path.dirname(os.path.abspath(__file__))
A = os.path.join(here, '..', 'proofs_18_146')
bad = 0; done = {}
def check(c, msg, key=None):
    global bad
    if key: done[key] = done.get(key, 0) + 1
    if not c: bad += 1; print('DISAGREE', msg)
def special(n): return (n & (n - 1)) == 0 or ((n + 1) & n) == 0
def pow2(n): return (n & (n - 1)) == 0
# ---------- author's files
def read_big(n):
    d = {}; cur = d
    for line in open(os.path.join(A, 'out', 'big18', f'big18_{n}.txt')):
        k, v = line.strip().split('=')
        if k == 'rule': cur = d.setdefault(int(v), {})
        else: cur[k] = v
    return d
def read_cls_author(n):
    rows = {}
    for line in open(os.path.join(A, 'out', 'big18', f'classes_{n}.txt')):
        f = list(map(int, line.split()))
        rows[f[10]] = dict(rep=f[1], length=f[2], size=f[3], codes=f[4], r18=f[5], f18=f[6], r146=f[7], f146=f[8], kinks=f[9])
    return rows
def read_g1ring(rule, n):
    d = {}
    for line in open(os.path.join(A, 'out', 'g1ring', f'g1_{rule}_{n}.txt')):
        if '=' in line and ':' not in line: k, v = line.strip().split('='); d[k] = v
        elif line.startswith('closed_class_0'): d['closed_size'] = re.search(r'size=(\d+)', line).group(1); d['closed_codes'] = re.search(r'codes=(\S+)', line).group(1)
    return d
# ---------- my files
def read_necklace():
    res = {}; cur = None
    for line in open(os.path.join(here, 'out', 'necklace.txt')):
        t = line.split()
        if not t: continue
        if t[0] == 'n': cur = res.setdefault(int(t[1]), {}); cur.update(zip(t[2::2], t[3::2]))
        elif t[0] == 'cycles_rule18': cur.update(zip(t[0::2], t[1::2]))
        elif t[0] == 'rule': cur.setdefault(int(t[1]), {}).update(zip(t[2::2], t[3::2]))
    return res
def read_cls_mine(n):
    rows = {}
    for line in open(os.path.join(here, 'out', 'necklace', f'classes_{n}.txt')):
        f = list(map(int, line.split()))
        rows[f[0]] = dict(length=f[1], size=f[2], codes=f[3], kinks=f[4], r18=f[5], f18=f[6], r146=f[7], f146=f[8], e18=f[9], e146=f[10], d18=f[11], d146=f[12])
    return rows
def read_blocks(fn):
    res = {}; cur = None
    for line in open(os.path.join(here, 'out', fn)):
        t = line.split()
        if not t: continue
        if t[0] == 'rule': cur = res.setdefault((int(t[1]), int(t[3])), {}); cur.update(zip(t[4::2], t[5::2]))
        elif t[0] == 'k': cur['k'] = t[1]; cur['kstar'] = t[3]
        elif t[0] == 'classes_other':
            cur.update(zip(t[0:6:2], t[1:6:2]))
        else: cur.update(zip(t[0::2], t[1::2]))
    return res
nk = read_necklace(); g1 = read_blocks('g1.txt'); dr = read_blocks('direct.txt'); dc = read_blocks('direct_complements.txt')
# 1. necklace.c against big18 (n = 4..32)
for n in sorted(nk):
    b = read_big(n); m = nk[n]
    for ka, km in (('cycles_rule18', 'cycles_rule18'), ('periodic_states_rule18', 'periodic_states_rule18'), ('rotation_classes_rule18', 'rotation_classes_rule18'), ('states_walked', 'states_without_111')):
        check(b[ka] == m[km], f'n={n} {ka}: author {b[ka]}, here {m[km]}', 'big18 summary lines against necklace.c')
    for rule in (18, 146):
        for k in ('cycles', 'classes', 'class_edges', 'cycles_with_path_to_zero', 'classes_with_path_to_zero', 'every_cycle_has_path_to_zero', 'edge_leaves_zero',
                  'cycles_reached_from_zero', 'classes_reached_from_zero', 'codes_reached_from_zero_mask'):
            check(b[rule][k] == m[rule][k], f'n={n} rule={rule} {k}: author {b[rule][k]}, here {m[rule][k]}', 'big18 summary lines against necklace.c')
        if rule == 146: check(b[146]['ones_reached_from_zero'] == m[146]['ones_reached_from_zero'], f'n={n} ones_reached_from_zero', 'big18 summary lines against necklace.c')
        check(m[rule]['descent_holds'] == '1' and m[rule]['corollary10_holds'] == '1', f'n={n} rule={rule} descent / Corollary 10', 'necklace.c: descent of Theorem 12 and Corollary 10 (n = 4..32)')
    # 2. class lists, by key
    ca = read_cls_author(n); cm = read_cls_mine(n)
    check(set(ca) == set(cm), f'n={n} keys of the rotation classes differ: {len(ca)} / {len(cm)}', 'class lists (keys)')
    for key in set(ca) & set(cm):
        for k in ('length', 'size', 'codes', 'kinks', 'r18', 'f18', 'r146', 'f146'):
            check(ca[key][k] == cm[key][k], f'n={n} class {key} {k}: author {ca[key][k]}, here {cm[key][k]}', 'class lines (8 fields each)')
    # 6. internal consistency of the author's files
    check(len(ca) == int(b['rotation_classes_rule18']), f'n={n} number of class lines', 'internal consistency')
    check(sum(r['size'] for r in ca.values()) == int(b['cycles_rule18']), f'n={n} sum of cycles_in_class', 'internal consistency')
    check(sum(r['size'] * r['length'] for r in ca.values()) == int(b['periodic_states_rule18']), f'n={n} sum of length * cycles_in_class', 'internal consistency')
    check(all(n % r['size'] == 0 for r in ca.values()), f'n={n} cycles_in_class divides n', 'internal consistency')
    check(max(r['length'] for r in ca.values()) == int(b['longest_cycle']), f'n={n} longest_cycle', 'internal consistency')
    for rule, rk, fk in ((18, 'r18', 'f18'), (146, 'r146', 'f146')):
        extra = 1 if rule == 146 else 0
        check(sum(r['size'] for r in ca.values() if r[rk]) + extra * int(b[146]['classes_with_path_to_zero'] == b[146]['classes']) == int(b[rule]['cycles_with_path_to_zero']), f'n={n} rule={rule} cycles_with_path_to_zero', 'internal consistency')
        check(sum(r['size'] for r in ca.values() if r[fk]) == int(b[rule]['cycles_reached_from_zero']) - int(b[146].get('ones_reached_from_zero', 0)) * extra, f'n={n} rule={rule} cycles_reached_from_zero', 'internal consistency')
        cod = 0
        for r in ca.values():
            if r[fk]: cod |= r['codes']
        check(cod == int(b[rule]['codes_reached_from_zero_mask']), f'n={n} rule={rule} codes mask', 'internal consistency')
        check(int(b[rule]['cycles']) == int(b['cycles_rule18']) + extra and int(b[rule]['classes']) == int(b['rotation_classes_rule18']) + extra, f'n={n} rule={rule} cycles/classes', 'internal consistency')
        # k_by_theorem from the stored lines themselves
        kb = b[rule]['k_by_theorem']
        if b[rule]['edge_leaves_zero'] == '1': exp = '-'.join('0' if (cod >> v) & 1 else '1' for v in range(8))
        else: exp = '0-1-1-1-1-1-1-2'
        check(kb == exp, f'n={n} rule={rule} k_by_theorem {kb} / {exp}', 'internal consistency')
        check((b[rule]['edge_leaves_zero'] == '0') == special(n), f'n={n} rule={rule} edge_leaves_zero', 'pattern')
        check(b[rule]['every_cycle_has_path_to_zero'] == '1', f'n={n} rule={rule} Z(n)', 'pattern')
# 3. kinks.txt against my class lists
cur = None; kin = {}
for line in open(os.path.join(A, 'out', 'kinks.txt')):
    if line.strip().startswith('no_edge_to_zero'): continue
    f = dict(p.split('=') for p in line.split())
    if 'rule' in f: cur = kin.setdefault((int(f['n']), int(f['rule'])), {'other': int(f['classes_other_than_zero']), 'rows': {}})
    else: cur['rows'][int(f['kinks'])] = (int(f['classes']), int(f['with_edge_to_zero']), int(f['with_edge_to_fewer_kinks']))
for (n, rule), v in sorted(kin.items()):
    cm = read_cls_mine(n); rows = {}
    for key, r in cm.items():
        if key == 0: continue
        c, z, fw = rows.get(r['kinks'], (0, 0, 0))
        rows[r['kinks']] = (c + 1, z + r['e18' if rule == 18 else 'e146'], fw + r['d18' if rule == 18 else 'd146'])
    check(v['other'] == len(cm) - 1 and v['rows'] == rows, f'kinks.txt n={n} rule={rule}: author {v}, here {rows}', 'kinks.txt (n = 7, 8, 15, 16, 31, 32, both rules)')
# 4. g1.c (all states) against g1ring and big18
for (rule, n), m in sorted(g1.items(), key=lambda t: (t[0][1], t[0][0])):
    g = read_g1ring(rule, n); b = read_big(n)
    for ka, km in (('cycles', 'cycles'), ('periodic_states', 'periodic_states'), ('edges', 'edges')):
        check(g[ka] == m[km], f'g1ring n={n} rule={rule} {ka}: author {g[ka]}, here {m[km]}', 'g1ring (cycles, periodic states, edges of G1) against g1.c')
    check(g['closed_classes'] == '1' and g['closed_size'] == m['reachable_from_zero'], f'g1ring n={n} rule={rule} closed class', 'g1ring (cycles, periodic states, edges of G1) against g1.c')
    check(b[rule]['cycles'] == m['cycles'] and b[rule]['classes'] == m['classes'] and b[rule]['every_cycle_has_path_to_zero'] == m['Z'] and b[rule]['cycles_reached_from_zero'] == m['reachable_from_zero']
          and (b[rule]['edge_leaves_zero'] == '1') == (int(m['out_edges_of_zero']) > 0), f'big18 against g1.c n={n} rule={rule}', 'big18 against g1.c')
    check(m['kappa_constant_on_cycles'] == '1' and m['periodic_state_with_111_other_than_one'] == '0' and m['cor10'] == '1' and m['descent_holds'] == '1', f'g1.c n={n} rule={rule} kappa / 111 / Corollary 10 / descent', 'g1.c: Lemma 8(c), Lemma 1(d), Corollary 10, descent of Theorem 12')
    if n % 2 == 0 and pow2(n + 2) and n >= 6: check(m['one_parity_closed'] == '1' and m['one_parity_equals_reachable_from_zero'] == '1', f'Proposition 11 n={n} rule={rule}', 'g1.c: Proposition 11')
# 5. k vectors
for (rule, n), m in sorted(dr.items()):
    check(read_big(n)[rule]['k_by_theorem'] == m['k'], f'k_by_theorem n={n} rule={rule}', 'k_by_theorem against direct.c (n = 4..17)')
for line in open(os.path.join(A, 'out', 'direct_check.txt')):
    f = line.split()
    if len(f) < 8: continue
    rule, n = int(f[0]), int(f[1])
    m = dr.get((rule, n)) or dc.get((rule, n))
    if m is None: continue
    check(f[2] == m['cycles'] and f[3] == m['gamma_min'] and f[4] == m['selected'] and f[6] == m['k'] and f[7] == m['kstar'], f'direct_check.txt {rule} {n}: {f} / {m["k"]}', 'direct_check.txt against direct.c (n = 4..11)')
    if rule == 146: check(f[8] == m['gamma_one_minus_gamma_min'], f'direct_check.txt gamma(1) {n}', 'direct_check.txt against direct.c (n = 4..11)')
# 7. the table of the document against the outputs of this folder
doc = open(os.path.join(A, 'PROOF_18_146.md'), encoding='utf-8').read()
for n in sorted(nk):
    m = nk[n]; cod = int(m[18]['codes_reached_from_zero_mask'])
    check(m[18]['codes_reached_from_zero_mask'] == m[146]['codes_reached_from_zero_mask'], f'codes differ between the rules n={n}', 'table of the document')
    if m[18]['edge_leaves_zero'] == '1': k = '-'.join('0' if (cod >> v) & 1 else '1' for v in range(8))
    else: k = '0-1-1-1-1-1-1-2'
    if (18, n) in dr: check(dr[(18, n)]['k'] == k and dr[(146, n)]['k'] == k, f'k from the definitions n={n}', 'table of the document')
    row = f"| {n} | {m['cycles_rule18']} | {m['rotation_classes_rule18']} | {'yes' if m[18]['every_cycle_has_path_to_zero'] == '1' else 'no'}, {'yes' if m[146]['every_cycle_has_path_to_zero'] == '1' else 'no'} | {'yes' if m[18]['edge_leaves_zero'] == '1' else 'no'} | {m[18]['cycles_reached_from_zero']}, {m[146]['cycles_reached_from_zero']} | {''.join(str(v) for v in range(8) if (cod >> v) & 1)} | {k} | {max(map(int, k.split('-')))} |"
    check(row in doc, f'row of the table not in the document: {row}', 'table of the document')
    check((k == '0-1-1-1-1-1-1-2') == special(n) and (k == '0-0-0-1-0-0-1-1') == (pow2(n + 2) and n >= 6) and (special(n) or pow2(n + 2) or k == '0-0-0-0-0-0-0-1'), f'pattern n={n}', 'pattern')
# 8. one-parity classes on even rings
tot = sum(1 for n in range(4, 33, 2) for r in read_cls_mine(n).values() if r['kinks'] == 0)
tot_ok = all(r['r18'] and r['f18'] and r['r146'] and r['f146'] for n in range(4, 33, 2) for r in read_cls_mine(n).values() if r['kinks'] == 0)
check(tot == 153 and tot_ok, f'one-parity classes on even rings 4..32: {tot}', 'numbers of the document')
# 8b. Proposition 11 on the class lists of this folder: at n = 2^k - 2 the classes without kinks are the classes reached from {0}
for n in (6, 14, 30):
    cm = read_cls_mine(n)
    check(all((r['kinks'] == 0) == bool(r['f18']) == bool(r['f146']) for r in cm.values()), f'Proposition 11 on the class list n={n}', 'necklace.c: Proposition 11 at n = 6, 14, 30')
    print(f'n={n}: classes {len(cm)}, classes without kinks {sum(1 for r in cm.values() if r["kinks"] == 0)}, all of them and no others reached from zero under both rules: {int(all((r["kinks"] == 0) == bool(r["f18"]) == bool(r["f146"]) for r in cm.values()))}')
# 8c. construct.py: no failure, and its numbers of cycles with kinks against out/kinkpath.txt of the author and the class lists
def read_construct(fn):
    rows = {}; last = None
    for line in open(os.path.join(here, 'out', fn)):
        if line.startswith('rule='):
            f = dict(p.split('=') for p in line.split()); rows[(int(f['rule']), int(f['n']))] = {k: int(v) for k, v in f.items()}
        last = line.strip()
    return rows, last
c1, last1 = read_construct('construct.txt'); c2, last2 = read_construct('construct_classes.txt')
check(last1 == 'failures: 0' and last2 == 'failures: 0', 'construct.py reports failures', 'construct.py')
kp = {}
for line in open(os.path.join(A, 'out', 'kinkpath.txt')):
    f = line.split()
    if len(f) == 5: kp[(int(f[0]), int(f[1]))] = (int(f[2]), int(f[3]))
for key, r in sorted(c1.items()):
    check(kp.get(key) == (r['cycles_with_kinks'], r['cycles_with_kinks']) and r['reached_fewer_kinks'] == r['states_started_from'], f'construct.txt {key}', 'construct.py')
for (rule, n), r in sorted(c2.items()):
    nkc = sum(1 for t in read_cls_mine(n).values() if t['kinks'] > 0)
    check(r['classes_with_kinks'] == nkc and r['reached_fewer_kinks'] == nkc, f'construct_classes.txt {rule} {n}', 'construct.py')
print('construct.py: every state of every cycle with kinks, n =', min(n for _, n in c1), '..', max(n for _, n in c1), ', states started from:', sum(r['states_started_from'] for r in c1.values()), ', most flips used:', max(r['most_flips_used'] for r in c1.values()),
      '; one state per class with kinks, n =', min(n for _, n in c2), '..', max(n for _, n in c2), ', classes:', sum(r['classes_with_kinks'] for (rule, n), r in c2.items() if rule == 18), ', most flips used:', max(r['most_flips_used'] for r in c2.values()))
# 9. cyclic words without 111
def no111(n):
    pairs = [(a, b) for a in (0, 1) for b in (0, 1)]
    T = [[int(p[1] == q[0] and not (p[0] and p[1] and q[1])) for q in pairs] for p in pairs]
    P = [[int(i == j) for j in range(4)] for i in range(4)]
    for _ in range(n): P = [[sum(P[i][k] * T[k][j] for k in range(4)) for j in range(4)] for i in range(4)]
    return sum(P[i][i] for i in range(4))
check(no111(64) == 86609270976450563 and no111(63) == 47088509027166911 and no111(32) == 294294531, 'cyclic words without 111', 'numbers of the document')
for n in sorted(nk): check(no111(n) == int(nk[n]['states_without_111']), f'words without 111 n={n}', 'numbers of the document')
# the four ring sizes named by the coordinator
print('n = 7, 8, 15, 16 (the ring sizes at which the author used shared scratch files), outputs of this folder:')
for n in (7, 8, 15, 16):
    for rule in (18, 146):
        m = nk[n][rule]; g = g1[(rule, n)]; d = dr[(rule, n)]
        print(f"  n={n} rule={rule}: cycles {g['cycles']}, periodic states {g['periodic_states']}, classes {g['classes']}, edges of G1 {g['edges']} (direct.c: {d['g1_edges']}), class edges {m['class_edges']}, Z {g['Z']}, k {d['k']}")
        check(g['edges'] == d['g1_edges'] and g['cycles'] == d['cycles'], f'g1.c against direct.c n={n} rule={rule}', 'g1.c against direct.c at n = 7, 8, 15, 16')
print('checks made, by kind:')
for k in sorted(done): print(f'  {k}: {done[k]}')
print('ring sizes with necklace.c:', min(nk), '..', max(nk), '; with g1.c:', min(n for _, n in g1), '..', max(n for _, n in g1), '; with direct.c:', min(n for _, n in dr), '..', max(n for _, n in dr))
print('disagreements:', bad)
sys.exit(1 if bad else 0)
