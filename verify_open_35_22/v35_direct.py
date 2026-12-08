"""Independent verifier for rule 35 (and conjugates) on the ring Z_n.

Written from the definitions of paper/ring_size_paper.tex, Section "Setting"; imports nothing from
the repository or from proofs_open_35_22/.  Cell i of a state is bit i of an integer.

Computes, per n: F, periodic states, cycles, R(.) by an exact shortest-path computation on the full
state graph (step x->y costs H(Fx,y)), the matrix V(C,C'), G1 = {V == 1}, closed classes, gamma(C)
(elementary argument below; exact Edmonds for small m), Sel, k_v from eq. (kv), k*.

gamma without Theorem A: every V(C,C') >= 1 (checked numerically), so every in-tree weighs >= m-1, and
weight m-1 is attained at root C iff every cycle reaches C by edges of weight 1 (an in-tree of G1).
Hence if that set is non-empty it equals Sel and gamma_min = m-1; every other cycle has gamma >= m.
k_v is then exact whenever min_{C in Sel} R(C->D_v) <= 1 (non-selected terms are >= 1); otherwise it is
flagged UNDETERMINED (never happened).
"""
import sys, itertools
import numpy as np
import networkx as nx

INF = 10**6

def rule_map(rule, n):
    N = 1 << n
    xs = np.arange(N, dtype=np.int64)
    out = np.zeros(N, dtype=np.int64)
    for i in range(n):
        a = (xs >> ((i - 1) % n)) & 1
        b = (xs >> i) & 1
        c = (xs >> ((i + 1) % n)) & 1
        out |= ((rule >> (4 * a + 2 * b + c)) & 1) << i
    return out

def periodic_mask(F):
    N = len(F)
    m = np.ones(N, bool)
    while True:
        nm = np.zeros(N, bool)
        nm[F[m]] = True
        if (nm == m).all():
            return m
        m = nm

def cycles_of(F, per):
    N = len(F)
    lab = -np.ones(N, dtype=np.int64)
    cyc = []
    for x in np.nonzero(per)[0]:
        if lab[x] >= 0:
            continue
        c = []
        y = int(x)
        while lab[y] < 0:
            lab[y] = len(cyc); c.append(y); y = int(F[y])
        assert y == x
        cyc.append(c)
    return lab, cyc

def end_label(F, lab):
    e = lab.copy()
    while (e < 0).any():
        e = np.where(e < 0, e[F], e)
    return e

def dist_from(F, n, src_mask):
    """exact R(src -> {y}) for every y: least resistance of a path from a state of src to y."""
    N = len(F); idx = np.arange(N)
    d = np.where(src_mask, 0, INF).astype(np.int64)
    while True:
        u = np.full(N, INF, dtype=np.int64)
        np.minimum.at(u, F, d)              # u(z) = min over x with Fx = z of d(x)
        for i in range(n):                   # u <- min_z' u(z') + H(z', .)  (L1 transform on the cube)
            u = np.minimum(u, u[idx ^ (1 << i)] + 1)
        nd = np.minimum(d, u)
        if (nd == d).all():
            return d
        d = nd

def code_masks(n):
    N = 1 << n; xs = np.arange(N)
    masks = {}
    for v in range(8):
        a, b, c = (v >> 2) & 1, (v >> 1) & 1, v & 1
        m = np.zeros(N, bool)
        for i in range(n):
            m |= (((xs >> ((i - 1) % n)) & 1) == a) & (((xs >> i) & 1) == b) & (((xs >> ((i + 1) % n)) & 1) == c)
        masks[format(v, '03b')] = m
    return masks

def analyse(rule, n, full_V=True, edmonds=False):
    N = 1 << n
    F = rule_map(rule, n)
    per = periodic_mask(F)
    lab, cyc = cycles_of(F, per)
    m = len(cyc)
    endl = end_label(F, lab)
    # G1 via lem:edge construction (used only for comparison)
    E_edge = set()
    for C, states in enumerate(cyc):
        for x in states:
            for j in range(n):
                C2 = int(endl[x ^ (1 << j)])
                if C2 != C:
                    E_edge.add((C, C2))
    res = dict(m=m, cyc=cyc, lab=lab, F=F, per=per, endl=endl)
    if full_V:
        V = np.zeros((m, m), dtype=np.int64)
        dists = []
        for C in range(m):
            src = np.zeros(N, bool); src[cyc[C]] = True
            d = dist_from(F, n, src)
            dists.append(d)
            for C2 in range(m):
                V[C, C2] = d[cyc[C2]].min()
        off = V[~np.eye(m, dtype=bool)]
        assert m == 1 or off.min() >= 1, "V < 1 off-diagonal"
        E = {(a, b) for a in range(m) for b in range(m) if a != b and V[a, b] == 1}
        res['V'] = V; res['dists'] = dists
        res['G1_matches_lem_edge'] = (E == E_edge)
    else:
        E = E_edge
    G = nx.DiGraph(); G.add_nodes_from(range(m)); G.add_edges_from(E)
    cond = nx.condensation(G)
    closed = [frozenset(cond.nodes[s]['members']) for s in cond.nodes if cond.out_degree(s) == 0]
    res['closed'] = closed
    # Sel from the definitions: roots reachable from every cycle in G1
    Grev = G.reverse()
    roots = [C for C in range(m) if len(nx.descendants(Grev, C)) == m - 1]
    res['roots'] = roots
    if edmonds and full_V:
        V = res['V']; gam = []
        for r in range(m):
            H = nx.DiGraph()
            for a in range(m):
                for b in range(m):
                    if a != b and a != r:     # out-edges of every node except the root
                        H.add_edge(b, a, weight=int(V[a, b]))   # reversed: out-arborescence from r
            if m == 1:
                gam.append(0); continue
            T = nx.minimum_spanning_arborescence(H, attr='weight')
            assert all(e[0] != None for e in T.edges)
            # root of T must be r
            assert T.in_degree(r) == 0
            gam.append(sum(H[a][b]['weight'] for a, b in T.edges))
        res['gamma'] = gam
    masks = code_masks(n)
    if roots:
        gmin = m - 1
        Sel = set(roots)
        src = np.zeros(N, bool)
        for C in Sel: src[cyc[C]] = True
        dS = dist_from(F, n, src)
        kv = {}
        for v, mk in masks.items():
            r = int(dS[mk].min())
            kv[v] = r if r <= 1 else 'UNDET(%d)' % r
        res.update(gmin=gmin, Sel=Sel, kv=kv)
    if edmonds and full_V and not roots:
        gam = res['gamma']; gmin = min(gam)
        res.update(gmin=gmin, Sel={C for C in range(m) if gam[C] == gmin})
        res['kv'] = {v: min(gam[C] + int(res['dists'][C][mk].min()) for C in range(m)) - gmin for v, mk in masks.items()}
    if roots:
        if edmonds and full_V:
            gam = res['gamma']
            assert min(gam) == gmin and set(C for C in range(m) if gam[C] == gmin) == Sel
            kv2 = {}
            for v, mk in masks.items():
                kv2[v] = min(gam[C] + int(res['dists'][C][mk].min()) for C in range(m)) - gmin
            res['kv_edmonds'] = kv2
    return res

def kappa(x, n):
    b = [(x >> i) & 1 for i in range(n)]
    return sum(1 for i in range(n) if b[i] == 1 and b[i - 1] == 0)

if __name__ == '__main__':
    rule = int(sys.argv[1]); n0, n1 = int(sys.argv[2]), int(sys.argv[3])
    fullV_max = int(sys.argv[4]) if len(sys.argv) > 4 else 99
    ed_max = int(sys.argv[5]) if len(sys.argv) > 5 else 0
    for n in range(n0, n1 + 1):
        r = analyse(rule, n, full_V=(n <= fullV_max), edmonds=(n <= ed_max))
        kv = r.get('kv')
        ks = max(v for v in kv.values()) if kv and all(isinstance(v, int) for v in kv.values()) else None
        line = f"rule {rule} n {n}: m={r['m']} closed_classes={len(r['closed'])} closed_sizes={[len(c) for c in r['closed']]} |Sel|={len(r.get('Sel', []))} gmin={r.get('gmin')} k*={ks} kv={kv}"
        if 'G1_matches_lem_edge' in r: line += f" G1(V==1)==G1(lem:edge):{r['G1_matches_lem_edge']}"
        if 'kv_edmonds' in r: line += f" kv_edmonds_equal:{r['kv_edmonds'] == kv}"
        if r['closed'] and r.get('Sel') is not None: line += f" Sel==unique_closed:{len(r['closed'])==1 and set(r['closed'][0])==r['Sel']}"
        print(line, flush=True)
