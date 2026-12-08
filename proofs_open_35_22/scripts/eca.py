"""Minimal, self-contained ECA-on-a-ring toolkit for the checks in proofs_open_35_22.

Independent of code/ring_size and code/fw. Conventions as in the paper (Section 2, sec:setting):
cell i is bit i of the integer x; (Fx)_i = f(x_{i-1}, x_i, x_{i+1}); f(a,b,c) is the bit of weight
2^(4a+2b+c) of the rule number.  A state is printed as x_0 x_1 ... x_{n-1}.
"""
import numpy as np


def F_table(rule, n):
    N = 1 << n
    x = np.arange(N, dtype=np.int64)
    full = N - 1
    left = ((x << 1) | (x >> (n - 1))) & full    # bit i of left  = x_{i-1}
    right = ((x >> 1) | (x << (n - 1))) & full   # bit i of right = x_{i+1}
    out = np.zeros(N, dtype=np.int64)
    for c in range(8):
        if (rule >> c) & 1:
            a, b, cc = (c >> 2) & 1, (c >> 1) & 1, c & 1
            m = (left if a else ~left) & (x if b else ~x) & (right if cc else ~right) & full
            out |= m
    return out


def limit_labels(F):
    """per[x] (bool: x periodic) and lab[x] = least state of the cycle on which the orbit of x ends."""
    N = len(F)
    G = F.copy()
    k = 1
    while k < N:            # G = F^(2^j) with 2^j >= N >= any transient length
        G = G[G]
        k *= 2
    per = np.zeros(N, dtype=bool)
    per[G] = True
    m = np.arange(N, dtype=np.int64)
    while True:
        m2 = np.minimum(m, m[F])
        if np.array_equal(m2[per], m[per]):
            break
        m = m2
    # one more pass until stable on periodic states is exactly the cycle minimum
    return per, m[G]


def bits(x, n):
    return "".join(str((int(x) >> i) & 1) for i in range(n))


def from_bits(s):
    return sum(1 << i for i, ch in enumerate(s) if ch == "1")


def codes_mask_table(n):
    """mask[x] has bit c set iff x contains code c = 4 x_{i-1} + 2 x_i + x_{i+1} at some cell."""
    N = 1 << n
    x = np.arange(N, dtype=np.int64)
    full = N - 1
    left = ((x << 1) | (x >> (n - 1))) & full
    right = ((x >> 1) | (x << (n - 1))) & full
    mask = np.zeros(N, dtype=np.int64)
    for c in range(8):
        a, b, cc = (c >> 2) & 1, (c >> 1) & 1, c & 1
        m = (left if a else ~left) & (x if b else ~x) & (right if cc else ~right) & full
        mask |= (m != 0).astype(np.int64) << c
    return mask


def cycle_states(F, x):
    out = [int(x)]
    y = int(F[x])
    while y != x:
        out.append(y)
        y = int(F[y])
    return out


def one_flip_graph(F, n, per, lab):
    """Dict cycle-label -> set of cycle-labels C' != C with V(C,C') = 1 (Lemma lem:edge)."""
    P = np.flatnonzero(per)
    edges = {int(c): set() for c in np.unique(lab[P])}
    for j in range(n):
        tgt = lab[P ^ (1 << j)]
        src = lab[P]
        d = src != tgt
        for s, t in set(zip(src[d].tolist(), tgt[d].tolist())):
            edges[s].add(t)
    return edges


def sccs(edges):
    """Tarjan, iterative. Returns list of components (lists of nodes)."""
    index, low, on, st, comps = {}, {}, set(), [], []
    cnt = 0
    for root in edges:
        if root in index:
            continue
        work = [(root, iter(edges[root]))]
        index[root] = low[root] = cnt; cnt += 1
        st.append(root); on.add(root)
        while work:
            v, it = work[-1]
            adv = False
            for w in it:
                if w not in index:
                    index[w] = low[w] = cnt; cnt += 1
                    st.append(w); on.add(w)
                    work.append((w, iter(edges[w])))
                    adv = True
                    break
                elif w in on:
                    low[v] = min(low[v], index[w])
            if adv:
                continue
            work.pop()
            if work:
                u = work[-1][0]
                low[u] = min(low[u], low[v])
            if low[v] == index[v]:
                comp = []
                while True:
                    w = st.pop(); on.discard(w); comp.append(w)
                    if w == v:
                        break
                comps.append(comp)
    return comps


def closed_classes(edges):
    comps = sccs(edges)
    cid = {v: i for i, c in enumerate(comps) for v in c}
    out = []
    for i, c in enumerate(comps):
        if all(cid[w] == i for v in c for w in edges[v]):
            out.append(c)
    return out
