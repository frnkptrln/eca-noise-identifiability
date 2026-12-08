"""Rule 122, independent checks (own code).

(TC) Theorem C: every periodic state containing 010 is a checkerboard state; all 2^n states, n = 3..NC.
(C4) corrected Lemma C4: every state other than 1^n contains 010 or has a single flip that contains 010; and the
     old statement ("has a single flip that contains 010") for comparison; n = 3..NC4.
(K)  k_v and k* from the DEFINITIONS (eq. kv of the paper): V(C,C') and R(C -> D_v) by exact shortest paths in the
     resistance graph (a step x -> y costs H(Fx, y)), gamma(C) by a minimum in-arborescence (Edmonds, networkx), for
     n = 3..NK; also G1 and its closed classes; compares Corollary C5: odd n -> k_010 = 1; even n -> k_010 = 0 iff
     the checkerboard cycle is selected, else 1.  The same machinery is applied to rule 94 for n = 5..NK94 to check
     Theorem Z(b) in the noise reading ({0} selected iff {0} in K) -- an extra, not claimed by the author as proved.
(S)  the single seed: F^(n-1)(e_0) = 1^n and F^n(e_0) = 0 for n = 2^k - 1 (k = 2..KS); for every other odd n <= NS,
     F^(n-1)(e_0) != 1^n; the explicit form of Lemma S at every step t <= n - 1 for odd n <= NS.
"""
import sys, json, time
import numpy as np
import networkx as nx
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from eca import *

INF = 10 ** 9


def potentials(n, rule):
    F, periodic, lab, fate = analyse(n, rule)
    N = 1 << n
    per = np.nonzero(periodic)[0]
    cycles = {}
    for x in per:
        cycles.setdefault(int(lab[x]), []).append(int(x))
    cyc = sorted(cycles)
    idx = np.arange(N)
    X = np.arange(N, dtype=np.uint64)
    codes = [contains_code_vec(X, n, v) for v in range(8)]
    V = {}
    Rv = {}
    for C in cyc:
        d = np.full(N, INF, dtype=np.int64)
        d[cycles[C]] = 0
        while True:
            pre = np.full(N, INF, dtype=np.int64)
            np.minimum.at(pre, F, d)
            for j in range(n):
                pre = np.minimum(pre, pre[idx ^ (1 << j)] + 1)
            nd = np.minimum(d, pre)
            if np.array_equal(nd, d):
                break
            d = nd
        for C2 in cyc:
            if C2 != C:
                V[(C, C2)] = int(d[cycles[C2]].min())
        for v in range(8):
            Rv[(C, v)] = int(d[codes[v]].min()) if codes[v].any() else INF
    # gamma(C): min in-tree rooted at C = min out-arborescence rooted at C in the reversed graph
    gamma = {}
    for C in cyc:
        if len(cyc) == 1:
            gamma[C] = 0; continue
        G = nx.DiGraph()
        G.add_nodes_from(cyc)
        for (a, b), w in V.items():
            if a != C:                  # edge a -> b of the in-tree, reversed: b -> a; nothing enters C (reversed)
                G.add_edge(b, a, weight=w)
        T = nx.minimum_spanning_arborescence(G, attr='weight')
        gamma[C] = sum(T[u][v]['weight'] for u, v in T.edges())
    gmin = min(gamma.values())
    S = [C for C in cyc if gamma[C] == gmin]
    k = [min(gamma[C] + Rv[(C, v)] for C in cyc) - gmin for v in range(8)]
    # G1 and closed classes
    edges = {C: set(C2 for C2 in cyc if C2 != C and V[(C, C2)] == 1) for C in cyc}
    sccs, closed = scc_closed_classes(cyc, edges)
    return dict(cycles=cycles, cyc=cyc, V=V, gamma=gamma, gmin=gmin, S=S, k=k, closed=closed)


def is_checkerboard(x, n):
    m = (1 << n) - 1
    return n % 2 == 0 and x in (int('01' * (n // 2), 2), int('10' * (n // 2), 2))


def main(NC, NC4, NK, NK94, KS, NS):
    out = {}
    # (TC)
    TC = []
    for n in range(3, NC + 1):
        F, periodic, lab, fate = analyse(n, 122)
        per = np.nonzero(periodic)[0]
        h = contains_code_vec(per.astype(np.uint64), n, 0b010)
        withc = [int(x) for x in per[h]]
        bad = [x for x in withc if not is_checkerboard(x, n)]
        TC.append(dict(n=n, periodic=int(len(per)), periodic_with_010=len(withc), not_checkerboard=len(bad)))
    out['TC'] = TC
    print('TC', all(r['not_checkerboard'] == 0 for r in TC), flush=True)
    # (C4)
    C4 = []
    for n in range(3, NC4 + 1):
        N = 1 << n
        X = np.arange(N, dtype=np.uint64)
        h = contains_code_vec(X, n, 0b010)
        anyflip = np.zeros(N, dtype=bool)
        for j in range(n):
            anyflip |= h[np.arange(N) ^ (1 << j)]
        newv = [int(x) for x in range(N) if x != N - 1 and not (h[x] or anyflip[x])]
        oldv = [int(x) for x in range(N) if x != N - 1 and not anyflip[x]]
        C4.append(dict(n=n, corrected_violations=len(newv), old_statement_violations=len(oldv),
                       old_counterexamples=[int_to_word(x, n) for x in oldv[:5]]))
    out['C4'] = C4
    print('C4', all(r['corrected_violations'] == 0 for r in C4), [(r['n'], r['old_statement_violations']) for r in C4 if r['old_statement_violations']], flush=True)
    # (K)
    K = []
    for n in range(3, NK + 1):
        P = potentials(n, 122)
        cb = int('01' * (n // 2), 2) if n % 2 == 0 else None
        cbC = None
        if cb is not None:
            cbC = min(cb, int('10' * (n // 2), 2))
        cb_sel = (cbC in P['S']) if cbC is not None else None
        k010 = P['k'][2]
        if n % 2:
            ok = (k010 == 1)
        else:
            ok = (k010 == (0 if cb_sel else 1))
        zero_closed = any(c == frozenset([0]) for c in P['closed'])
        K.append(dict(n=n, m=len(P['cyc']), gmin=P['gmin'], selected=len(P['S']), zero_selected=(0 in P['S']),
                      cb_selected=cb_sel, k=P['k'], kstar=max(P['k']), C5_ok=ok, closed=len(P['closed']),
                      zero_alone_closed=zero_closed, gmin_eq_m_minus_1=(P['gmin'] == len(P['cyc']) - 1)))
        print('K122', K[-1], flush=True)
    out['K122'] = K
    K94 = []
    for n in range(5, NK94 + 1):
        P = potentials(n, 94)
        K94.append(dict(n=n, m=len(P['cyc']), selected=len(P['S']), zero_selected=(0 in P['S']), k=P['k'],
                        closed=len(P['closed']), zero_in_closed=any(0 in c for c in P['closed'])))
        print('K94', K94[-1], flush=True)
    out['K94'] = K94
    # (S)
    S = []
    for k in range(2, KS + 1):
        n = (1 << k) - 1
        x = 1
        for t in range(n - 1):
            x = step_fast(x, n, 122)
        a = (x == (1 << n) - 1)
        b = step_fast(x, n, 122) == 0
        S.append(dict(n=n, Fn1_is_ones=a, Fn_is_zero=b))
    out['S_pow'] = S
    print('S_pow', all(r['Fn1_is_ones'] and r['Fn_is_zero'] for r in S), flush=True)
    Sbad = []; Sform = []
    for n in range(3, NS + 1, 2):
        t0 = (n - 1) // 2; p = t0
        x = 1; formbad = 0
        for t in range(n):
            if t <= t0:
                exp = 0
                for i in range(-t, t + 1, 2):
                    exp |= 1 << (i % n)
                formbad += (x != exp)
            if t >= t0:
                s = t - t0
                cells = {}
                for i in range(s + 1):
                    from math import comb
                    b = comb(s, i) % 2
                    for c in (p - s + 2 * i, p - s + 2 * i + 1):
                        cells.setdefault(c % n, set()).add(b)
                for u in range(n - 2 * s - 2):
                    cells.setdefault((p - s - 1 - u) % n, set()).add(u % 2)
                ok = len(cells) == n and all(len(v) == 1 for v in cells.values())
                exp = sum(1 << c for c, v in cells.items() if 1 in v)
                formbad += (not ok) or (x != exp)
            if t == n - 1:
                ones = (x == (1 << n) - 1)
            x = step_fast(x, n, 122)
        pw = ((n + 1) & n) == 0
        if ones != pw:
            Sbad.append(n)
        Sform.append(formbad)
    out['S_odd'] = dict(range=f'odd n = 3..{NS}', ones_iff_2k_minus_1_violations=Sbad, form_violations=sum(Sform))
    print('S_odd', out['S_odd'], flush=True)
    return out


if __name__ == '__main__':
    a = [int(s) for s in sys.argv[1:]]
    res = main(*a)
    json.dump(res, open(__file__.rsplit('/', 1)[0] + '/out/v4_rule122.json', 'w'), indent=1, default=str)
    print('done')
