#!/usr/bin/env python3
"""cor10a.py -- Corollary 10(a) of PROOF_18_146.md on all states of the rings of 3, 7 and 15 cells, both rules:
the orbit of every state with exactly one kink reaches 0; every periodic state other than 0 and 1 has at least three kinks."""
import sys
def bstep(rule, n, x):
    m = (1 << n) - 1
    L = ((x << 1) | (x >> (n - 1))) & m; R = ((x >> 1) | (x << (n - 1))) & m
    y = (~x) & (L ^ R) & m
    if rule == 146: y |= x & L & R
    return y
def kappa(n, x):
    p = [i for i in range(n) if (x >> i) & 1]
    return sum(1 for i in range(len(p)) if ((p[(i + 1) % len(p)] - p[i] - 1) % n) % 2 == 0)
bad = 0
for n in (3, 7, 15):
    for rule in (18, 146):
        one = 0; longest = 0; S = 1 << n
        # periodic states: iterate the image set
        s = set(range(S))
        while True:
            t = {bstep(rule, n, x) for x in s}
            if t == s: break
            s = t
        minkap = min([kappa(n, x) for x in s if x not in (0, S - 1)], default=None)
        for x in range(1, S):
            if kappa(n, x) == 1:
                one += 1; y = x; t = 0
                while y and t <= S: y = bstep(rule, n, y); t += 1
                longest = max(longest, t)
                if y: bad += 1
        if minkap is not None and minkap < 3: bad += 1
        print(f'n={n} rule={rule} states_with_one_kink={one} all_reach_zero={int(bad == 0)} longest_orbit_to_zero={longest} periodic_states={len(s)} least_number_of_kinks_on_cycles_other_than_0_and_1={minkap}')
print('failures:', bad)
sys.exit(1 if bad else 0)
