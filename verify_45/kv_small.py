"""kv_small.py -- two independent tests of kv45.c on small rings.
(1) resistances from the full matrix r(x,y) = H(Fx, y) by relaxation over all pairs of states (n <= 7); gamma by exhaustive search over
    all choices of out-edges (m <= 7 cycles).
(2) no resistances and no trees at all: the stationary law of the chain P_eps(y|x) = eps^H (1-eps)^(n-H) by the elimination of
    Grassmann, Taksar and Heyman (no subtraction, so every entry has full relative precision), at two small eps; the slope of
    log nu_v(eps) against log eps is the exponent k_v (paper, Proposition 2.1).
usage: kv_small.py KV45_BINARY NMAX_GTH"""
import itertools, subprocess, sys
import numpy as np
def run(n, dump=False):
    out = subprocess.run([sys.argv[1], str(n)] + (["dump"] if dump else []), capture_output=True, text=True).stdout
    kv = list(map(int, out.split("k_v (000..111) =")[1].split(";")[0].split()))
    return kv, out
def F(x, n):
    y = 0
    for i in range(n):
        v = 4*(x >> ((i-1) % n) & 1) + 2*(x >> i & 1) + (x >> ((i+1) % n) & 1)
        y |= ((45 >> v) & 1) << i
    return y
def codes(x, n): return [4*(x >> ((i-1) % n) & 1) + 2*(x >> i & 1) + (x >> ((i+1) % n) & 1) for i in range(n)]
for n in range(3, 8):
    N = 2**n; f = np.array([F(x, n) for x in range(N)]); pop = np.array([bin(x).count("1") for x in range(N)])
    r = pop[f[:, None] ^ np.arange(N)[None, :]]                     # r(x,y)
    D = np.where(np.eye(N, dtype=bool), 0, r)                       # least resistance of a path x -> y, full relaxation
    while True:
        E = np.minimum(D, np.min(D[:, :, None] + r[None, :, :], axis=1)) if n <= 6 else None
        if E is None:
            E = D.copy()
            for z in range(N): E = np.minimum(E, E[:, z:z+1] + E[z:z+1, :])
        if (E == D).all(): break
        D = E
    kv, out = run(n, True); lines = out[out.index("DUMP"):].split("\n"); m = int(lines[0].split()[1])
    rows = [list(map(int, l.split())) for l in lines[1:m+1]]; rep = [w[m+8] for w in rows]; g = [w[m+9] for w in rows]
    cyc = []
    for c in rep:
        o = [c]
        while f[o[-1]] != c: o.append(int(f[o[-1]]))
        cyc.append(o)
    V = [[0 if i == j else int(D[np.ix_(cyc[i], cyc[j])].min()) for j in range(m)] for i in range(m)]
    assert all(V[i][j] == rows[i][j] for i in range(m) for j in range(m))
    has = [[x for x in range(N) if v in codes(x, n)] for v in range(8)]
    assert all(int(D[np.ix_(cyc[i], has[v])].min()) == rows[i][m+v] for i in range(m) for v in range(8))
    msg = ""
    if m <= 7:
        for root in range(m):
            best = 10**9; oth = [i for i in range(m) if i != root]
            for ch in itertools.product(range(m), repeat=m-1):
                to = dict(zip(oth, ch))
                if any(i == j for i, j in to.items()): continue
                ok = True
                for i in oth:
                    j, s = i, 0
                    while j != root and s <= m: j = to[j]; s += 1
                    if j != root: ok = False; break
                if ok: best = min(best, sum(V[i][j] for i, j in to.items()))
            if m == 1: best = 0
            assert best == g[root]
        msg = ", gamma by exhaustive search over the in-trees"
    print(f"(1) n={n}: V, R from the full matrix agree with kv45 ({m} cycles){msg}", flush=True)
def gth(P):
    A = P.copy(); N = len(A)
    for k in range(N-1, 0, -1):
        A[:k, k] /= A[k, :k].sum(); A[:k, :k] += np.outer(A[:k, k], A[k, :k])
    pi = np.zeros(N); pi[0] = 1
    for k in range(1, N): pi[k] = pi[:k] @ A[:k, k]
    return pi / pi.sum()
for n in range(3, int(sys.argv[2])+1):
    N = 2**n; f = np.array([F(x, n) for x in range(N)]); pop = np.array([bin(x).count("1") for x in range(N)], dtype=np.int16)
    H = pop[f[:, None] ^ np.arange(N)[None, :]]; cnt = np.array([np.bincount(codes(x, n), minlength=8) for x in range(N)])
    nu = []; es = (1e-5, 1e-6)
    for e in es: nu.append(gth(e**H.astype(float) * (1-e)**(n-H)) @ cnt)
    sl = np.log(nu[0]/nu[1]) / np.log(es[0]/es[1]); kv, _ = run(n)
    ok = [int(round(s)) for s in sl] == kv and max(abs(s-round(s)) for s in sl) < 0.02
    print(f"(2) n={n}: exponents of nu_v from the stationary law: " + " ".join(f"{s:.4f}" for s in sl) + ("  = k_v" if ok else f"  kv45: {kv}  DIFFERENT"), flush=True)
