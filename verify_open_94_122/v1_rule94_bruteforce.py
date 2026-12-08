"""Rule 94, brute force over all 2^n states (own code).

For each n: all cycles, G1 from all single flips of all periodic states, SCCs and closed classes,
whether {0} is in a closed class / in K, all pairs (y, j) (y periodic, y != 0) whose flip ends in 0,
all entry pairs (y periodic containing 101, no state of the orbit of y + e_j contains 101, computed
directly by following the orbit, not via the freezing lemma), the cycles without 101 in K, and the
comparison with Lemma 4 / Theorem Z / Theorem D of PROOF_94_zero_8.md.
Usage: python3 v1_rule94_bruteforce.py NMIN NMAX
"""
import sys, json, random, time
import numpy as np
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from eca import *

RULE = 94
ALPHA = '111100'
BETA = '100111'


def lemma4_pairs(n):
    """The 4n pairs of Lemma 4(ii) for n = 6k+2, else empty."""
    if n % 6 != 2:
        return set()
    out = set()
    for P, kind in ((ALPHA, 'a'), (BETA, 'b')):
        w = '0' + ''.join(P[i % 6] for i in range(n - 1))   # y_0 = 0, y_(1+i) = P(i)
        y0 = word_to_int(w)
        for c in range(n):
            y = rot(y0, n, c)          # rot by c: cell i -> cell i+c
            if kind == 'a':
                out.add((y, c % n)); out.add((y, (c - 1) % n))
            else:
                out.add((y, c % n)); out.add((y, (c + 1) % n))
    return out


def Zword(n):
    k = (n - 2) // 6
    return '1' * 6 + '00' + '111100' * (k - 1)


def main(nmin, nmax):
    # sanity of the vectorised map
    rnd = random.Random(1)
    for n in (5, 8, 13, 24, 32, 63):
        xs = [rnd.getrandbits(n) for _ in range(200)]
        v = step_vec(np.array(xs, dtype=np.uint64), n, RULE)
        assert all(int(v[i]) == step_int(xs[i], n, RULE) for i in range(len(xs)))
    results = []
    for n in range(nmin, nmax + 1):
        t0 = time.time()
        F, periodic, lab, fate = analyse(n, RULE)
        N = 1 << n
        has101 = contains_code_all(n, 0b101)
        ever = has101.copy(); P = F.copy()
        for _ in range(n + 1):
            ever = ever | ever[P]; P = P[P]
        del P
        per = np.nonzero(periodic)[0]
        cyc = sorted(set(lab[per].tolist()))
        edges = {c: set() for c in cyc}
        bits = [1 << j for j in range(n)]
        flips = per.astype(np.int64)[:, None] ^ np.array(bits, dtype=np.int64)[None, :]
        tgt = fate[flips]
        src = lab[per]
        zero_pairs = []
        entry_pairs = set()
        for a in range(len(per)):
            y = int(per[a]); s = int(src[a])
            for j in range(n):
                t = int(tgt[a, j])
                if t != s:
                    edges[s].add(t)
                if t == 0 and y != 0:
                    zero_pairs.append((y, j))
                if has101[y] and not ever[y ^ bits[j]]:
                    entry_pairs.add((y, j))
        sccs, closed = scc_closed_classes(cyc, edges)
        zero_in_closed = any(0 in c for c in closed)
        indeg0 = sum(1 for c in cyc if c != 0 and 0 in edges[c])
        cyc_no101 = [c for c in cyc if not has101[c]]
        # the frozen set is constant on cycles (paper); check directly that 101 is all-or-nothing on cycles
        per_has = has101[per]
        lab_per = lab[per]
        mixed = len(set(lab_per[per_has].tolist()) & set(lab_per[~per_has].tolist()))
        rec = dict(n=n, periodic=int(len(per)), cycles=len(cyc), closed=len(closed),
                   closed_sizes=sorted(len(c) for c in closed), zero_in_closed=bool(zero_in_closed),
                   indeg_zero=indeg0, zero_pairs=len(zero_pairs),
                   zero_pairs_distinct_y=len(set(y for y, _ in zero_pairs)),
                   entry_pairs=len(entry_pairs), cycles_mixed_101=mixed,
                   cycles_without_101=len(cyc_no101))
        L4 = lemma4_pairs(n)
        rec['entry_pairs_equal_lemma4'] = (entry_pairs == L4) if n >= 8 else None
        pow2 = (n & (n - 1)) == 0
        rec['ThZ_pred_edge'] = (n % 6 == 2 and pow2) if n >= 8 else None
        rec['ThZ_ok'] = (rec['ThZ_pred_edge'] == (indeg0 > 0)) if n >= 8 else None
        if n >= 8 and n % 6 == 2 and pow2:
            rec['zero_pairs_equal_lemma4'] = set(zero_pairs) == L4
        if n % 3 != 0:
            assert len(closed) == 1
            K = closed[0]
            rec['zero_in_K'] = 0 in K
            E_in_K = sorted(c for c in cyc_no101 if c in K)
            rec['E_in_K'] = len(E_in_K)
            rec['K_contains_all_101_cycles'] = all((c in K) for c in cyc if has101[c])
            if n >= 8:
                if n % 6 == 2:
                    z = word_to_int(Zword(n))
                    pred = sorted(set(int(fate[rot(z, n, s)]) for s in range(n)))
                else:
                    pred = []
                rec['ThD_pred'] = len(pred)
                rec['ThD_ok'] = (pred == E_in_K)
        else:
            rec['closed_are_crystal'] = all(len(c) == 1 and has101[next(iter(c))] for c in closed)
        rec['sec'] = round(time.time() - t0, 1)
        print(json.dumps(rec), flush=True)
        results.append(rec)
        del F, periodic, lab, fate, flips, tgt, ever, has101
    return results


if __name__ == '__main__':
    main(int(sys.argv[1]), int(sys.argv[2]))
