"""Independent Python model of the Lean statements for rules 43 and 142 (paper, subsection sec:43).

Written from the paper's Setting section and the Lean definitions (TheoremA/Statement.lean), using no code from
the repository. A state is an int whose bit i is cell i (i = i.val). Usage: python3 model.py NMIN NMAX
Each check prints one line; a line starting with FAIL marks a disagreement with what the Lean statement asserts.
"""
import sys
from collections import deque
import numpy as np
import networkx as nx

INF = 10 ** 9


def table(N):
    return np.array([(N >> k) & 1 for k in range(8)], dtype=np.int64)  # index 4a+2b+c


def global_map(N, n):
    X = np.arange(1 << n, dtype=np.int64)
    bits = (X[:, None] >> np.arange(n)) & 1
    left = np.roll(bits, 1, axis=1)    # column i holds cell i-1
    right = np.roll(bits, -1, axis=1)  # column i holds cell i+1
    out = table(N)[4 * left + 2 * bits + right]
    return (out << np.arange(n)).sum(axis=1), bits


def rot(x, n):  # (sigma x)_i = x_{i-1}
    m = (1 << n) - 1
    return ((x << 1) | (x >> (n - 1))) & m


def cpl(x, n):
    return x ^ ((1 << n) - 1)


def cells(x, n):
    return [(x >> i) & 1 for i in range(n)]


def delta(x, n):
    c = cells(x, n)
    return [c[i] ^ c[(i + 1) % n] for i in range(n)]


def walls(x, n):
    return sum(delta(x, n))


def interior(x, n):
    c = cells(x, n)
    return [j for j in range(n) if c[j] == c[j - 1] == c[(j + 1) % n]]


def isolated(x, n):
    c = cells(x, n)
    return [j for j in range(n) if c[j] != c[j - 1] and c[j] != c[(j + 1) % n]]


def contains(x, n, v):
    c = cells(x, n)
    return any((c[i - 1], c[i], c[(i + 1) % n]) == v for i in range(n))


def xhat(n):
    return sum(1 << i for i in range(n) if i % 4 >= 2)


CODES = [((k >> 2) & 1, (k >> 1) & 1, k & 1) for k in range(8)]  # 000, 001, ..., 111


class System:
    def __init__(self, N, n):
        self.N, self.n = N, n
        self.F, _ = global_map(N, n)
        S = 1 << n
        y = np.arange(S, dtype=np.int64)
        for _ in range(S):
            y = self.F[y]
        per = sorted(set(int(v) for v in y))
        self.periodic = set(per)
        self.cyc_of = {}
        self.cycles = []
        for p in per:
            if p in self.cyc_of:
                continue
            orb, z = [], p
            while True:
                orb.append(z)
                z = int(self.F[z])
                if z == p:
                    break
            k = len(self.cycles)
            for z in orb:
                self.cyc_of[z] = k
            self.cycles.append(frozenset(orb))
        self.m = len(self.cycles)
        # the cycle on which the orbit of each state ends
        self.ends = np.empty(S, dtype=np.int64)
        for s in range(S):
            z = s
            while z not in self.periodic:
                z = int(self.F[z])
            self.ends[s] = self.cyc_of[z]

    def dist_from(self, A):
        """Least resistance of a path (list of length >= 1) from a state of A to each state."""
        n, S = self.n, 1 << self.n
        d = np.full(S, INF, dtype=np.int64)
        d[list(A)] = 0
        while True:
            g = np.full(S, INF, dtype=np.int64)
            np.minimum.at(g, self.F, d)          # g(z) = min_{F x = z} d(x)
            h = g.copy()
            idx = np.arange(S)
            for b in range(n):                   # Hamming distance transform
                h = np.minimum(h, h[idx ^ (1 << b)] + 1)
            nd = np.minimum(d, h)
            if np.array_equal(nd, d):
                return d
            d = nd

    def compute(self):
        m = self.m
        self.dist = [self.dist_from(C) for C in self.cycles]
        V = np.zeros((m, m), dtype=np.int64)
        for a in range(m):
            for b in range(m):
                V[a, b] = min(self.dist[a][list(self.cycles[b])])
        self.V = V
        G = nx.DiGraph()
        G.add_nodes_from(range(m))
        G.add_edges_from((a, b) for a in range(m) for b in range(m) if V[a, b] == 1)
        self.G1 = G
        off = [V[a, b] for a in range(m) for b in range(m) if a != b]
        assert not off or min(off) >= 1
        # gamma(C) >= m-1 for every C (m-1 edges of weight >= 1), with equality iff every cycle reaches C in G1
        reach_to = {c: nx.ancestors(G, c) | {c} for c in range(m)}
        self.sel = {c for c in range(m) if len(reach_to[c]) == m}
        assert self.sel, "no cycle with gamma = m-1: would need Edmonds"
        self.gmin = m - 1
        cond = nx.condensation(G)
        self.closed = [frozenset(cond.nodes[k]['members']) for k in cond.nodes if cond.out_degree(k) == 0]
        # k_v: selected cycles contribute R(C->D_v); others contribute >= 1 + R
        self.k = {}
        for v in CODES:
            Dv = [s for s in range(1 << self.n) if contains(s, self.n, v)]
            best = min(min(self.dist[c][Dv]) for c in self.sel)
            assert best <= 1, "k_v not determined by the cheap bound"
            self.k[v] = int(best)
        self.kstar = max(self.k.values())

    def wc(self, c):
        ws = {walls(x, self.n) for x in self.cycles[c]}
        assert len(ws) == 1
        return ws.pop()


def report(ok, msg):
    print(("ok   " if ok else "FAIL ") + msg)
    return ok


def check(N, n):
    s = System(N, n)
    s.compute()
    tag = f"rule {N:3d} n={n:2d} m={s.m:4d}"
    out = {"m": s.m, "gmin": s.gmin, "kstar": s.kstar, "k": [s.k[v] for v in CODES], "nsel": len(s.sel)}
    # Lemma_per_ab (a)
    ok = all((x in s.periodic) == (not isolated(x, n) or not interior(x, n)) for x in range(1 << n))
    report(ok, f"{tag} Lemma_per_ab(a): periodic iff no isolated or no interior cell")
    if n % 4 == 0:
        X = {xhat(n)}
        x = xhat(n)
        for _ in range(3):
            x = rot(x, n)
            X.add(x)
        X = frozenset(X)
        isX = X in s.cycles and len(X) == 4
        report(isX, f"{tag} Theorem_crystal(1): X is a cycle with 4 states")
        cX = s.cycles.index(X)
        report(all(s.ends[x ^ (1 << j)] == cX for x in X for j in range(n)),
               f"{tag} Theorem_crystal(1): every flip of a state of X ends on X")
        report(all(s.V[cX, c] >= 2 for c in range(s.m) if c != cX) and s.G1.out_degree(cX) == 0,
               f"{tag} Theorem_crystal(1): V(X,C')>=2, no G1 edge leaves X")
        # (2): a path of G1 with exactly |w-n/2|/2 edges, wall count moving by 2 towards n/2 per edge
        good = True
        for c in range(s.m):
            w = s.wc(c)
            k = abs(2 * w - n) // 4
            step = 2 if 2 * w < n else -2
            layer = {c}
            for i in range(k):
                layer = {b for a in layer for b in s.G1.successors(a) if s.wc(b) == s.wc(a) + step}
            if cX not in layer:
                good = False
        report(good, f"{tag} Theorem_crystal(2): monotone G1 path of |w-n/2|/2 edges from every cycle")
        report(s.closed == [frozenset({cX})], f"{tag} Theorem_crystal(3): {{X}} is the only closed class")
        report(s.sel == {cX} and s.gmin == s.m - 1, f"{tag} Corollary_div: Sel={{X}}, gmin=m-1")
        exp = [1, 0, 1, 0, 0, 1, 0, 1]  # 000 001 010 011 100 101 110 111
        report(out["k"] == exp and s.kstar == 1, f"{tag} Corollary_div: k_v={out['k']}, k*={s.kstar}")
        # Proposition_heal
        F = s.F
        good, nl, nr = True, 0, 0
        for x in X:
            c = cells(x, n)
            for j in range(n):
                left = c[j - 1] != c[j] == c[(j + 1) % n]
                right = c[j - 1] == c[j] != c[(j + 1) % n]
                if left == right:
                    good = False
                y, t = x ^ (1 << j), 0
                while True:
                    y, t = int(F[y]), t + 1
                    if y in X:
                        break
                tau = t
                if N == 43:
                    want = 1 if left else n // 2 - 1
                else:
                    want = n // 2 - 1 if left else 1
                nl += left
                nr += right
                good &= tau == want
        report(good and nl > 0 and nr > 0, f"{tag} Proposition_heal ({nl} left, {nr} right cases)")
    if n >= 5 and n % 4 != 0:
        wm = 2 * ((n - 1) // 4)
        wp = wm + 2
        lower = {c for c in range(s.m) if s.wc(c) == wm}
        upper = {c for c in range(s.m) if s.wc(c) == wp}
        K = lower | upper
        report(all(not isolated(x, n) and interior(x, n) for x in s.periodic if walls(x, n) == wm) and
               all(isolated(x, n) and not interior(x, n) for x in s.periodic if walls(x, n) == wp),
               f"{tag} Lemma_levels(a)")
        report(all(s.ends[x ^ (1 << j)] in K for c in K for x in s.cycles[c] for j in range(n)),
               f"{tag} Lemma_levels(b)")
        report(all(any(b in upper for b in s.G1.successors(a)) for a in lower) and
               all(any(b in lower for b in s.G1.successors(a)) for a in upper),
               f"{tag} Lemma_levels(c) (lower {len(lower)}, upper {len(upper)} cycles)")
        report(s.closed == [frozenset(K)], f"{tag} Theorem_levels: K is the only closed class (|K|={len(K)})")
        report(s.sel == K and s.gmin == s.m - 1, f"{tag} Corollary_ndiv: Sel=K, gmin=m-1")
        report(all(any(contains(x, n, v) for c in K for x in s.cycles[c]) for v in CODES)
               and out["k"] == [0] * 8 and s.kstar == 0, f"{tag} Corollary_ndiv: all codes in K, k_v=0, k*=0")
        # Lemma_Z, Lean form: every state without isolated cell and with w_- walls
        anc = {c: nx.descendants(s.G1, c) | {c} for c in lower}
        ys = [y for y in range(1 << n) if not isolated(y, n) and walls(y, n) == wm]
        report(ys and all(s.cyc_of[cpl(y, n)] in anc[s.cyc_of[y]] and s.cyc_of[y] in anc[s.cyc_of[cpl(y, n)]]
                          for y in ys), f"{tag} Lemma_Z (Lean form, {len(ys)} states)")
        # the paper's z
        eta = n - 2 * wm
        word = [0] * (eta + 2) + [1, 1, 0, 0] * ((wm - 2) // 2) + [1, 1]
        z = sum(b << i for i, b in enumerate(word))
        report(len(word) == n and not isolated(z, n) and walls(z, n) == wm,
               f"{tag} paper's z: length n, no isolated cell, w_- walls")
    # Theorem_main
    if n >= 4:
        report(s.kstar == (1 if n % 4 == 0 else 0), f"{tag} Theorem_main: k*={s.kstar}")
    return out


def slides_check(N, n):
    """Lemma_slides (a),(b) in the Lean form, by search over the slide graph."""
    s = System(N, n)
    W = {x: walls(x, n) for x in range(1 << n)}

    def nbrs(y):
        for j in range(n):
            z = y ^ (1 << j)
            if y in s.periodic and z in s.periodic and W[z] == W[y]:
                yield z

    def closure(x):
        seen, dq = {x}, deque([x])
        while dq:
            y = dq.popleft()
            for z in nbrs(y):
                if z not in seen:
                    seen.add(z)
                    dq.append(z)
        return seen

    def packed(z, q, part):
        P = part(z, n)
        return q in P and all((p + 1) % n in P for p in P if p != q)

    ok_a = ok_b = True
    cnt_a = cnt_b = 0
    for x in range(1 << n):
        if not isolated(x, n):
            I = interior(x, n)
            if I:
                cl = closure(x)
                for q in I:
                    cnt_a += 1
                    ok_a &= any(not isolated(z, n) and W[z] == W[x] and packed(z, q, interior) for z in cl)
        if not interior(x, n):
            J = isolated(x, n)
            if J:
                cl = closure(x)
                for q in J:
                    cnt_b += 1
                    ok_b &= any(not interior(z, n) and W[z] == W[x] and packed(z, q, isolated) for z in cl)
    report(ok_a, f"rule {N:3d} n={n:2d} Lemma_slides(a) Lean form ({cnt_a} pairs x,q)")
    report(ok_b, f"rule {N:3d} n={n:2d} Lemma_slides(b) Lean form ({cnt_b} pairs x,q)")


if __name__ == "__main__":
    lo, hi = int(sys.argv[1]), int(sys.argv[2])
    import csv
    data = {}
    with open(sys.argv[3]) as fh:
        for r in csv.DictReader(fh):
            if r["rule"] in ("43", "142"):
                data[(int(r["rule"]), int(r["n"]))] = r
    for n in range(lo, hi + 1):
        for N in (43, 142):
            o = check(N, n)
            r = data.get((N, n))
            if r:
                kc = [int(t) for t in r["k_c"].split("-")]
                same = (int(r["kstar"]) == o["kstar"] and kc == o["k"] and int(r["gamma_min"]) == o["gmin"]
                        and int(r["cycles"]) == o["m"] and int(r["n_stable"]) == o["nsel"])
                report(same, f"rule {N:3d} n={n:2d} fw_sweep.csv: m={r['cycles']} gmin={r['gamma_min']} "
                             f"n_stable={r['n_stable']} k*={r['kstar']} k_c={r['k_c']} | model m={o['m']} "
                             f"gmin={o['gmin']} nsel={o['nsel']} k={'-'.join(map(str, o['k']))}")
            else:
                print(f"     rule {N:3d} n={n:2d} not in fw_sweep.csv")
            if n <= 10:
                slides_check(N, n)
