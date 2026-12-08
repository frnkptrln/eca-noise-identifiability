"""Independent checks for PROOF_22.md (rule 22).  Own code; uses only v35_direct.py of this directory.
usage: python3 v22.py graph N0 N1      -> cycles, G1 (lem:edge), R(n), closed classes, codes on K
       python3 v22.py seed KMAX NMAX   -> 22.4 return times for the three families (k<=KMAX), return set n<=NMAX
       python3 v22.py c6 NMAX          -> 22.6: codes on C_seed for 4|n, n not a power of two, n<=NMAX
"""
import sys
import numpy as np
import networkx as nx
from v35_direct import rule_map, periodic_mask, end_label, code_masks

def step22(x):  # x: uint8 array, ring
    s = np.roll(x, 1) + x + np.roll(x, -1)
    return (s == 1).astype(np.uint8)

def graph(n):
    N = 1 << n
    F = rule_map(22, n)
    per = periodic_mask(F)
    P = np.nonzero(per)[0]
    lab = -np.ones(N, dtype=np.int64)
    # cycle labels: vectorised pointer chasing on the periodic set
    rep = P.copy(); cur = F[P].copy(); done = (cur == P)
    while not done.all():
        rep = np.where(done, rep, np.minimum(rep, cur))
        cur = np.where(done, cur, F[cur])
        done |= (cur == P)
    reps, cid = np.unique(rep, return_inverse=True)
    lab[P] = cid
    m = len(reps)
    endl = end_label(F, lab)
    G = nx.DiGraph(); G.add_nodes_from(range(m))
    src = lab[P]
    for j in range(n):
        dst = endl[P ^ (1 << j)]
        sel = dst != src
        G.add_edges_from(set(zip(src[sel].tolist(), dst[sel].tolist())))
    z = int(lab[0])
    dist = nx.single_source_shortest_path_length(G.reverse(), z)
    Rn = len(dist) == m
    cond = nx.condensation(G)
    closed = [set(cond.nodes[s]['members']) for s in cond.nodes if cond.out_degree(s) == 0]
    masks = code_masks(n)
    cover = ''
    if len(closed) == 1:
        K = closed[0]
        inK = np.zeros(N, bool); inK[P[np.isin(src, list(K))]] = True
        cover = ''.join(v for v, mk in masks.items() if (mk & inK).any())
    seed_end = int(endl[1])
    return dict(m=m, Rn=Rn, radius=max(dist.values()) if Rn else None, closed=[len(c) for c in closed],
                zero_alone=(len(closed) == 1 and closed[0] == {z}), cover=cover, seed_returns=(seed_end == z))

def seed_return_time(n, tmax):
    x = np.zeros(n, np.uint8); x[0] = 1
    for t in range(1, tmax + 1):
        x = step22(x)
        if not x.any(): return t
    return None

if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'graph':
        for n in range(int(sys.argv[2]), int(sys.argv[3]) + 1):
            r = graph(n)
            print(f"n={n} m={r['m']} R(n)={r['Rn']} max_dist_to_0={r['radius']} closed_sizes={r['closed']} zero_selected_alone={r['zero_alone']} seed_returns={r['seed_returns']} codes_on_K={r['cover']} kstar>=1:{r['zero_alone'] or len(r['cover'])<24}", flush=True)
    elif mode == 'seed':
        K, NM = int(sys.argv[2]), int(sys.argv[3])
        allok = True
        for k in range(2, K + 1):
            for n in (2**k - 2, 2**k - 1, 2**k):
                if n < 3 or (n == 2**k - 2 and k < 3): continue
                t = seed_return_time(n, 2**k)
                ok = (t == 2**(k - 1)); allok &= ok
                print(f"k={k} n={n}: seed dies at t={t}, claimed 2^(k-1)={2**(k-1)} {'OK' if ok else 'FAIL'}", flush=True)
        ret = []
        for n in range(3, NM + 1):
            # the seed orbit is eventually periodic; detect return or a repeated state
            x = np.zeros(n, np.uint8); x[0] = 1; seen = {x.tobytes(): 0}; t = 0
            while True:
                x = step22(x); t += 1
                if not x.any(): ret.append(n); break
                b = x.tobytes()
                if b in seen: break
                seen[b] = t
        print("return set n=3..%d:" % NM, ret)
        print("ALL OK" if allok else "SOME FAIL")
    elif mode == 'c6':
        NM = int(sys.argv[2])
        for n in range(12, NM + 1, 4):
            if n & (n - 1) == 0: continue
            x = np.zeros(n, np.uint8); x[0] = 1; seen = {}; t = 0; traj = []
            while x.tobytes() not in seen:
                seen[x.tobytes()] = t; traj.append(x.copy()); x = step22(x); t += 1
            t0 = seen[x.tobytes()]; cyc = traj[t0:]
            codes = set()
            for y in cyc:
                a, b, c = np.roll(y, 1), y, np.roll(y, -1)
                codes |= set((4 * a + 2 * b + c).tolist())
            a2 = (n & -n); D = a2
            hasD = any(int(y.sum()) == 2 and any(y[p] and y[(p + D) % n] for p in range(n)) for y in cyc)
            print(f"n={n}: |C_seed|={len(cyc)} zero in C_seed={any(not y.any() for y in cyc)} codes={len(codes)} contains e_p+e_(p+D)={hasD} {'OK' if len(codes)==8 and hasD else 'FAIL'}", flush=True)
