"""Independent helpers for the verification (written from the paper's definitions only).

State x of the ring Z_n is an integer; bit i is cell i.  (F x)_i = f(x_{i-1}, x_i, x_{i+1}),
f(a,b,c) = bit (4a+2b+c) of the rule number.  Nothing is imported from the repository.
"""
import numpy as np


def rule_table(rule):
    return [(rule >> k) & 1 for k in range(8)]


def step_int(x, n, rule):
    """Reference implementation, cell by cell (slow, used to test the vectorised one)."""
    y = 0
    for i in range(n):
        a = (x >> ((i - 1) % n)) & 1
        b = (x >> i) & 1
        c = (x >> ((i + 1) % n)) & 1
        if (rule >> (4 * a + 2 * b + c)) & 1:
            y |= 1 << i
    return y


def step_vec(X, n, rule):
    """Vectorised global map on an integer numpy array (dtype uint64)."""
    X = X.astype(np.uint64)
    mask = np.uint64((1 << n) - 1)
    one = np.uint64(1)
    nn = np.uint64(n - 1)
    # L has bit i = x_{i-1}; R has bit i = x_{i+1}
    L = ((X << one) | (X >> nn)) & mask
    R = ((X >> one) | (X << nn)) & mask
    C = X
    out = np.zeros_like(X)
    nL, nC, nR = (~L) & mask, (~C) & mask, (~R) & mask
    for k in range(8):
        if (rule >> k) & 1:
            a, b, c = (k >> 2) & 1, (k >> 1) & 1, k & 1
            out |= (L if a else nL) & (C if b else nC) & (R if c else nR)
    return out


def contains_code_vec(X, n, code):
    """Boolean array: state contains code abc at some cell (cells i-1,i,i+1 = a,b,c)."""
    X = X.astype(np.uint64)
    mask = np.uint64((1 << n) - 1)
    one = np.uint64(1)
    nn = np.uint64(n - 1)
    L = ((X << one) | (X >> nn)) & mask
    R = ((X >> one) | (X << nn)) & mask
    a, b, c = (code >> 2) & 1, (code >> 1) & 1, code & 1
    m = (L if a else (~L) & mask) & (X if b else (~X) & mask) & (R if c else (~R) & mask)
    return m != 0


def all_F(n, rule):
    dt = np.int32 if n <= 30 else np.int64
    out = np.empty(1 << n, dtype=dt)
    CH = 1 << 22
    for s in range(0, 1 << n, CH):
        X = np.arange(s, min(s + CH, 1 << n), dtype=np.uint64)
        out[s:s + len(X)] = step_vec(X, n, rule).astype(dt)
    return out


def power_map(F, k):
    """F^(2^k) by repeated squaring."""
    G = F.copy()
    for _ in range(k):
        G = G[G]
    return G


def analyse(n, rule):
    """Return F, periodic mask, cycle label (min state of cycle) for periodic states,
    fate[x] = label of the cycle on which the orbit of x ends."""
    F = all_F(n, rule)
    N = 1 << n
    G = power_map(F, n + 1)            # F^(2^(n+1)) : beyond every transient (<= 2^n)
    periodic = np.zeros(N, dtype=bool)
    periodic[G] = True                  # image of F^T, T >= max transient, = periodic states
    # label: min over the forward orbit, by doubling (covers 2^(n+1) steps >= any period)
    lab = np.arange(N, dtype=F.dtype)
    P = F.copy()
    for _ in range(n + 1):
        lab = np.minimum(lab, lab[P])
        P = P[P]
    fate = lab[G]
    return F, periodic, lab, fate


def rot(x, n, s):
    s %= n
    return ((x << s) | (x >> (n - s))) & ((1 << n) - 1)


def word_to_int(w):
    """word w (string of 0/1), cell 0 first."""
    x = 0
    for i, ch in enumerate(w):
        if ch == '1':
            x |= 1 << i
    return x


def int_to_word(x, n):
    return ''.join('1' if (x >> i) & 1 else '0' for i in range(n))


def occ101(x, n):
    return [i for i in range(n) if ((x >> ((i - 1) % n)) & 1, (x >> i) & 1, (x >> ((i + 1) % n)) & 1) == (1, 0, 1)]


def scc_closed_classes(nodes, edges):
    """nodes: list of hashable; edges: dict node -> set(nodes).  Iterative Tarjan.
    Returns (list of SCCs as frozensets, list of closed classes)."""
    index = {}
    low = {}
    onstack = set()
    stack = []
    sccs = []
    counter = [0]
    for root in nodes:
        if root in index:
            continue
        work = [(root, iter(edges.get(root, ())))]
        index[root] = low[root] = counter[0]; counter[0] += 1
        stack.append(root); onstack.add(root)
        while work:
            v, it = work[-1]
            advanced = False
            for w in it:
                if w not in index:
                    index[w] = low[w] = counter[0]; counter[0] += 1
                    stack.append(w); onstack.add(w)
                    work.append((w, iter(edges.get(w, ()))))
                    advanced = True
                    break
                elif w in onstack:
                    low[v] = min(low[v], index[w])
            if advanced:
                continue
            work.pop()
            if work:
                u = work[-1][0]
                low[u] = min(low[u], low[v])
            if low[v] == index[v]:
                comp = set()
                while True:
                    w = stack.pop(); onstack.discard(w)
                    comp.add(w)
                    if w == v:
                        break
                sccs.append(frozenset(comp))
    where = {}
    for k, c in enumerate(sccs):
        for v in c:
            where[v] = k
    closed = []
    for k, c in enumerate(sccs):
        if all(where[w] == k for v in c for w in edges.get(v, ())):
            closed.append(c)
    return sccs, closed


def step_fast(x, n, rule):
    """Bit-parallel global map on a python int (same definition; tested against step_int)."""
    m = (1 << n) - 1
    L = ((x << 1) | (x >> (n - 1))) & m
    R = ((x >> 1) | (x << (n - 1))) & m
    nL, nC, nR = L ^ m, x ^ m, R ^ m
    out = 0
    for k in range(8):
        if (rule >> k) & 1:
            out |= (L if k & 4 else nL) & (x if k & 2 else nC) & (R if k & 1 else nR)
    return out


def contains_code_all(n, code):
    """contains_code_vec over all 2^n states, in chunks (memory)."""
    out = np.empty(1 << n, dtype=bool)
    CH = 1 << 22
    for s in range(0, 1 << n, CH):
        X = np.arange(s, min(s + CH, 1 << n), dtype=np.uint64)
        out[s:s + len(X)] = contains_code_vec(X, n, code)
    return out
