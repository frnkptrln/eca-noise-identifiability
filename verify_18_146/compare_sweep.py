#!/usr/bin/env python3
"""Compare out/direct.txt and out/direct_complements.txt (this folder, from the definitions) with data/fw_sweep.csv,
and test Theorem 2, Lemma 2, Proposition 11, Theorem 12, Corollary 13 and Corollary 3 on these rings."""
import csv, re, sys, os
here = os.path.dirname(os.path.abspath(__file__))
def parse(fn):
    recs = {}
    cur = None
    for line in open(os.path.join(here, 'out', fn)):
        t = line.split()
        if not t: continue
        if t[0] == 'rule':
            cur = {'rule': int(t[1]), 'n': int(t[3])}; recs[(cur['rule'], cur['n'])] = cur
        elif t[0] == 'k':
            cur['k'] = t[1]; cur['kstar'] = int(t[3])
        else:
            for a, b in zip(t[0::2], t[1::2]): cur[a] = int(b)
    return recs
sweep = {}
with open(os.path.join(here, '..', 'data', 'fw_sweep.csv')) as f:
    for r in csv.DictReader(f):
        sweep[(int(r['rule']), int(r['n']))] = r
def special(n): return (n & (n - 1)) == 0 or ((n + 1) & n) == 0
def pow2(n): return (n & (n - 1)) == 0
bad = 0
def check(c, msg):
    global bad
    if not c: bad += 1; print('FAIL', msg)
d = parse('direct.txt'); dc = parse('direct_complements.txt')
for (rule, n), r in sorted(list(d.items()) + list(dc.items()), key=lambda t: (t[0][1], t[0][0])):
    s = sweep.get((rule, n))
    if s is None: continue      # data/fw_sweep.csv holds one rule of every class of 88; rules 183 and 182 are not in it
    check(int(s['cycles']) == r['cycles'], f'{rule} {n} cycles')
    check(int(s['gamma_min']) == r['gamma_min'], f'{rule} {n} gamma_min')
    check(int(s['n_stable']) == r['selected'], f'{rule} {n} number of selected cycles')
    check(s['k_c'] == r['k'], f'{rule} {n} k vector {s["k_c"]} {r["k"]}')
    check(int(s['kstar']) == r['kstar'], f'{rule} {n} kstar')
for (rule, n), r in sorted(d.items(), key=lambda t: (t[0][1], t[0][0])):
    tag = f'{rule} {n}'
    # Theorem 2
    check(r['contains111_on_selected'] == 0, tag + ' Thm 2(a)')
    check(r['kstar'] >= 1, tag + ' Thm 2(a) k*>=1')
    if r['zero_selected_alone']: check(r['k'] == '0-1-1-1-1-1-1-2', tag + ' Thm 2(b)')
    else: check(max(int(t) for t in r['k'].split('-')) == 1 and r['k'].endswith('-1'), tag + ' Thm 2(c)')
    if not special(n): check(not r['zero_selected_alone'] and r['kstar'] == 1, tag + ' Thm 2(d)')
    else: check(r['out_edges_of_zero'] == 0 and r['zero_selected_alone'] and r['kstar'] == 2 and r['gamma_min'] == r['cycles'] - 1, tag + ' Thm 2(e)')
    check((r['out_edges_of_zero'] == 0) == special(n), tag + ' Lemma 5(c): out-edges of zero')
    # Theorem 12
    check(r['every_cycle_reaches_zero_in_G1'] == 1 and r['closed_classes'] == 1 and r['selected_equals_closed'] == 1 and r['gamma_min'] == r['cycles'] - 1, tag + ' Thm 12')
    check(r['lemma23_mismatches'] == 0, tag + ' Lemma 2.3')
    # Corollary 13
    if special(n): check(r['k'] == '0-1-1-1-1-1-1-2' and r['selected'] == 1, tag + ' Cor 13(a)')
    else: check(r['kstar'] == 1, tag + ' Cor 13(b)')
    if pow2(n + 2) and n >= 6:
        check(r['k'] == '0-0-0-1-0-0-1-1' and r['selected_all_on_one_parity'] == 1 and r['all_of_them_selected'] == 1, tag + ' Cor 13(c) / Prop 11')
    # Lemma 2
    if rule == 146:
        check(r['state_one_periodic'] == 1 and r['min_V_to_one'] >= 2 and r['V_zero_to_one'] >= 3, tag + ' Lemma 2(b)')
        check(r['gamma_one_minus_gamma_min'] >= 1, tag + ' Lemma 2(c)')
        check(r['exists_E_of_Lemma_2c'] == 1, tag + ' Lemma 2(c), the cycle E')
        if r['zero_selected_alone']: check(r['gamma_one_minus_gamma_min'] >= 2, tag + ' Lemma 2(c), second part')
    else: check(r['state_one_periodic'] == 0, tag + ' Lemma 1(d)')
    # the conjecture of the table: k_v = 0 for the seven other codes
    if n >= 5 and not special(n) and not pow2(n + 2): check(r['k'] == '0-0-0-0-0-0-0-1', tag + ' conjecture of the table')
# Corollary 3
comp = {183: 18, 182: 146}
for (rule, n), r in sorted(dc.items()):
    k = r['k'].split('-'); k0 = d[(comp[rule], n)]['k'].split('-')
    check(all(k[v] == k0[7 - v] for v in range(8)), f'{rule} {n} Cor 3')
    check(r['cycles'] == d[(comp[rule], n)]['cycles'] and r['gamma_min'] == d[(comp[rule], n)]['gamma_min'] and r['selected'] == d[(comp[rule], n)]['selected'], f'{rule} {n} Cor 3 cycles')
print('rings compared with data/fw_sweep.csv:', sum(1 for t in d if t in sweep), '(rules 18, 146: n =', min(n for _, n in d), '..', max(n for _, n in d), ')')
print('rules 183, 182 computed from the definitions and compared with rules 18, 146 (Corollary 3): n =', min(n for _, n in dc), '..', max(n for _, n in dc), '; rows in data/fw_sweep.csv for them:', sum(1 for t in dc if t in sweep))
print('gamma({1}) - gamma_min, rule 146:', ' '.join(f"n={n}:{r['gamma_one_minus_gamma_min']}" for (rule, n), r in sorted(d.items(), key=lambda t: t[0][1]) if rule == 146))
print('min_E V(E,{1}), rule 146:', ' '.join(f"n={n}:{r['min_V_to_one']}" for (rule, n), r in sorted(d.items(), key=lambda t: t[0][1]) if rule == 146))
print('k vectors, rule 18:', ' '.join(f"n={n}:{r['k']}" for (rule, n), r in sorted(d.items(), key=lambda t: t[0][1]) if rule == 18))
print('k vectors, rule 146:', ' '.join(f"n={n}:{r['k']}" for (rule, n), r in sorted(d.items(), key=lambda t: t[0][1]) if rule == 146))
print('selected cycles / cycles, rule 18:', ' '.join(f"n={n}:{r['selected']}/{r['cycles']}" for (rule, n), r in sorted(d.items(), key=lambda t: t[0][1]) if rule == 18))
print('selected cycles / cycles, rule 146:', ' '.join(f"n={n}:{r['selected']}/{r['cycles']}" for (rule, n), r in sorted(d.items(), key=lambda t: t[0][1]) if rule == 146))
print('failures:', bad)
sys.exit(1 if bad else 0)
