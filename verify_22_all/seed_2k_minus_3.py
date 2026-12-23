#!/usr/bin/env python3
"""seed_2k_minus_3.py -- verification session.  The remark of Section 9.2 on n = 2^k - 3: the state of the seed orbit
at time 2^(k-1), and the first zero state within 2^k + 40 steps, k = 3..12."""
def mk(n):
    M = (1 << n) - 1
    def F(x):
        a = ((x << 1) | (x >> (n - 1))) & M; c = ((x >> 1) | (x << (n - 1))) & M
        return (a ^ x ^ c) & ~(a & x & c) & M
    return F
for k in range(3, 13):
    n = 2 ** k - 3; F = mk(n); x = 1; T = 2 ** (k - 1); state_T = None; ret = None
    for t in range(1, 2 ** k + 40):
        x = F(x)
        if t == T: state_T = x
        if x == 0: ret = t; break
    cells = sorted(i for i in range(n) if (state_T >> i) & 1)
    cen = sorted(((i + n // 2) % n) - n // 2 for i in cells)
    four = len(cells) == 4 and any(all(((c0 + d) % n) in cells for d in range(4)) for c0 in cells)
    print(f"k={k} n={n}: ones at time 2^(k-1)={T}: {len(cells)} cells {cen if len(cen)<=8 else '...'}; four adjacent ones: {four}; first zero state within 2^k+40 steps: {ret} (2^k+14 = {2**k+14})")
