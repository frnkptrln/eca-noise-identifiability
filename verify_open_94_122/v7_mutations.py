"""Mutation checks: the comparisons of v1 must fail for deliberately wrong statements."""
import sys, json
sys.path.insert(0, __file__.rsplit('/', 1)[0])
import numpy as np
from eca import *
import v1_rule94_bruteforce as v1

out = {}
for n in (8, 14):
    F, periodic, lab, fate = analyse(n, 94)
    has101 = contains_code_all(n, 0b101)
    ever = has101.copy(); P = F.copy()
    for _ in range(n + 1):
        ever = ever | ever[P]; P = P[P]
    per = np.nonzero(periodic)[0]
    entry = set((int(y), j) for y in per if has101[y] for j in range(n) if not ever[int(y) ^ (1 << j)])
    good = v1.lemma4_pairs(n)
    # mutation 1: (beta, c-1) instead of (beta, c+1)
    bad1 = set(p for p in good)
    ybeta = word_to_int('0' + ''.join(v1.BETA[i % 6] for i in range(n - 1)))
    for c in range(n):
        y = rot(ybeta, n, c)
        bad1.discard((y, (c + 1) % n)); bad1.add((y, (c - 1) % n))
    out[n] = dict(entry_equals_lemma4=(entry == good), entry_equals_mutation=(entry == bad1))
# mutation 3: Lemma 5(b) with the shift 2^(e-1) (e >= 1) instead of 2^e must fail somewhere
fails = 0
for h in range(2, 9):
    n = 2 * h; e = (h & -h).bit_length() - 1; g = 1 << max(e - 1, 0)
    for v in range(1 << h):
        vw = int_to_word(v, h)
        x = word_to_int(''.join(vw[i // 2] for i in range(n)))
        seen = set(); y = x; dies = False
        while y not in seen:
            if y == 0:
                dies = True; break
            seen.add(y); y = step_fast(y, n, 94)
        if dies != (rot(v, h, -(g % h)) == v):
            fails += 1
out['lemma5_with_wrong_shift_violations'] = fails
print(json.dumps(out))
