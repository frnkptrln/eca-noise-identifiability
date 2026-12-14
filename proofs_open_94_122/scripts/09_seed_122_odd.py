"""Rule 122 on odd rings: the orbit of a single one (Lemma S and Proposition S of PROOF_122.md). One process.

Usage: python 09_seed_122_odd.py [NMAX]      (default 601; all odd n = 3..NMAX, and n = 2^k - 1 up to 8191)
Writes out/09_seed_122_odd.json.

For odd n, t0 = (n-1)/2, p = t0, B_s(i) = binomial(s, i) mod 2:
 S1  for 0 <= t <= t0: F^t(e_0) has ones exactly at the cells -t, -t+2, ..., t.
 S2  for 0 <= s <= t0: F^(t0+s)(e_0) carries B_s(i) on the cells p-s+2i and p-s+2i+1 (i = 0..s) and, on the remaining
     cells p-s-1-u (u = 0, ..., n-2s-3), a one iff u is odd.
 S3  F^(n-1)(e_0) = 1^n iff n = 2^k - 1 (the "if" direction is Proposition S; the "only if" direction follows from S2
     and the fact that row s of Pascal's triangle mod 2 is all ones iff s = 2^j - 1); and F^n(e_0) = 0 for n = 2^k - 1.
 S4  for n = 2^k - 1 <= 15 (all states): no G1 edge leaves {0}: every e_j ends in 0 (same as S3 by rotation), checked
     with the full table.
"""
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 601


def step(s, n):
    """rule 122: f = 0 on 000, 010, 111."""
    mask = (1 << n) - 1
    l = ((s << 1) | (s >> (n - 1))) & mask      # bit i = x_(i-1)
    r = ((s >> 1) | (s << (n - 1))) & mask      # bit i = x_(i+1)
    zero = (~l & ~r) | (l & s & r)              # codes 000, 010 (l = r = 0) and 111
    return ~zero & mask


def step_slow(s, n):
    out = 0
    for i in range(n):
        code = 4 * ((s >> ((i - 1) % n)) & 1) + 2 * ((s >> i) & 1) + ((s >> ((i + 1) % n)) & 1)
        if (122 >> code) & 1:
            out |= 1 << i
    return out


def B(s, i):
    return 1 if 0 <= i <= s and (i & (s - i)) == 0 else 0


def check(n):
    t0 = (n - 1) // 2
    x = 1
    ok1 = ok2 = True
    for t in range(t0 + 1):
        want = 0
        for c in range(-t, t + 1, 2):
            want |= 1 << (c % n)
        ok1 &= x == want
        if t < t0:
            x = step(x, n)
    p = t0
    for s in range(t0 + 1):
        cells = {}
        for i in range(s + 1):
            for c in ((p - s + 2 * i) % n, (p - s + 2 * i + 1) % n):
                if c in cells and cells[c] != B(s, i):
                    ok2 = False
                cells[c] = B(s, i)
        for u in range(n - 2 * s - 2):
            c = (p - s - 1 - u) % n
            if c in cells:
                ok2 = False
            cells[c] = u % 2
        ok2 &= len(cells) == n
        want = sum(1 << c for c, v in cells.items() if v)
        ok2 &= x == want
        if s < t0:
            x = step(x, n)
    full = x == (1 << n) - 1
    is_m = (n + 1) & n == 0
    ok3 = full == is_m and (not is_m or step(x, n) == 0)
    return ok1, ok2, ok3, full


def main():
    t0 = time.perf_counter()
    for n in range(3, 12):
        for s in range(1 << n):
            assert step(s, n) == step_slow(s, n)
    ns = list(range(3, NMAX + 1, 2)) + [n for n in (1023, 2047, 4095, 8191) if n > NMAX]
    bad = {'S1': [], 'S2': [], 'S3': []}
    full_at = []
    for n in ns:
        o1, o2, o3, full = check(n)
        if not o1:
            bad['S1'].append(n)
        if not o2:
            bad['S2'].append(n)
        if not o3:
            bad['S3'].append(n)
        if full:
            full_at.append(n)
    # S4: brute force for n = 3, 7, 15
    s4 = {}
    for n in (3, 7, 15):
        ok = True
        for j in range(n):
            x = 1 << j
            seen = set()
            while x not in seen:
                seen.add(x)
                x = step(x, n)
            ok &= x == 0
        s4[n] = ok
    out = dict(script='09_seed_122_odd.py', odd_n_tested=len(ns), n_min=ns[0], n_max_consecutive=NMAX, extra=[n for n in ns if n > NMAX],
               violations=bad, n_with_F_pow_n_minus_1_equal_all_ones=full_at, S4_all_single_flips_of_zero_end_in_zero=s4,
               all_pass=not any(bad.values()) and all(s4.values()), wall_s=round(time.perf_counter() - t0, 1))
    with open(os.path.join(HERE, '..', 'out', '09_seed_122_odd.json'), 'w') as fh:
        json.dump(out, fh, indent=1)
    print(json.dumps(out))
    print('ALL PASS' if out['all_pass'] else 'SOME TEST FAILED')


if __name__ == '__main__':
    main()
