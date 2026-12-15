"""direct.py -- noise-selected cycles, gamma, k_v and k* of an elementary rule on a small ring, computed from the
definitions of paper/ring_size_paper.tex, Section sec:setting, without Theorem A and without G1.

* R(A -> B): least resistance of a path from a state of A to a state of B, where a step x -> y costs
  H(Fx, y).  Computed by a 0-1 breadth-first search on the auxiliary graph whose nodes are (z, phase):
  from (x, 'pre') to (F x, 'post') at cost 0; from (z, 'post') to (z + e_j, 'post') at cost 1;
  from (z, 'post') to (z, 'pre') at cost 0.  Paths start at (x, 'pre') for x in A (cost 0) and end at (y, 'pre')
  for y in B.  A sequence of k unit flips between two F-applications is one step of resistance at most k, and
  every step of resistance r is such a sequence of r flips, so the least costs agree.
* V(C, C') = R(C -> C'); gamma(C) = least weight of a spanning in-tree rooted at C on the cycles (Edmonds'
  algorithm via networkx, on the reversed graph with the edges into C removed); Sel = argmin gamma.
* k_v = min_C [gamma(C) + R(C -> D_v)] - gamma_min, k* = max_v k_v (eq:kv).
Usage: python3 direct.py RULE N [N ...]
"""
import sys
from collections import deque
import networkx as nx

def make_step(rule, n):
    def F(x):
        y = 0
        for i in range(n):
            a = (x >> ((i - 1) % n)) & 1; b = (x >> i) & 1; c = (x >> ((i + 1) % n)) & 1
            if (rule >> (4 * a + 2 * b + c)) & 1:
                y |= 1 << i
        return y
    return F

def codes_of(x, n):
    s = set()
    for i in range(n):
        a = (x >> ((i - 1) % n)) & 1; b = (x >> i) & 1; c = (x >> ((i + 1) % n)) & 1
        s.add(4 * a + 2 * b + c)
    return s

def cycles_of(F, n):
    N = 1 << n
    img = [F(x) for x in range(N)]
    label = [-1] * N
    cyc = []
    for x0 in range(N):
        if label[x0] != -1:
            continue
        path = []; x = x0; onpath = {}
        while label[x] == -1 and x not in onpath:
            onpath[x] = len(path); path.append(x); x = img[x]
        if label[x] == -1:   # new cycle
            c = path[onpath[x]:]
            cid = len(cyc); cyc.append(c)
            for s in c:
                label[s] = cid
            lab = cid
        else:
            lab = label[x]
        for s in path:
            if label[s] == -1:
                label[s] = lab
    return img, label, cyc

def dist_from(starts, img, n):
    """0-1 BFS; returns the least cost to reach (y, 'pre') for every y"""
    N = 1 << n
    INF = 10 ** 9
    dpre = [INF] * N; dpost = [INF] * N
    dq = deque()
    for x in starts:
        dpre[x] = 0; dq.appendleft((0, x, 0))
    while dq:
        d, z, ph = dq.popleft()
        if ph == 0:
            if d != dpre[z]:
                continue
            y = img[z]
            if d < dpost[y]:
                dpost[y] = d; dq.appendleft((d, y, 1))
        else:
            if d != dpost[z]:
                continue
            if d < dpre[z]:
                dpre[z] = d; dq.appendleft((d, z, 0))
            for j in range(n):
                w = z ^ (1 << j)
                if d + 1 < dpost[w]:
                    dpost[w] = d + 1; dq.append((d + 1, w, 1))
    return dpre

def analyse(rule, n):
    F = make_step(rule, n)
    img, label, cyc = cycles_of(F, n)
    m = len(cyc)
    N = 1 << n
    D = []
    for c in cyc:
        D.append(dist_from(c, img, n))
    V = [[min(D[a][s] for s in cyc[b]) for b in range(m)] for a in range(m)]
    gam = []
    for r in range(m):
        if m == 1:
            gam.append(0); continue
        # an in-tree rooted at r (one out-edge a -> b from every a != r) is an out-arborescence rooted at r of the
        # reversed graph: edge (b -> a) with weight V[a][b]; edges entering r there are dropped, so r is the root
        H = nx.DiGraph(); H.add_nodes_from(range(m))
        for a in range(m):
            for b in range(m):
                if a != b and a != r:       # original edge a -> b, reversed b -> a enters a; a != r
                    H.add_edge(b, a, weight=V[a][b])
        T = nx.minimum_spanning_arborescence(H, attr='weight')
        gam.append(sum(V[a][b] for b, a in T.edges()))
    gmin = min(gam)
    sel = [c for c in range(m) if gam[c] == gmin]
    kv = []
    for v in range(8):
        Dv = [y for y in range(N) if v in codes_of(y, n)]
        best = min(gam[c] + min(D[c][y] for y in Dv) for c in range(m)) if Dv else None
        kv.append(best - gmin if best is not None else None)
    return dict(m=m, cycles=cyc, V=V, gamma=gam, gmin=gmin, sel=sel, kv=kv, kstar=max(k for k in kv if k is not None))

def bits(x, n):
    return ''.join(str((x >> i) & 1) for i in range(n))

def main():
    rule = int(sys.argv[1])
    for n in map(int, sys.argv[2:]):
        r = analyse(rule, n)
        print(f"rule={rule} n={n} cycles={r['m']} gamma_min={r['gmin']}")
        for c, cy in enumerate(r['cycles']):
            print(f"  cycle {c}: states {[bits(s, n) for s in cy]} gamma={r['gamma'][c]}"
                  f"{'  SELECTED' if c in r['sel'] else ''}")
        print(f"  V matrix: {r['V']}")
        print(f"  k_v (codes 000..111): {r['kv']}  k*={r['kstar']}")

if __name__ == '__main__':
    main()
