"""Rule 94: the basin of 0 by backward search (own code), and all single flips that enter it.

B = {x : the orbit of x reaches 0}.  Since 0 is a fixed point, B is the least set that contains 0 and is closed
under preimages; it is computed level by level (level t = states that reach 0 after exactly t steps, first
visit), with all cyclic preimages of a level enumerated bit by bit (vectorised; no use of any lemma).
Then every state z of B and every cell j give the candidate y = z + e_j; a pair (y, j) with y periodic and y != 0
is a G1 move into {0} (lem:edge).  Periodicity of y is tested by simulation: y is declared periodic if F^t y = y
for some 1 <= t <= TMAX.  A periodic y with period > TMAX would be missed (stated in the report).
Usage: python3 v2_rule94_basin_backward.py TMAX n1 n2 ...
"""
import sys, json, time
import numpy as np
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from eca import *

RULE = 94
f = [(RULE >> k) & 1 for k in range(8)]


def preimages(Y, n):
    """All x with F x = y, for every y in the uint64 array Y.  Returns array of x (may repeat)."""
    if len(Y) == 0:
        return np.zeros(0, dtype=np.uint64)
    one = np.uint64(1)
    rows_y = np.repeat(Y, 4)
    x0 = np.tile(np.array([0, 1, 0, 1], dtype=np.uint64), len(Y))
    x1 = np.tile(np.array([0, 0, 1, 1], dtype=np.uint64), len(Y))
    X = x0 | (x1 << one)
    ftab = np.array(f, dtype=np.uint64)
    for i in range(1, n - 1):
        a = (X >> np.uint64(i - 1)) & one
        b = (X >> np.uint64(i)) & one
        t = (rows_y >> np.uint64(i)) & one
        ok0 = ftab[(a * 4 + b * 2).astype(np.int64)] == t
        ok1 = ftab[(a * 4 + b * 2 + 1).astype(np.int64)] == t
        X0 = X[ok0]; Y0 = rows_y[ok0]
        X1 = X[ok1] | (one << np.uint64(i + 1)); Y1 = rows_y[ok1]
        X = np.concatenate([X0, X1]); rows_y = np.concatenate([Y0, Y1])
    # closing conditions at cells n-1 and 0
    def bit(Z, k):
        return (Z >> np.uint64(k % n)) & one
    c1 = ftab[(bit(X, n - 2) * 4 + bit(X, n - 1) * 2 + bit(X, 0)).astype(np.int64)] == bit(rows_y, n - 1)
    c2 = ftab[(bit(X, n - 1) * 4 + bit(X, 0) * 2 + bit(X, 1)).astype(np.int64)] == bit(rows_y, 0)
    return X[c1 & c2]


def basin(n):
    B = np.array([0], dtype=np.uint64)
    level = B
    levels = 0
    while len(level):
        P = np.unique(preimages(level, n))
        new = P[~np.isin(P, B)]
        if len(new) == 0:
            break
        levels += 1
        B = np.union1d(B, new)
        level = new
    return B, levels


def main(tmax, ns):
    for n in ns:
        t0 = time.time()
        B, levels = basin(n)
        # check closure: F(B) subset of B, and every element reaches 0 within (levels) steps
        FB = step_vec(B, n, RULE)
        assert np.isin(FB, B).all()
        Z = B.copy()
        for _ in range(levels + 1):
            Z = step_vec(Z, n, RULE)
        assert (Z == 0).all()
        bits = np.array([1 << j for j in range(n)], dtype=np.uint64)
        cand = (B[:, None] ^ bits[None, :]).ravel()
        jj = np.tile(np.arange(n), len(B))
        keep = ~np.isin(cand, B)          # y in B, y != 0, is not periodic (its orbit reaches the fixed point 0)
        cand = cand[keep]; jj = jj[keep]
        U, inv = np.unique(cand, return_inverse=True)
        cur = U.copy()
        isper = np.zeros(len(U), dtype=bool)
        for t in range(1, tmax + 1):
            cur = step_vec(cur, n, RULE)
            isper |= (cur == U)
        sel = isper[inv]
        pairs = sorted(set(zip(cand[sel].tolist(), jj[sel].tolist())))
        ys = sorted(set(y for y, _ in pairs))
        occs = sorted(set(len(occ101(y, n)) for y in ys))
        rec = dict(n=n, basin=int(len(B)), levels=levels, candidates=int(len(U)), tmax=tmax,
                   pairs=len(pairs), distinct_y=len(ys), occ101_counts=occs, sec=round(time.time() - t0, 1))
        # compare with Lemma 4 list
        from v1_rule94_bruteforce import lemma4_pairs
        if n >= 8:
            pow2 = (n & (n - 1)) == 0
            pred = lemma4_pairs(n) if (n % 6 == 2 and pow2) else set()
            rec['equal_ThZ_precise'] = set(pairs) == pred
        print(json.dumps(rec), flush=True)


if __name__ == '__main__':
    main(int(sys.argv[1]), [int(a) for a in sys.argv[2:]])
