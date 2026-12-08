"""Exhaustive checks of Lemmas 1-7 of PROOF_35.md (rule 35) on all states of the ring, n = NMIN..NMAX.

Usage: python3 check35_lemmas.py [NMAX=18] [NPAIR=14]
  NMAX  : largest n for the vectorised checks (all 2^n states)
  NPAIR : largest n for the per-state check of the full run map of Lemma 1 (positions and lengths)
Every line of output ends in OK or FAIL; the last line is the overall verdict.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from eca import F_table, limit_labels, bits

RULE = 35
NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 18
NPAIR = int(sys.argv[2]) if len(sys.argv) > 2 else 14
ok_all = True


def report(n, name, cond, extra=""):
    global ok_all
    ok_all &= bool(cond)
    print(f"n={n:2d}  {name:58s} {extra:28s} {'OK' if cond else 'FAIL'}", flush=True)


def popcount(v):
    v = v.copy(); c = np.zeros(len(v), dtype=np.int64)
    while v.any():
        c += v & 1; v >>= 1
    return c


def runs(x, n):
    """List of (s_i, p_i, q_i): start of the i-th run of ones, its length, length of the following run of zeros."""
    b = [(x >> i) & 1 for i in range(n)]
    starts = [i for i in range(n) if b[i] == 1 and b[i - 1] == 0]
    out = []
    for s in starts:
        p = 0
        while b[(s + p) % n] == 1:
            p += 1
        q = 0
        while b[(s + p + q) % n] == 0:
            q += 1
        out.append((s, p, q))
    return out


for n in range(3, NMAX + 1):
    N = 1 << n; full = N - 1
    x = np.arange(N, dtype=np.int64)
    F = F_table(RULE, n)
    left = ((x << 1) | (x >> (n - 1))) & full     # bit i = x_{i-1}   (this is sigma x)
    right = ((x >> 1) | (x << (n - 1))) & full    # bit i = x_{i+1}   (this is sigma^{-1} x)
    nonconst = (x != 0) & (x != full)
    kappa = popcount(x & ~left & full)            # cells with x_i = 1, x_{i-1} = 0
    c101 = popcount(left & ~x & right & full)     # cells at which the code 101 is centred
    c0101 = popcount(((left << 1 | left >> (n - 1)) & full ^ full) & left & ~x & right & full)  # x_{i-2}x_{i-1}x_i x_{i+1} = 0101
    has11 = (x & left) != 0
    has000 = (~left & ~x & ~right & full) != 0
    S = nonconst & (c101 == 0)
    W = ~has11 & ~has000

    # the local map as stated in the proof
    report(n, "f = [b=0 and (a,c)!=(1,0)]", np.array_equal(F, ~x & ~(left & ~right) & full))
    # Lemma 1: number of runs
    report(n, "L1  kappa(Fx)=kappa(x), Fx non-constant (x non-const)",
           np.array_equal(kappa[F][nonconst], kappa[nonconst]) and nonconst[F][nonconst].all())
    report(n, "L1  F(0)=1, F(1)=0", F[0] == full and F[full] == 0)
    # Lemma 2
    report(n, "L2  F(S) in S and F^2 = sigma on S", S[F][S].all() and np.array_equal(F[F][S], left[S]), f"|S|={int(S.sum())}")
    # Lemma 3
    report(n, "L3  F = sigma^-1 on W", np.array_equal(F[W], right[W]), f"|W|={int(W.sum())}")
    crystal = S & W
    report(n, "L3  |S and W| = 3 if 3|n else 0", int(crystal.sum()) == (3 if n % 3 == 0 else 0))
    # Lemma 4
    report(n, "L4  c(Fx) = #0101(x) <= c(x) (x non-const)",
           np.array_equal(c101[F][nonconst], c0101[nonconst]) and (c101[F] <= c101)[nonconst].all())
    # Lemma 5
    per, lab = limit_labels(F)
    pred = S | W | (x == 0) | (x == full)
    report(n, "L5  periodic states = {0,1} u S u W", np.array_equal(per, pred), f"|Per|={int(per.sum())}")
    # Lemma 6
    report(n, "L6  S: 3 kappa <= n, '=' iff in W", (3 * kappa[S] <= n).all() and np.array_equal((3 * kappa == n)[S], W[S]))
    report(n, "L6  W: c = 3 kappa - n, 2 kappa <= n <= 3 kappa",
           np.array_equal(c101[W], 3 * kappa[W] - n) and (2 * kappa[W] <= n).all())
    report(n, "L6  periodic x contains 101 iff 3 kappa > n", np.array_equal((c101 > 0)[per], (3 * kappa > n)[per]))
    report(n, "L6  2 kappa <= n for all x", (2 * kappa <= n).all())
    # Lemma 7
    good = True
    for j in range(n):
        y = x ^ (1 << j)
        xl = (x >> ((j - 1) % n)) & 1; xc = (x >> j) & 1; xr = (x >> ((j + 1) % n)) & 1
        d = kappa[y] - kappa
        exp = np.where(xl != xr, 0, np.where(xl == xc, 1, -1))
        good &= np.array_equal(d, exp)
    report(n, "L7  kappa(x+e_j)-kappa(x) = 0 / +1 / -1 by neighbours", good)
    # Lemma 1, full run map
    if n <= NPAIR:
        good = True
        for xi in range(1, N - 1):
            r = runs(xi, n); k = len(r)
            exp = sorted(((s + p + (1 if q >= 2 else 0)) % n, max(q - 1, 1),
                          r[(i + 1) % k][1] + (1 if r[(i + 1) % k][2] >= 2 else 0)) for i, (s, p, q) in enumerate(r))
            if sorted(runs(int(F[xi]), n)) != exp:
                good = False; print("   counterexample", bits(xi, n)); break
        report(n, "L1  run map (S_i, P_i, Q_i) for every non-constant x", good)

print("ALL OK" if ok_all else "SOME CHECK FAILED")
