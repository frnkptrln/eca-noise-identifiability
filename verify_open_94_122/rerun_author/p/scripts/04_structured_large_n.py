"""Structured test of Lemma 4, Theorem Z and Theorem D for ring sizes beyond brute force. One process.

Usage: python 04_structured_large_n.py [NMAX] [extra n ...]   (default NMAX = 300, extra 512 1024 2048)
Writes out/04_structured_large_n.json.

Part A (periodic states with a 101). By Lemma 3 a pair (y, j) with y + e_j free of 101 has Occ(y) = {c} with c in
{j-1, j, j+1} or Occ(y) = {j-1, j+1}. The periodic states with these occurrence sets are enumerated with the
description of the periodic states (paper 94:prop:periodic; frozen set = the 3 resp. 5 cells, one window, live content);
each is checked directly (occurrence set as claimed, F^6 y = y). Then EVERY cell j of the ring is flipped (not only
the cells named in the proof) and z = y + e_j is classified:
   'frozen'  a 101 appears within 4n steps
   'zero'    0 is reached within 4n steps without a 101
   'doubled' no 101, and all runs of z are even (then z is a doubled word and never shows a 101, Lemma 5)
   'other'   none of these (would contradict Lemma 4)
The pairs that are not 'frozen' are compared with the list of Lemma 4, and 'zero' with Theorem Z.

Part B (periodic states without 101, even n). For every even n <= 48 with at most 2^16 periodic half words (others
are sampled: 20000 random half words): y = Delta_p(v), v in P_h, v != 0, P_h = span{e_i + e_(i+2^e)}; flips of the
cells 0 and 1 (all cells up to the rotation by two cells, which maps Delta_p(P_h) to itself); z = y + e_j must have
a run of zeros of odd length and a 101 within n steps. For a sample of 50 v per (n, p), y is checked to be periodic
by following its orbit.
"""
import json
import os
import random
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import r94  # noqa: E402

NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 300
EXTRA = [int(a) for a in sys.argv[2:]] if len(sys.argv) > 2 else [512, 1024, 2048]


def live_contents(w):
    if w >= 2 and w % 3 == 2:
        return [''.join(r94.alpha(i) for i in range(1, w + 1)), ''.join(r94.beta(i) for i in range(1, w + 1))]
    if w == 4:
        return ['0000', '1001', '1111']
    return []


def candidates(n):
    """periodic states y with Occ(y) = {0} or Occ(y) = {n-1, 1} (cell 0 first)."""
    out = []
    for u in live_contents(n - 3):                 # cells n-1, 0, 1 = 1 0 1; window = cells 2..n-2
        out.append(('single', '01' + u + '1'))
    if n >= 6:
        for u in live_contents(n - 5):             # cells n-2..2 = 1 0 1 0 1; window = cells 3..n-3
            out.append(('double', '101' + u + '10'))
    return out


def predicted_nonfrozen(n):
    """Lemma 4 for n >= 8, plus the known small case n = 7 is not treated here (n >= 8 only)."""
    if n % 6 != 2:
        return set()
    ya = r94.w2s(r94.y_single(n, 'a'))
    yb = r94.w2s(r94.y_single(n, 'b'))
    return {(ya, 0), (yb, 0), (yb, 1), (ya, n - 1)}


def part_A(n):
    found = {}
    ncand = 0
    for kind, word in candidates(n):
        assert len(word) == n
        y = r94.w2s(word)
        want = [0] if kind == 'single' else [1, n - 1]
        assert r94.occ(y, n) == want, (n, word)
        u = y
        for _ in range(6):
            u = r94.step(u, n)
        assert u == y, (n, word)
        ncand += 1
        for j in range(n):
            z = y ^ (1 << j)
            f = r94.fate_bounded(z, n, 4 * n)[0]
            if f == 'frozen':
                continue
            if f == 'zero':
                found[(y, j)] = 'zero'
            elif all(L % 2 == 0 for (_, L, _) in r94.runs(z, n)):
                found[(y, j)] = 'doubled'
            else:
                found[(y, j)] = 'other'
    pred = predicted_nonfrozen(n)
    is_pow2 = n & (n - 1) == 0
    ok = set(found) == pred and 'other' not in found.values()
    if pred:
        ok &= all((v == 'zero') == is_pow2 for v in found.values())
        # Lemma 5 applied to the found doubled words: ends in 0 iff the half word is invariant under the shift 2^e
    return dict(n=n, candidates=ncand, nonfrozen_pairs=len(found), predicted=len(pred),
                zero_pairs=sum(1 for v in found.values() if v == 'zero'),
                doubled_pairs=sum(1 for v in found.values() if v == 'doubled'), ok=bool(ok))


def part_B(n, rng):
    h = n // 2
    e = (h & -h).bit_length() - 1
    sh = 1 << e
    dim = h - sh
    if dim == 0:
        return dict(n=n, half_words=0, cases=0, violations=0, mode='none (n is a power of two)')
    basis = [(1 << i) | (1 << (i + sh)) for i in range(dim)]
    if dim <= 16:
        vs = []
        for c in range(1, 1 << dim):
            v = 0
            i = 0
            while c:
                if c & 1:
                    v ^= basis[i]
                c >>= 1
                i += 1
            vs.append(v)
        mode = 'all'
    else:
        vs = []
        for _ in range(20000):
            c = rng.getrandbits(dim) or 1
            v = 0
            i = 0
            while c:
                if c & 1:
                    v ^= basis[i]
                c >>= 1
                i += 1
            vs.append(v)
        mode = 'sample of 20000'
    cases = viol = 0
    for idx, vi in enumerate(vs):
        v = r94.s2w(vi, h)
        for p in (0, 1):
            y = r94.w2s(r94.doubled(v, p))
            if idx < 50 and n <= 48:
                assert r94.is_periodic(y, n), (n, v, p)
            for j in (0, 1):
                z = y ^ (1 << j)
                cases += 1
                ok = any(sym == 0 and L % 2 == 1 for (_, L, sym) in r94.runs(z, n))
                ok &= r94.fate_bounded(z, n, n)[0] == 'frozen'
                viol += int(not ok)
    return dict(n=n, half_words=len(vs), cases=cases, violations=viol, mode=mode)


def main():
    t0 = time.perf_counter()
    rng = random.Random(94)
    A = []
    for n in list(range(8, NMAX + 1)) + EXTRA:
        A.append(part_A(n))
    badA = [r['n'] for r in A if not r['ok']]
    zero_n = [r['n'] for r in A if r['zero_pairs']]
    doubled_n = [r['n'] for r in A if r['doubled_pairs']]
    print('Part A: n =', f'8..{NMAX} and {EXTRA}:', len(A), 'ring sizes; mismatches:', badA)
    print('  ring sizes with a pair (y, j) whose flip ends in 0:', zero_n)
    print('  ring sizes with pairs ending on doubled words (not 0):', doubled_n[:12], '...', len(doubled_n), 'sizes')
    B = []
    for n in range(8, 49, 2):
        B.append(part_B(n, rng))
        print('  Part B', B[-1], flush=True)
    for n in (56, 80, 96, 120, 200):
        B.append(part_B(n, rng))
        print('  Part B', B[-1], flush=True)
    badB = [r['n'] for r in B if r['violations']]
    out = dict(script='04_structured_large_n.py', part_A=A, part_A_mismatches=badA,
               n_with_edge_into_zero=zero_n, n_with_entry_into_doubled_words=doubled_n,
               part_B=B, part_B_violations=badB, all_ok=not badA and not badB,
               wall_s=round(time.perf_counter() - t0, 1))
    with open(os.path.join(HERE, '..', 'out', '04_structured_large_n.json'), 'w') as fh:
        json.dump(out, fh, indent=1)
    print('ALL OK' if out['all_ok'] else 'MISMATCH', out['wall_s'], 's')


if __name__ == '__main__':
    main()
