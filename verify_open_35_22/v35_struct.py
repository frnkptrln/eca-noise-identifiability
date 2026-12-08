"""Independent structural checks of the numbered claims of Theorem 35 and of Lemmas 1-12 (PROOF_35.md),
for rule 35, all states, n in a given range.  Own code; reuses only v35_direct.py of this directory."""
import sys, math
import numpy as np
import networkx as nx
from v35_direct import rule_map, periodic_mask, cycles_of, end_label

def popcount(a):
    a = a.copy(); c = np.zeros_like(a)
    while a.any():
        c += a & 1; a >>= 1
    return c

def sigma(x, n):  # (sigma x)_i = x_{i-1}
    full = (1 << n) - 1
    return ((x << 1) | (x >> (n - 1))) & full

def sigma_inv(x, n):
    full = (1 << n) - 1
    return ((x >> 1) | ((x & 1) << (n - 1))) & full

def count_code(x, n, v):
    a, b, c = (v >> 2) & 1, (v >> 1) & 1, v & 1
    cnt = np.zeros_like(x)
    for i in range(n):
        cnt += ((((x >> ((i - 1) % n)) & 1) == a) & (((x >> i) & 1) == b) & (((x >> ((i + 1) % n)) & 1) == c)).astype(np.int64)
    return cnt

def runs(x, n):
    """pair sequence ((s_i,p_i,q_i)) of a non-constant state, starting at the first 1-run start >= 0."""
    b = [(x >> i) & 1 for i in range(n)]
    starts = [i for i in range(n) if b[i] == 1 and b[i - 1] == 0]
    out = []
    for s in starts:
        p = 0
        while b[(s + p) % n] == 1: p += 1
        q = 0
        while b[(s + p + q) % n] == 0: q += 1
        out.append((s, p, q))
    return out

def state_from(runs_, n):
    x = 0
    for s, p, q in runs_:
        for t in range(p): x |= 1 << ((s + t) % n)
    return x

def necklace(a, b):
    if a + b == 0: return 0
    g = math.gcd(a, b); tot = 0
    for d in range(1, g + 1):
        if g % d == 0:
            phi = sum(1 for k in range(1, d + 1) if math.gcd(k, d) == 1)
            tot += phi * math.comb((a + b) // d, a // d)
    return tot // (a + b)

def check(n, runmap_max=14):
    fails = []
    def ok(cond, msg):
        if not cond: fails.append(msg)
    N = 1 << n; full = N - 1
    xs = np.arange(N, dtype=np.int64)
    F = rule_map(35, n)
    kap = popcount(xs & ~sigma(xs, n))
    nc = (xs != 0) & (xs != full)
    # Thm 35.1
    ok((kap[F][nc] == kap[nc]).all(), "kappa not conserved")
    ok(((F[nc] != 0) & (F[nc] != full)).all(), "Fx constant for non-constant x")
    ok(F[0] == full and F[full] == 0, "F on constants")
    # Thm 35.2
    c101 = count_code(xs, n, 0b101)
    c11 = count_code(xs, n, 0b110) + count_code(xs, n, 0b111) + count_code(xs, n, 0b011)  # contains 11 iff any of these
    has11 = ((xs & sigma(xs, n)) != 0)
    c000 = count_code(xs, n, 0)
    S = nc & (c101 == 0)
    W = (~has11) & (c000 == 0)
    ok(not W[0] and not W[full], "constant in W")
    per = periodic_mask(F)
    ok((per == ((xs == 0) | (xs == full) | S | W)).all(), "periodic set != {0,1} u S u W")
    ok((F[F[xs[S]]] == sigma(xs[S], n)).all(), "F^2 != sigma on S")
    ok((F[xs[W]] == sigma_inv(xs[W], n)).all(), "F != sigma^-1 on W")
    ok(((c101[per] > 0) == (3 * kap[per] > n)).all(), "101 iff 3kappa>n fails on periodic")
    ok((c101[W] == 3 * kap[W] - n).all(), "c != 3kappa-n on W")
    # number of blocks 10 in W = number of 0-runs of length 1 = c101 (same thing), and S cap W
    SW = np.nonzero(S & W)[0]
    if n % 3 == 0:
        cr = sum(1 << (3 * t) for t in range(n // 3))
        ok(set(SW.tolist()) == {cr, sigma(np.array([cr]), n)[0], sigma(np.array([cr]), n)[0] << 0 if False else sigma(sigma(np.array([cr]), n), n)[0]}, "S cap W != crystal")
    else:
        ok(len(SW) == 0, "S cap W non-empty at 3 not | n")
    # Lemma 1, full run map with positions
    if n <= runmap_max:
        for x in np.nonzero(nc)[0]:
            x = int(x); R = runs(x, n); k = len(R)
            img = []
            for i, (s, p, q) in enumerate(R):
                S_i = (s + p + (1 if q >= 2 else 0)) % n
                P_i = max(q - 1, 1)
                s1, p1, q1 = R[(i + 1) % k]
                Q_i = p1 + (1 if q1 >= 2 else 0)
                ok((S_i + P_i - 1) % n == (s1 - 1) % n, f"run end n={n} x={x}")
                img.append((S_i, P_i, Q_i))
            y = state_from(img, n)
            ok(y == int(F[x]), f"run map image n={n} x={x}")
            # check Q_i: gap after run i of y equals Q_i
            for (S_i, P_i, Q_i), (S_n, _, _) in zip(img, img[1:] + img[:1]):
                ok((S_i + P_i + Q_i - S_n) % n == 0, f"Q_i n={n} x={x}")
    # one-flip graph by lem:edge
    lab, cyc = cycles_of(F, per)
    m = len(cyc); endl = end_label(F, lab)
    ckap = [int(kap[c[0]]) for c in cyc]
    G = nx.DiGraph(); G.add_nodes_from(range(m))
    for C, st in enumerate(cyc):
        for x in st:
            for j in range(n):
                C2 = int(endl[x ^ (1 << j)])
                if C2 != C: G.add_edge(C, C2)
    top = -(-n // 3)
    cond = nx.condensation(G)
    closed = [set(cond.nodes[s]['members']) for s in cond.nodes if cond.out_degree(s) == 0]
    L = {C for C in range(m) if ckap[C] <= top}
    ok(len(closed) == 1 and closed[0] == L, "closed class != L")
    # Lemma 8 / 9: out-edges down / up
    for C in range(m):
        if ckap[C] >= 1:
            ok(any(ckap[D] == ckap[C] - 1 for D in nx.descendants(G, C)), f"Lemma 8 C={C}")
        if 3 * ckap[C] < n:
            ok(any(ckap[D] == ckap[C] + 1 for D in G.successors(C)), f"Lemma 9 C={C}")
    # Lemma 10 / 12: same-kappa levels of S (resp. W with 3k>n) strongly connected (paths may leave level)
    for k in set(ckap):
        lev = [C for C in range(m) if ckap[C] == k and k >= 1]
        if not lev: continue
        reach0 = nx.descendants(G, lev[0]) | {lev[0]}
        rev0 = nx.ancestors(G, lev[0]) | {lev[0]}
        ok(all(C in reach0 and C in rev0 for C in lev), f"level {k} not mutually reachable")
        # stronger: inside the level only (the lemmas' paths stay in the level)
        H = G.subgraph(lev)
        ok(nx.is_strongly_connected(H), f"level {k} not strongly connected inside the level")
    # Lemma 11 (hop), every W-state with c>=1, every block 100
    def cyc_seq(u):  # canonical necklace of second entries
        k = len(u); return min(tuple(u[(t + r) % k] for t in range(k)) for r in range(k))
    hops = 0
    for x in np.nonzero(W & (c101 > 0))[0]:
        x = int(x); R = runs(x, n); k = len(R); u = [q for (_, _, q) in R]
        for i in range(k):
            if u[i] != 2: continue
            j = next((i + t) % k for t in range(1, k + 1) if u[(i + t) % k] == 1)
            u2 = list(u); u2[i] = 1; u2[j] = 2
            cell = (R[(i + 1) % k][0] - 1) % n
            xp = x ^ (1 << cell)
            C2 = int(endl[xp]); y = cyc[C2][0]
            ok(bool(W[y]), "hop end not W")
            uy = [q for (_, _, q) in runs(y, n)]
            ok(cyc_seq(uy) == cyc_seq(u2), f"hop n={n} x={x} i={i}")
            hops += 1
    # unselected count and description
    a0 = 3 * top - n
    unsel = [C for C in range(m) if C not in L]
    ok(all(bool(W[cyc[C][0]]) and int(c101[cyc[C][0]]) >= a0 + 3 for C in unsel), "unselected description")
    ok(all(not (bool(W[cyc[C][0]]) and int(c101[cyc[C][0]]) >= a0 + 3) for C in L), "selected with c>=a0+3")
    pred = sum(necklace(a, (n - 2 * a) // 3) for a in range(a0 + 3, n // 2 + 1, 3) if (n - 2 * a) % 3 == 0 and n - 2 * a >= 0)
    ok(pred == len(unsel), f"necklace count {pred} vs {len(unsel)}")
    # codes on L
    cover = set()
    for C in L:
        for v in range(8):
            if count_code(np.array(cyc[C], dtype=np.int64), n, v).any(): cover.add(v)
    return dict(m=m, sel=len(L), unsel=len(unsel), hops=hops, cover=''.join(str(v) for v in sorted(cover)), fails=fails)

if __name__ == '__main__':
    n0, n1 = int(sys.argv[1]), int(sys.argv[2])
    allok = True
    for n in range(n0, n1 + 1):
        r = check(n)
        st = 'OK' if not r['fails'] else 'FAIL ' + '; '.join(r['fails'][:5])
        allok &= not r['fails']
        print(f"n={n} m={r['m']} |L|={r['sel']} unselected={r['unsel']} hops_checked={r['hops']} codes_on_L={r['cover']} {st}", flush=True)
    print('ALL OK' if allok else 'SOME FAIL')
