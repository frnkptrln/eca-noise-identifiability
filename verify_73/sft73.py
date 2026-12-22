"""sft73.py -- Lemma 8 of PROOF_73.md for EVERY N at once, without gap functions.  An odd state x of depth d + 1 with the even cells as base class satisfies F^d x = alternating (1 on the even
cells); on the ring this is a periodic sequence in which every word of 2d + 1 cells passes a local test.  So the states of D_(d+1), for all N together, are the closed walks in a finite graph: nodes = words of 2d
cells with the parity of the first cell, edges = words of 2d + 1 cells that pass.  Nodes without successor or predecessor are removed; if every strongly connected component that is left is a single circuit,
its words are the only ones, for every N."""
import itertools, sys
sys.setrecursionlimit(10**6)
f = [(73 >> v) & 1 for v in range(8)]
def Fw(w): return tuple(f[4*w[i-1] + 2*w[i] + w[i+1]] for i in range(1, len(w)-1))
def odd_ok(w, p):                       # (7): a one on a cell of odd parity has ones on both sides
    return all(not (w[i] and (p + i) % 2 == 1 and not (w[i-1] and w[i+1])) for i in range(1, len(w)-1))
def graph(d):
    succ = {}
    for p in (0, 1):
        for W in itertools.product((0, 1), repeat=2*d+1):
            if not odd_ok(W, p): continue
            y = W
            for _ in range(d): y = Fw(y)
            if y[0] == (1 if (p + d) % 2 == 0 else 0): succ.setdefault((p, W[:-1]), []).append((1-p, W[1:]))
    while True:                          # keep only nodes on two-sided infinite paths
        have = set(b for a in succ for b in succ[a]); new = {a: [b for b in succ[a] if b in succ] for a in succ if a in have}; new = {a: s for a, s in new.items() if s}
        if new == succ: return succ
        succ = new
def sccs(succ):
    idx, low, st, on, out, c = {}, {}, [], set(), [], [0]
    def go(a):
        idx[a] = low[a] = c[0]; c[0] += 1; st.append(a); on.add(a)
        for b in succ[a]:
            if b not in idx: go(b); low[a] = min(low[a], low[b])
            elif b in on: low[a] = min(low[a], idx[b])
        if low[a] == idx[a]:
            comp = []
            while True:
                b = st.pop(); on.discard(b); comp.append(b)
                if b == a: break
            out.append(comp)
    for a in succ:
        if a not in idx: go(a)
    return [q for q in out if len(q) > 1 or q[0] in succ[q[0]]]
def word(cyc):                           # gap word of the periodic sequence read along a circuit, up to rotation
    x = [w[0] for p, w in cyc]; p0 = cyc[0][0]
    if p0: x = x[1:] + x[:1]
    L = len(x); assert L % 2 == 0; N = L//2; m = [j for j in range(N) if x[2*j]]; w = []
    for i, j in enumerate(m):
        g = (m[(i+1) % len(m)] - j) % N or N; w.append("J" if g == 1 and x[2*j+1] else str(g))
    return min("".join(w[i:] + w[:i]) for i in range(len(w)))
for d in range(1, 6):
    s = graph(d); comps = sccs(s); print(f"D_{d+1}: nodes on two-sided paths {len(s)}, strongly connected components with a circuit {len(comps)}:", end=" ")
    for q in comps:
        inside = {a: [b for b in s[a] if b in set(q)] for a in q}
        if all(len(b) == 1 for b in inside.values()):
            a = q[0]; cyc = [a]; b = inside[a][0]
            while b != a: cyc.append(b); b = inside[b][0]
            assert len(cyc) == len(q); print(f"[one circuit of {len(q)} cells, word ({word(cyc)})]", end=" ")
        else: print(f"[{len(q)} nodes, more than one circuit]", end=" ")
    print(flush=True)
