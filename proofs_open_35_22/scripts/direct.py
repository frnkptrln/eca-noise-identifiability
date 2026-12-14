"""Direct computation, from the definitions of the paper (Section 2), of V(C,C'), gamma(C), Sel, k_v, k*.

No use of Theorem A.  R(C -> y) is the least resistance of a path from C to y, a step x -> y costing
H(Fx, y); it is computed as the least fixed point of
    dist(y) = min( dist(y), min_x [ dist(x) + H(Fx, y) ] )
by a Hamming-distance transform on the hypercube.  gamma(C) = least weight of a spanning in-tree rooted
at C (networkx, Edmonds' algorithm, one call per root).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import networkx as nx
from eca import F_table, limit_labels, codes_mask_table, cycle_states

INF = 10 ** 6


def dist_from(F, n, sources):
    N = len(F)
    dist = np.full(N, INF, dtype=np.int64)
    dist[sources] = 0
    idx = np.arange(N)
    while True:
        g = np.full(N, INF, dtype=np.int64)
        np.minimum.at(g, F, dist)                 # g(z) = min over x with Fx = z of dist(x)
        for j in range(n):                        # h(y) = min_z g(z) + H(z, y)
            g = np.minimum(g, g[idx ^ (1 << j)] + 1)
        new = np.minimum(dist, g)
        if np.array_equal(new, dist):
            return dist
        dist = new


def solve(rule, n):
    F = F_table(rule, n); per, lab = limit_labels(F); cm = codes_mask_table(n)
    cyc = sorted(set(lab[per].tolist())); m = len(cyc)
    states = [cycle_states(F, c) for c in cyc]
    D = [dist_from(F, n, np.array(s)) for s in states]
    V = [[0 if i == j else int(D[i][states[j]].min()) for j in range(m)] for i in range(m)]
    gam = []
    for root in range(m):
        if m == 1:
            gam.append(0); continue
        G = nx.DiGraph(); G.add_nodes_from(range(m))
        for u in range(m):
            for v in range(m):
                if u != v and u != root:
                    G.add_edge(v, u, weight=V[u][v])
        T = nx.minimum_spanning_arborescence(G, attr="weight", preserve_attrs=True)
        gam.append(int(sum(d["weight"] for _, _, d in T.edges(data=True))))
    gmin = min(gam)
    sel = [cyc[i] for i in range(m) if gam[i] == gmin]
    kv = []
    for v in range(8):
        has = (cm >> v) & 1 == 1
        kv.append(min(gam[i] + int(D[i][has].min()) for i in range(m)) - gmin if has.any() else None)
    return dict(n=n, rule=rule, cycles=cyc, V=V, gamma=gam, gmin=gmin, sel=sel, kv=kv,
                kstar=max(k for k in kv if k is not None), m=m)
