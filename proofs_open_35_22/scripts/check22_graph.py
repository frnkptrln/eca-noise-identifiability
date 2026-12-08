"""Rule 22: the one-flip graph, recomputed from Lemma lem:edge, n = 3..NMAX (default 22).

Usage: python3 check22_graph.py [NMAX=22]
Per n: number of cycles m; whether the orbit of the single flip e_0 returns to 0 (Lemma 22.1); the
closed classes of G1; whether every cycle has a directed path of G1 to {0} and the largest length of a
shortest such path (statement R(n) of PROOF_22.md); the codes on the closed class; k* as it follows
from Theorem A (only when the closed class is unique); comparison with data/ring_size/mechanisms.csv.
Memory: about 10 arrays of 2^n 32-bit integers (0.7 GB at n = 24).  Single process.
"""
import sys, os, csv, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np
from collections import deque
from eca import bits, closed_classes

RULE = 22
NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 22
ok_all = True


def F_table32(rule, n):
    N = 1 << n; full = N - 1
    x = np.arange(N, dtype=np.int64)
    left = ((x << 1) | (x >> (n - 1))) & full
    right = ((x >> 1) | (x << (n - 1))) & full
    out = np.zeros(N, dtype=np.int64)
    for c in range(8):
        if (rule >> c) & 1:
            a, b, cc = (c >> 2) & 1, (c >> 1) & 1, c & 1
            out |= (left if a else ~left) & (x if b else ~x) & (right if cc else ~right) & full
    return out.astype(np.int32)


def analyse(n):
    N = 1 << n
    F = F_table32(RULE, n)
    G = F.copy(); k = 1
    while k < N:
        G = G[G]; k *= 2
    per = np.zeros(N, dtype=bool); per[G] = True
    P = np.flatnonzero(per)                       # periodic states
    pos = np.full(N, -1, dtype=np.int32); pos[P] = np.arange(len(P), dtype=np.int32)
    J = pos[F[P]]                                 # F on periodic states, compact indices
    mn = P.copy()
    r = 1
    while r < 2 * len(P):                         # cycle minimum by pointer doubling
        mn = np.minimum(mn, mn[J]); J = J[J]; r *= 2
    lab = mn[pos[G]]                              # label of the cycle on which each orbit ends
    cyc = np.unique(mn)
    edges = {int(c): set() for c in cyc}
    src = mn
    for j in range(n):
        tgt = lab[P ^ (1 << j)]
        d = src != tgt
        if d.any():
            pairs = np.unique(np.stack([src[d], tgt[d]], axis=1), axis=0)
            for s, t in pairs.tolist():
                edges[s].add(t)
    # codes per cycle
    full = N - 1
    Pl = ((P << 1) | (P >> (n - 1))) & full; Pr = ((P >> 1) | (P << (n - 1))) & full
    cm = np.zeros(len(P), dtype=np.int64)
    for c in range(8):
        a, b, cc = (c >> 2) & 1, (c >> 1) & 1, c & 1
        m_ = (Pl if a else ~Pl) & (P if b else ~P) & (Pr if cc else ~Pr) & full
        cm |= (m_ != 0).astype(np.int64) << c
    codes = {int(c): 0 for c in cyc}
    order = np.argsort(mn, kind="stable")
    for c, v in zip(mn[order].tolist(), cm[order].tolist()):
        codes[c] |= v
    return edges, codes, int(lab[1]), len(P)


csvrows = {}
p = os.path.join(HERE, "..", "..", "data", "ring_size", "mechanisms.csv")
if os.path.exists(p):
    for r in csv.DictReader(open(p)):
        if r["rule"] == "22":
            csvrows[int(r["n"])] = r

print("n  m  periodic_states  seed_returns  closed_classes  |K|  all_reach_0  max_dist_to_0  codes_on_K  kstar_ge1  csv")
for n in range(3, NMAX + 1):
    t0 = time.time()
    E, codes, seedlab, nper = analyse(n)
    m = len(E)
    cc = closed_classes(E)
    rev = {c: set() for c in E}
    for c in E:
        for d in E[c]:
            rev[d].add(c)
    dist = {0: 0}; dq = deque([0])
    while dq:
        v = dq.popleft()
        for w in rev[v]:
            if w not in dist:
                dist[w] = dist[v] + 1; dq.append(w)
    reach = len(dist) == m
    K = set(cc[0]) if len(cc) == 1 else None
    cover = 0
    if K:
        for c in K:
            cover |= codes[c]
    cov = "".join(str(v) for v in range(8) if cover >> v & 1)
    seed_ret = seedlab == 0
    # consistency of the statements proved in PROOF_22.md
    good = (0 in E) and (len(E[0]) == 0) == seed_ret          # Lemma 22.1: {0} closed iff seed returns
    if reach:
        good &= len(cc) == 1 and 0 in K and (K == {0}) == seed_ret
    kst = None if K is None else (0 if cov == "01234567" else 1)
    note = ""
    if n in csvrows:
        r = csvrows[n]
        same = (int(r["cycles"]) == m and int(r["n_selected"]) == len(K) and r["selected_cover"] == cov
                and (int(r["kstar"]) >= 1) == (kst == 1) and int(r["gamma_min"]) == m - 1)
        good &= same
        note = "csv agrees" if same else "CSV DIFFERS"
    ok_all &= good
    print(f"{n:2d} {m:5d} {nper:8d}  {int(seed_ret)}  {len(cc)}  {len(K) if K else -1:5d}  {int(reach)}  "
          f"{max(dist.values())}  {cov:8s}  {kst}  {note}  [{time.time() - t0:.1f}s]  {'OK' if good else 'FAIL'}", flush=True)
print("ALL OK" if ok_all else "SOME CHECK FAILED")
