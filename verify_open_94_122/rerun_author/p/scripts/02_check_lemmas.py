"""Exhaustive tests of Lemmas 1 to 6 of PROOF_94_zero_8.md on small rings. One process.

Usage: python 02_check_lemmas.py [NMAX_ALL] [NMAX_ENTRY]   (defaults 18 and 20)
Writes out/02_check_lemmas.json. A test "passes" iff violations == 0.

L1  (odd runs)        every non-constant state of n = 3..NMAX_ALL: for every run of zeros of odd length L, and every
                      run of ones of odd length L >= 3, the state F^((L-1)/2) x has 101 centred at the middle cell
                      of the run.
L2  (flips of even-run states)  every non-constant state all of whose runs are even, every cell j, even
                      n = 4..NMAX_ALL+4: x + e_j has a run of zeros of odd length.
L3  (flips that remove every 101)  every state x and cell j of n = 4..NMAX_ALL: if x + e_j has no 101 then
                      Occ(x) is one of {}, {j}, {j-1}, {j+1}, {j-1, j+1}.
L4  (entry pairs)     n = 8..NMAX_ENTRY, all 2^n states: the set of pairs (y, j) with y periodic, y containing
                      101, and the orbit of y + e_j never containing 101 (computed by brute force) equals the set
                      stated in Lemma 4: empty unless n = 6k + 2, and then the 4n pairs (alpha, c), (beta, c),
                      (beta, c+1), (alpha, c-1), c in Z_n; and the states y + e_j of these pairs are the rotations
                      of Z and of Z' as stated.
L4w (the twelve words of Lemma 4)   for k = 1..200: the explicit words z and the stated witnesses (an odd run in z or
                      in F z; or all runs even), for n = 6k + 5 and n = 6k + 2.
L5  (doubled words)   even n = 4..NMAX_ALL+4, every v in {0,1}^h, p in {0, 1}: F(Delta_0(v)) = Delta_1(v') with
                      v'_k = v_k + v_(k+1); F(Delta_1(v)) = Delta_0(v'') with v''_(k+1) = v_k + v_(k+1); and the
                      orbit of Delta_p(v) ends in 0 iff v is invariant under the shift by 2^e (h = 2^e q, q odd).
L6  (the words Z, Z') k = 2..400: v1 = 1110(110)^(k-1) has exactly one cyclic 111, v2 = 0011(011)^(k-1) exactly one
                      cyclic 00, (1 + tau) v1 = v2, Z = rotation of Delta(v1), Z' = rotation of Delta(v2), F Z is a
                      rotation of Z'; and for n = 6k + 2 <= 4100: F^t Z = 0 for some t <= 4n iff n is a power of two,
                      and no 101 appears in the first 4n steps (direct iteration; "never 0" is NOT tested directly
                      for large n, the cycles are too long; for n <= NMAX_ENTRY it is covered by L4/L5).
L0  (flips of the zero state / of periodic states without 101)  n = 8..NMAX_ENTRY, brute force: for every periodic
                      state y without 101 (including 0) and every j, the orbit of y + e_j contains a 101.
"""
import json
import os
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import r94  # noqa: E402

NMAX_ALL = int(sys.argv[1]) if len(sys.argv) > 1 else 18
NMAX_ENTRY = int(sys.argv[2]) if len(sys.argv) > 2 else 20
res = {}


def report(name, stmt, rng, cases, viol, extra=None):
    res[name] = dict(statement=stmt, range=rng, cases=int(cases), violations=int(viol))
    if extra:
        res[name].update(extra)
    print(f'{name}: range {rng}: cases {cases}, violations {viol}' + (f'  {extra}' if extra else ''), flush=True)


# ---------------------------------------------------------------- L1
def test_L1():
    cases = viol = 0
    for n in range(3, NMAX_ALL + 1):
        full = (1 << n) - 1
        for x in range(1, full):
            for (a, L, sym) in r94.runs(x, n):
                if L % 2 == 0 or (sym == 1 and L < 3):
                    continue
                cases += 1
                y = x
                for _ in range((L - 1) // 2):
                    y = r94.step(y, n)
                mid = (a + (L - 1) // 2) % n
                if not (r94.occ_mask(y, n) >> mid) & 1:
                    viol += 1
    report('L1', 'odd run -> 101 at the middle after (L-1)/2 steps', f'n = 3..{NMAX_ALL}, all states', cases, viol)


# ---------------------------------------------------------------- L2
def even_run_states(n):
    """all non-constant states of the ring with all runs even: Delta_p(v), v non-constant."""
    h = n // 2
    out = set()
    for vi in range(1, (1 << h) - 1):
        v = r94.s2w(vi, h)
        for p in (0, 1):
            out.add(r94.w2s(r94.doubled(v, p)))
    return out


def test_L2():
    cases = viol = 0
    for n in range(4, NMAX_ALL + 5, 2):
        S = even_run_states(n)
        # cross-check of the parametrisation for small n
        if n <= 16:
            direct = {x for x in range(1, (1 << n) - 1) if all(L % 2 == 0 for (_, L, _) in r94.runs(x, n))}
            assert direct == S, n
        for x in S:
            for j in range(n):
                cases += 1
                z = x ^ (1 << j)
                if not any(sym == 0 and L % 2 == 1 for (_, L, sym) in r94.runs(z, n)):
                    viol += 1
    report('L2', 'flip of a non-constant even-run state has an odd run of zeros', f'even n = 4..{NMAX_ALL + 4}', cases, viol)


# ---------------------------------------------------------------- L3
def test_L3():
    cases = viol = 0
    for n in range(4, NMAX_ALL + 1):
        N = 1 << n
        x = np.arange(N, dtype=np.uint32)
        om = r94.occ_table(n)
        for j in range(n):
            ok = om[x ^ np.uint32(1 << j)] == 0
            cases += int(ok.sum())
            allowed = [0, 1 << j, 1 << ((j - 1) % n), 1 << ((j + 1) % n), (1 << ((j - 1) % n)) | (1 << ((j + 1) % n))]
            good = np.isin(om[ok], np.array(allowed, dtype=np.uint32))
            viol += int((~good).sum())
    report('L3', 'x + e_j without 101 => Occ(x) in {}, {j}, {j-1}, {j+1}, {j-1,j+1}', f'n = 4..{NMAX_ALL}, all (x, j)', cases, viol)


# ---------------------------------------------------------------- L4 and L0 (brute force)
def predicted_entry(n):
    """dict (y, j) -> z for the pairs of Lemma 4."""
    out = {}
    if n % 6 != 2:
        return out
    ya = r94.w2s(r94.y_single(n, 'a'))
    yb = r94.w2s(r94.y_single(n, 'b'))
    for c in range(n):
        A = r94.rot(ya, c, n)
        B = r94.rot(yb, c, n)
        for (y, j) in ((A, c), (B, c), (B, (c + 1) % n), (A, (c - 1) % n)):
            out[(y, j)] = y ^ (1 << j)
    return out


def test_L4_L0():
    cases4 = viol4 = cases0 = viol0 = 0
    detail = {}
    for n in range(8, NMAX_ENTRY + 1):
        F, G, per = r94.analyse(n)
        om = r94.occ_table(n)
        # never101[x] = the limit state has no 101  <=>  no state of the orbit has a 101 (101 is never destroyed)
        never101 = om[G] == 0
        ps = np.nonzero(per)[0].astype(np.uint32)
        has = om[ps] != 0
        found = set()
        for j in range(n):
            z = ps ^ np.uint32(1 << j)
            nv = never101[z]
            sel = has & nv
            for y in ps[sel]:
                found.add((int(y), j))
            # L0: periodic states without 101: every flip leads to a 101
            cases0 += int((~has).sum())
            viol0 += int(((~has) & nv).sum())
        pred = predicted_entry(n)
        cases4 += 1
        bad = found != set(pred)
        if n % 6 == 2:
            k = (n - 2) // 6
            Z = r94.w2s('1' * 6 + '00' + '111100' * (k - 1))
            Zp = r94.w2s('0000' + '1111' + '001111' * (k - 1))
            rz = {r94.rot(Z, i, n) for i in range(n)}
            rzp = {r94.rot(Zp, i, n) for i in range(n)}
            zs = {y ^ (1 << j) for (y, j) in found}
            bad |= zs != (rz | rzp)
            bad |= {r94.step(s, n) for s in rz} != rzp
        viol4 += int(bad)
        detail[n] = dict(periodic_states=int(per.sum()), periodic_without_101=int((~has).sum()),
                         entry_pairs_found=len(found), entry_pairs_predicted=len(pred))
        print('  n', n, detail[n], 'mismatch' if bad else 'ok', flush=True)
        del F, G, per, om, never101
    report('L4', 'entry pairs (y periodic with 101, orbit of y + e_j never shows 101) = the list of Lemma 4',
           f'n = 8..{NMAX_ENTRY}, brute force over all states', cases4, viol4, dict(per_n=detail))
    report('L0', 'every flip of a periodic state without 101 leads to a 101',
           f'n = 8..{NMAX_ENTRY}, brute force', cases0, viol0)


# ---------------------------------------------------------------- L4w
def has_odd_run(s, n):
    return any((sym == 0 and L % 2 == 1) or (sym == 1 and L % 2 == 1 and L >= 3) for (_, L, sym) in r94.runs(s, n))


def test_L4w():
    cases = viol = 0
    for k in range(1, 201):
        # n = 6k + 5: all six pairs fail
        n = 6 * k + 5
        ya, yb = r94.y_single(n, 'a'), r94.y_single(n, 'b')
        assert ya == '0' + '111100' * k + '1111' and yb == '0' + '100111' * k + '1001'
        for (name, y, j, word, where) in (
                ('a,c', ya, 0, '1' + '111100' * k + '1111', 0),
                ('b,c', yb, 0, '1' + '100111' * k + '1001', 0),
                ('a,c+1', ya, 1, '00' + '11100' + '111100' * (k - 1) + '1111', 0),
                ('b,c+1', yb, 1, '00' + '001111' * k + '001', 1),
                ('a,c-1', ya, n - 1, '0' + '111100' * k + '1110', 0),
                ('b,c-1', yb, n - 1, '0' + '100111' * k + '1000', 1)):
            cases += 1
            Y = r94.w2s(y)
            z = Y ^ (1 << j)
            ok = r94.occ(Y, n) == [0] and r94.step(r94.step(Y, n), n) == Y and r94.s2w(z, n) == word
            ok &= r94.occ_mask(z, n) == 0
            zz = r94.step(z, n) if where == 1 else z
            if where == 1:
                ok &= not has_odd_run(z, n)          # the witness is in F z, not in z
                ok &= any(sym == 1 and L == 5 for (_, L, sym) in r94.runs(zz, n))
            ok &= has_odd_run(zz, n)
            ok &= r94.fate_bounded(z, n, 4 * n)[0] == 'frozen'
            viol += int(not ok)
        # n = 6k + 2
        n = 6 * k + 2
        ya, yb = r94.y_single(n, 'a'), r94.y_single(n, 'b')
        assert ya == '0' + '111100' * k + '1' and yb == '0' + '100111' * k + '1'
        for (name, y, j, word, entry) in (
                ('a,c', ya, 0, '1' + '111100' * k + '1', True),
                ('b,c', yb, 0, '1' + '100111' * k + '1', True),
                ('b,c+1', yb, 1, '0000' + '1111' + '001111' * (k - 1), True),
                ('a,c-1', ya, n - 1, '0' + '111100' * k + '0', True),
                ('a,c+1', ya, 1, '00' + '11100' + '111100' * (k - 1) + '1', False),
                ('b,c-1', yb, n - 1, '0' + '100111' * k + '0', False)):
            cases += 1
            Y = r94.w2s(y)
            z = Y ^ (1 << j)
            ok = r94.occ(Y, n) == [0] and r94.step(r94.step(Y, n), n) == Y and r94.s2w(z, n) == word
            ok &= r94.occ_mask(z, n) == 0
            if entry:
                ok &= all(L % 2 == 0 for (_, L, _) in r94.runs(z, n))
                ok &= r94.fate_bounded(z, n, 4 * n)[0] in ('zero', 'open')
            else:
                ok &= any(sym == 1 and L == 3 for (_, L, sym) in r94.runs(z, n))
                ok &= r94.fate_bounded(z, n, 4 * n)[0] == 'frozen'
            viol += int(not ok)
    report('L4w', 'the twelve explicit words of Lemma 4 and their witnesses', 'k = 1..200 (n = 6k+5 and n = 6k+2)', cases, viol)


# ---------------------------------------------------------------- L5
def test_L5():
    cases = viol = 0
    for n in range(4, NMAX_ALL + 5, 2):
        h = n // 2
        e = (h & -h).bit_length() - 1
        sh = 1 << e
        for vi in range(1 << h):
            v = r94.s2w(vi, h)
            v1 = ''.join(str(int(v[k]) ^ int(v[(k + 1) % h])) for k in range(h))
            v2 = v1[-1] + v1[:-1]                      # v''_(k+1) = v_k + v_(k+1)
            cases += 1
            ok = r94.step(r94.w2s(r94.doubled(v, 0)), n) == r94.w2s(r94.doubled(v1, 1))
            ok &= r94.step(r94.w2s(r94.doubled(v, 1)), n) == r94.w2s(r94.doubled(v2, 0))
            inv = all(v[k] == v[(k + sh) % h] for k in range(h))
            for p in (0, 1):
                ok &= (r94.fate(r94.w2s(r94.doubled(v, p)), n)[0] == 'zero') == inv
            viol += int(not ok)
    report('L5', 'F on doubled words; orbit ends in 0 iff v is invariant under the shift by 2^e',
           f'even n = 4..{NMAX_ALL + 4}, all v, p = 0, 1', cases, viol)


# ---------------------------------------------------------------- L6
def test_L6():
    cases = viol = 0
    ends_zero = []
    for k in range(2, 684):
        n = 6 * k + 2
        h = n // 2
        v1 = '1110' + '110' * (k - 1)
        v2 = '0011' + '011' * (k - 1)
        ok = True
        if k <= 400:
            ok &= sum(1 for i in range(h) if v1[i] == v1[(i + 1) % h] == v1[(i + 2) % h] == '1') == 1
            ok &= sum(1 for i in range(h) if v2[i] == v2[(i + 1) % h] == '0') == 1
            ok &= ''.join(str(int(v1[i]) ^ int(v1[(i + 1) % h])) for i in range(h)) == v2
        Z = r94.w2s('1' * 6 + '00' + '111100' * (k - 1))
        Zp = r94.w2s('0000' + '1111' + '001111' * (k - 1))
        ok &= Z in (r94.rot(r94.w2s(r94.doubled(v1, 0)), i, n) for i in range(2))
        ok &= Zp in (r94.rot(r94.w2s(r94.doubled(v2, 0)), i, n) for i in range(2))
        if k <= 400:
            FZ = r94.step(Z, n)
            ok &= any(r94.rot(Zp, i, n) == FZ for i in range(n))
        f = r94.fate_bounded(Z, n, 4 * n)
        is_pow2 = n & (n - 1) == 0
        ok &= (f[0] == 'zero') == is_pow2 and f[0] != 'frozen'
        if f[0] == 'zero':
            ends_zero.append((n, f[1]))
        cases += 1
        viol += int(not ok)
    report('L6', 'v1, v2, Z, Z\' and: F^t Z = 0 for some t <= 4n iff n = 6k+2 is a power of two; no 101 within 4n steps',
           'k = 2..683 (n = 14..4100); identities for k <= 400', cases, viol,
           dict(n_where_Z_ends_in_zero_and_steps=ends_zero))


def main():
    t0 = time.perf_counter()
    test_L4w()
    test_L6()
    test_L1()
    test_L2()
    test_L3()
    test_L5()
    test_L4_L0()
    res['_all_pass'] = all(v['violations'] == 0 for k, v in res.items() if not k.startswith('_'))
    res['_wall_s'] = round(time.perf_counter() - t0, 1)
    res['_args'] = dict(NMAX_ALL=NMAX_ALL, NMAX_ENTRY=NMAX_ENTRY)
    with open(os.path.join(HERE, '..', 'out', '02_check_lemmas.json'), 'w') as fh:
        json.dump(res, fh, indent=1)
    print('ALL PASS' if res['_all_pass'] else 'SOME TEST FAILED', res['_wall_s'], 's')


if __name__ == '__main__':
    main()
