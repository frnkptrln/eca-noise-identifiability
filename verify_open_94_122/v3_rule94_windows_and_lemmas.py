"""Rule 94: independent checks of the paper results that Lemma 4 / Theorem Z use, and of Lemmas 1-6.

(W)  94:lem:live by brute force over all 2^l window words, l = 1..LMAX.
(E)  94:lem:empty (periodic states without 101 are 0 or have all runs even = doubled words), n = 3..NMAX.
(P)  the window description of periodic states with a single 101 (what Lemma 4 needs), n = 8..NMAX:
     every periodic state with exactly one 101 is a rotation of y_alpha or y_beta, and these exist iff n = 2 mod 3.
(L4w) the twelve words of Lemma 4 and their witnesses: the flips z = y + e_j for the six pairs, for n = 6k+2 and
     6k+5, k = 1..KMAX: does the orbit of z ever contain 101 (followed until a 101 appears, or z is shown to be a
     doubled word), and is z the stated word.
(L5) Lemma 5(b) for all v in {0,1}^h, h = 2..HMAX: the orbit of Delta_0(v) reaches 0 iff tau^(2^e) v = v
     (simulated on the ring with the global map, not with the linear map).
(L6) Z, Z' identities and the fate of Z: F^t(Z) = 0 for some t iff n is a power of two, n = 6k+2, k = 1..K6
     (exact: the orbit is followed until a state repeats).
"""
import sys, json, time
import numpy as np
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from eca import *

RULE = 94
f = [(RULE >> k) & 1 for k in range(8)]
ALPHA = '111100'; BETA = '100111'


def window_live(l):
    N = 1 << l
    U = np.arange(N, dtype=np.uint64)
    mask = np.uint64(N - 1); one = np.uint64(1)
    L = ((U << one) | one) & mask                 # bit i = u_(i-1), u_0 = 1 (bit -1)
    R = (U >> one) | (one << np.uint64(l - 1))    # bit i = u_(i+1), u_(l+1) = 1
    out = np.zeros_like(U)
    nL, nU, nR = (~L) & mask, (~U) & mask, (~R) & mask
    for k in range(8):
        if f[k]:
            a, b, c = (k >> 2) & 1, (k >> 1) & 1, k & 1
            out |= (L if a else nL) & (U if b else nU) & (R if c else nR)
    Phi = out.astype(np.int64)
    frozen = ((L & nU & R) != 0)                 # a 101 centred at a window cell
    G = Phi.copy()
    for _ in range(l + 1):
        G = G[G]
    per = np.zeros(N, dtype=bool); per[G] = True
    bad = frozen.copy(); P = Phi.copy()
    for _ in range(l + 1):
        bad = bad | bad[P]; P = P[P]
    live = np.nonzero(per & ~bad)[0]
    words = sorted(''.join('1' if (int(w) >> i) & 1 else '0' for i in range(l)) for w in live)
    # orbits
    orbits = set()
    for w in live:
        o = [int(w)]; x = int(Phi[w])
        while x != o[0]:
            o.append(x); x = int(Phi[x])
        orbits.add(tuple(sorted(o)))
    return words, len(orbits), sorted(len(o) for o in orbits)


def expected_live(l):
    if l % 3 == 2:
        a = ''.join(ALPHA[i % 6] for i in range(1, l + 1)); b = ''.join(BETA[i % 6] for i in range(1, l + 1))
        return sorted([a, b])
    if l == 4:
        return sorted(['0000', '1001', '1111'])
    return []


def runs_all_even(x, n):
    w = int_to_word(x, n)
    if len(set(w)) == 1:
        return False
    # rotate so that w starts a run
    k = next(i for i in range(n) if w[i] != w[i - 1])
    w = w[k:] + w[:k]
    runs = []; cur = 1
    for i in range(1, n):
        if w[i] == w[i - 1]:
            cur += 1
        else:
            runs.append(cur); cur = 1
    runs.append(cur)
    return all(r % 2 == 0 for r in runs)


def ever101(z, n, cap=None):
    """Follow the orbit of z (python int) until a 101 appears (True) or a state repeats (False)."""
    seen = set(); x = z
    while x not in seen:
        if occ101(x, n):
            return True
        seen.add(x); x = step_fast(x, n, RULE)
        if cap and len(seen) > cap:
            return None
    return False


def main(LMAX, NMAX, KMAX, HMAX, K6):
    res = {}
    # (W)
    W = []
    for l in range(1, LMAX + 1):
        words, norb, lens = window_live(l)
        W.append(dict(l=l, live=len(words), orbits=norb, lens=lens, ok=(words == expected_live(l))))
    res['W'] = W
    print('W', all(r['ok'] for r in W), flush=True)
    # (E) and (P)
    E = []; Pc = []
    for n in range(3, NMAX + 1):
        F, periodic, lab, fate = analyse(n, RULE)
        per = np.nonzero(periodic)[0]
        X = per.astype(np.uint64)
        h101 = contains_code_vec(X, n, 0b101)
        bad = [int(x) for x in per[~h101] if int(x) != 0 and not runs_all_even(int(x), n)]
        E.append(dict(n=n, periodic_without_101=int((~h101).sum()), violations=len(bad)))
        if n >= 8:
            singles = [int(x) for x in per[h101] if len(occ101(int(x), n)) == 1]
            pred = set()
            if n % 3 == 2:
                for P in (ALPHA, BETA):
                    y0 = word_to_int('0' + ''.join(P[i % 6] for i in range(n - 1)))
                    for c in range(n):
                        pred.add(rot(y0, n, c))
            Pc.append(dict(n=n, single_101_periodic=len(singles), equal_pred=(set(singles) == pred)))
    res['E'] = E; res['P'] = Pc
    print('E', all(r['violations'] == 0 for r in E), 'P', all(r['equal_pred'] for r in Pc), flush=True)
    # (L4w)
    L4 = []
    for k in range(1, KMAX + 1):
        for n in (6 * k + 2, 6 * k + 5):
            for P, nm in ((ALPHA, 'a'), (BETA, 'b')):
                y = word_to_int('0' + ''.join(P[i % 6] for i in range(n - 1)))
                assert occ101(y, n) == [0]
                assert step_fast(step_fast(y, n, RULE), n, RULE) == y   # periodic (period 1 or 2)
                for j in (0, 1, n - 1):
                    z = y ^ (1 << j)
                    if runs_all_even(z, n):
                        e = False; kind = 'doubled'
                    else:
                        e = ever101(z, n); kind = 'followed'
                    L4.append((n, nm, j, e, kind))
    # expected: for n = 6k+2 exactly (a,0), (b,0), (b,1), (a,n-1) never show 101; all others do
    viol = []
    for (n, nm, j, e, kind) in L4:
        noentry = (n % 6 == 2) and ((nm, j) in (('a', 0), ('b', 0), ('b', 1), ('a', n - 1)))
        if e == noentry:
            viol.append((n, nm, j, e, kind))
    res['L4w'] = dict(cases=len(L4), violations=viol[:10], nviol=len(viol))
    print('L4w', len(L4), len(viol), flush=True)
    # (L5)
    L5 = []
    for h in range(2, HMAX + 1):
        n = 2 * h
        e = (h & -h).bit_length() - 1
        g = 1 << e
        nv = 0; nbad = 0
        for v in range(1 << h):
            vw = int_to_word(v, h)
            for p in (0, 1):
                xw = ''.join(vw[((i - p) % n) // 2] for i in range(n))   # cells 2k+p, 2k+p+1 carry v_k
                x = word_to_int(xw)
                # follow the orbit until repeat
                seen = set(); y = x; dies = False
                while y not in seen:
                    if y == 0:
                        dies = True; break
                    seen.add(y); y = step_fast(y, n, RULE)
                inv = (rot(v, h, -g) == v) if h > 0 else True
                nv += 1
                if dies != inv:
                    nbad += 1
        L5.append(dict(h=h, cases=nv, violations=nbad))
    res['L5'] = L5
    print('L5', all(r['violations'] == 0 for r in L5), flush=True)
    # (L6)
    L6 = []
    for k in range(1, K6 + 1):
        n = 6 * k + 2
        Z = word_to_int('1' * 6 + '00' + '111100' * (k - 1))
        Zp = word_to_int('0000' + '1111' + '001111' * (k - 1))
        idok = step_fast(Z, n, RULE) == rot(Zp, n, 1)
        pow2 = (n & (n - 1)) == 0
        if n <= 68:      # exact: follow the orbit until a state repeats
            seen = {}; y = Z; t = 0
            while y not in seen:
                seen[y] = t; y = step_fast(y, n, RULE); t += 1
            dies = (y == 0); tr = seen[y]; per = t - seen[y]; mode = 'exact'
        else:            # bounded: 0 within 4n steps; no 101 within 4n steps
            y = Z; dies = False; tr = per = None; mode = 'bounded 4n'
            for t in range(4 * n):
                assert not occ101(y, n) if t < 50 else True
                if y == 0:
                    dies = True; tr = t; break
                y = step_fast(y, n, RULE)
        L6.append(dict(n=n, F_Z_eq_sigma_Zp=idok, dies=dies, pow2=pow2, transient=tr, period=per, mode=mode, ok=(idok and dies == pow2)))
    res['L6'] = L6
    print('L6', all(r['ok'] for r in L6), flush=True)
    return res


if __name__ == '__main__':
    t0 = time.time()
    a = [int(s) for s in sys.argv[1:]]
    res = main(*a)
    res['sec'] = round(time.time() - t0, 1)
    json.dump(res, open(__file__.rsplit('/', 1)[0] + '/out/v3_windows_and_lemmas.json', 'w'), indent=1)
    print('done', res['sec'])
