"""k_v and k* from the definitions of the paper (Section sec:setting), without Theorem A and without G1:
  R(C -> A) = least resistance of a path from a state of C to a state of A, a step x -> y costing H(Fx, y);
  V(C, C') = R(C -> C');  gamma(C) = least weight of a spanning in-tree rooted at C (Chu-Liu/Edmonds, own code,
  tested against brute force over all in-trees);  k_v = min_C [gamma(C) + R(C -> D_v)] - gamma_min.
Shortest paths: d <- min(d, HammingTransform(push-forward-min of d under F)) until stable.

usage: python3 direct_v.py RULE:N [RULE:N ...]   (prints one JSON line per case)
"""
import sys, json, itertools, random
import numpy as np

INF = 10 ** 9


def fmap(rule, n):
    x = np.arange(1 << n, dtype=np.int64)
    out = np.zeros(1 << n, dtype=np.int64)
    for i in range(n):
        a = (x >> ((i - 1) % n)) & 1
        b = (x >> i) & 1
        c = (x >> ((i + 1) % n)) & 1
        out |= ((rule >> (4 * a + 2 * b + c)) & 1) << i
    return out


def contains(n):
    """bool array [8, 2^n]: state contains code v"""
    x = np.arange(1 << n, dtype=np.int64)
    res = np.zeros((8, 1 << n), dtype=bool)
    for i in range(n):
        code = 4 * ((x >> ((i - 1) % n)) & 1) + 2 * ((x >> i) & 1) + ((x >> ((i + 1) % n)) & 1)
        for v in range(8):
            res[v] |= code == v
    return res


def cycles_of(F, n):
    N = 1 << n
    img = np.ones(N, dtype=bool)
    while True:
        new = np.zeros(N, dtype=bool)
        new[F[img]] = True
        if (new == img).all():
            break
        img = new
    seen = np.zeros(N, dtype=bool)
    cyc = []
    for s in np.nonzero(img)[0]:
        if seen[s]:
            continue
        orb = [int(s)]
        seen[s] = True
        z = int(F[s])
        while z != s:
            orb.append(z)
            seen[z] = True
            z = int(F[z])
        cyc.append(sorted(orb))
    return cyc


def dist_from(F, n, sources):
    N = 1 << n
    order = np.argsort(F, kind="stable")
    Fs = F[order]
    starts = np.flatnonzero(np.r_[True, Fs[1:] != Fs[:-1]])
    targets = Fs[starts]
    idx = np.arange(N)
    d = np.full(N, INF, dtype=np.int64)
    d[sources] = 0
    while True:
        g = np.full(N, INF, dtype=np.int64)
        g[targets] = np.minimum.reduceat(d[order], starts)
        h = g
        for i in range(n):
            h = np.minimum(h, h[idx ^ (1 << i)] + 1)
        dn = np.minimum(d, h)
        if (dn == d).all():
            return d
        d = dn


def edmonds(m, root, edges):
    """min weight out-arborescence rooted at root; edges (u, v, w) mean u -> v. Returns weight."""
    res = 0
    while True:
        inw = [INF] * m
        pre = [-1] * m
        for u, v, w in edges:
            if u != v and w < inw[v]:
                inw[v] = w
                pre[v] = u
        for v in range(m):
            if v != root and inw[v] == INF:
                return None
        cnt = 0
        ids = [-1] * m
        vis = [-1] * m
        inw[root] = 0
        for v in range(m):
            res += inw[v]
            x = v
            while vis[x] != v and ids[x] == -1 and x != root:
                vis[x] = v
                x = pre[x]
            if x != root and ids[x] == -1:
                u = pre[x]
                while u != x:
                    ids[u] = cnt
                    u = pre[u]
                ids[x] = cnt
                cnt += 1
        if cnt == 0:
            return res
        for v in range(m):
            if ids[v] == -1:
                ids[v] = cnt
                cnt += 1
        edges = [(ids[u], ids[v], w - inw[v]) for u, v, w in edges if ids[u] != ids[v]]
        m = cnt
        root = ids[root]


def gamma_all(V):
    m = len(V)
    # in-tree rooted at C with edges D -> D' of weight V[D][D'] == out-arborescence of the reversed graph
    edges = [(b, a, V[a][b]) for a in range(m) for b in range(m) if a != b]
    return [edmonds(m, r, edges) for r in range(m)]


def gamma_brute(V):
    m = len(V)
    out = []
    for r in range(m):
        others = [a for a in range(m) if a != r]
        best = INF
        for choice in itertools.product(range(m), repeat=len(others)):
            if any(c == a for c, a in zip(choice, others)):
                continue
            nxt = dict(zip(others, choice))
            ok = True
            for a in others:
                seen = set()
                x = a
                while x != r:
                    if x in seen:
                        ok = False
                        break
                    seen.add(x)
                    x = nxt[x]
                if not ok:
                    break
            if ok:
                best = min(best, sum(V[a][nxt[a]] for a in others))
        out.append(best)
    return out


def selftest():
    rnd = random.Random(1)
    for _ in range(300):
        m = rnd.randint(1, 6)
        V = [[0 if a == b else rnd.randint(1, 5) for b in range(m)] for a in range(m)]
        assert gamma_all(V) == gamma_brute(V), V
    return "edmonds == brute force on 300 random instances (m <= 6)"


def run(rule, n):
    F = fmap(rule, n)
    cyc = cycles_of(F, n)
    m = len(cyc)
    has = contains(n)
    D = [dist_from(F, n, np.array(c)) for c in cyc]
    V = [[0 if a == b else int(D[a][cyc[b]].min()) for b in range(m)] for a in range(m)]
    Rv = [[int(D[a][has[v]].min()) if has[v].any() else INF for v in range(8)] for a in range(m)]
    gam = gamma_all(V)
    if m <= 7:
        assert gam == gamma_brute(V)
    gmin = min(gam)
    kv = [min(gam[a] + Rv[a][v] for a in range(m)) - gmin for v in range(8)]
    sel = [a for a in range(m) if gam[a] == gmin]
    fmt = lambda c: ["".join(str((s >> i) & 1) for i in range(n)) for s in c]  # cell 0 first
    return dict(rule=rule, n=n, m=m, cycles=[fmt(c) for c in cyc] if m <= 12 else len(cyc),
                gamma=gam, gamma_min=gmin, m_minus_1=m - 1,
                selected=[fmt(cyc[a]) for a in sel] if len(sel) <= 6 else len(sel),
                kv=kv, kstar=max(kv), V=V if m <= 6 else None)


if __name__ == "__main__":
    print(json.dumps({"selftest": selftest()}))
    for spec in sys.argv[1:]:
        r, n = map(int, spec.split(":"))
        print(json.dumps(run(r, n)))
        sys.stdout.flush()
