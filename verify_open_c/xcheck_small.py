"""Second, independent implementation (numpy + scipy) of the one-flip graph for small n,
used only to test g1v.c.  Compares: number of periodic states, cycles, edges, closed classes
(sizes, union of codes), per-cycle codes, G1 distance to {0}.

usage: python3 xcheck_small.py OUTDIR rule:n [rule:n ...]
"""
import sys, os, struct, gzip
import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import connected_components

REC = struct.Struct("<IIIIBBBBi")


def fmap(rule, n):
    N = 1 << n
    x = np.arange(N, dtype=np.int64)
    out = np.zeros(N, dtype=np.int64)
    for i in range(n):
        a = (x >> ((i - 1) % n)) & 1
        b = (x >> i) & 1
        c = (x >> ((i + 1) % n)) & 1
        code = 4 * a + 2 * b + c
        bit = (rule >> code) & 1
        out |= bit << i
    return out


def codes_of(states, n):
    m = np.zeros(len(states), dtype=np.int64)
    for i in range(n):
        a = (states >> ((i - 1) % n)) & 1
        b = (states >> i) & 1
        c = (states >> ((i + 1) % n)) & 1
        m |= 1 << (4 * a + 2 * b + c)
    return m


def analyse(rule, n):
    N = 1 << n
    F = fmap(rule, n)
    # periodic states: image of F^(2^n) -- iterate the image set until stable
    img = np.ones(N, dtype=bool)
    while True:
        new = np.zeros(N, dtype=bool)
        new[F[img]] = True
        if (new == img).all():
            break
        img = new
    per = np.nonzero(img)[0]
    # terminal state: F^(2^k) by pointer doubling until it lands in the periodic set for all
    T = F.copy()
    for _ in range(n + 2):
        T = T[T]
    assert img[T].all()
    # cycle id: least state of the cycle
    cid = np.full(N, -1, dtype=np.int64)
    cyc_min = {}
    for s in per:
        if cid[s] >= 0:
            continue
        orbit = [s]
        z = F[s]
        while z != s:
            orbit.append(z)
            z = F[z]
        mn = min(orbit)
        for z in orbit:
            cid[z] = mn
    term = cid[T]
    reps = np.unique(cid[per])
    idx = {r: i for i, r in enumerate(reps)}
    m = len(reps)
    # edges
    src, dst = [], []
    for j in range(n):
        t = term[per ^ (1 << j)]
        s = cid[per]
        mask = t != s
        src.append(s[mask]); dst.append(t[mask])
    src = np.concatenate(src); dst = np.concatenate(dst)
    si = np.array([idx[v] for v in src], dtype=np.int64) if len(src) else np.zeros(0, dtype=np.int64)
    di = np.array([idx[v] for v in dst], dtype=np.int64) if len(dst) else np.zeros(0, dtype=np.int64)
    pairs = np.unique(si * m + di) if len(si) else np.zeros(0, dtype=np.int64)
    si, di = pairs // m, pairs % m
    A = csr_matrix((np.ones(len(si)), (si, di)), shape=(m, m))
    ncomp, lab = connected_components(A, directed=True, connection="strong")
    closed = np.ones(ncomp, dtype=bool)
    for a, b in zip(si, di):
        if lab[a] != lab[b]:
            closed[lab[a]] = False
    # codes per cycle
    cm = codes_of(per, n)
    ccodes = np.zeros(m, dtype=np.int64)
    for s, c in zip(cid[per], cm):
        ccodes[idx[s]] |= c
    classes = []
    for k in range(ncomp):
        if closed[k]:
            mem = np.nonzero(lab == k)[0]
            cu = 0
            for v in mem:
                cu |= int(ccodes[v])
            classes.append((len(mem), cu))
    # distance to {0}
    dist = None
    if img[0]:
        z = idx[cid[0]]
        rev = {}
        for a, b in zip(si, di):
            rev.setdefault(b, []).append(a)
        dist = {z: 0}
        frontier = [z]
        while frontier:
            nxt = []
            for u in frontier:
                for w in rev.get(u, []):
                    if w not in dist:
                        dist[w] = dist[u] + 1
                        nxt.append(w)
            frontier = nxt
    return dict(periodic=len(per), cycles=m, edges=len(si), closed=sorted(classes),
                ccodes=sorted(int(c) for c in ccodes), reps=reps,
                maxdist=(max(dist.values()) if dist else -1), unreach=(m - len(dist) if dist else -1))


def read_g1v(prefix):
    d = {}
    cls = []
    for line in open(prefix + ".txt"):
        p = line.split()
        if p[0] == "closedclass":
            cls.append((int(p[3]), int(p[5])))
        elif len(p) == 2:
            try:
                d[p[0]] = int(p[1])
            except ValueError:
                d[p[0]] = p[1]
    raw = open(prefix + ".cyc", "rb").read() if os.path.exists(prefix + ".cyc") else gzip.open(prefix + ".cyc.gz", "rb").read()
    recs = [REC.unpack_from(raw, k * REC.size) for k in range(len(raw) // REC.size)]
    d["closedlist"] = sorted(cls)
    d["ccodes"] = sorted(r[4] for r in recs)
    return d


if __name__ == "__main__":
    outdir = sys.argv[1]
    bad = 0
    for spec in sys.argv[2:]:
        rule, n = map(int, spec.split(":"))
        a = analyse(rule, n)
        g = read_g1v(os.path.join(outdir, f"g1v_{rule}_{n}"))
        checks = {
            "periodic": (a["periodic"], g["periodic"]),
            "cycles": (a["cycles"], g["cycles"]),
            "edges": (a["edges"], g["edges"]),
            "closed": (a["closed"], g["closedlist"]),
            "ccodes": (a["ccodes"], g["ccodes"]),
            "maxdist0": (a["maxdist"], g["maxdist0"]),
            "unreach0": (a["unreach"], g["unreach0"] if g["zero_cycle"] >= 0 else -1),
        }
        ok = all(x == y for x, y in checks.values())
        bad += not ok
        print(f"rule {rule} n {n}: {'AGREE' if ok else 'DISAGREE'}  periodic {a['periodic']} cycles {a['cycles']} "
              f"edges {a['edges']} closed classes (size, codes) {a['closed'][:4]}")
        if not ok:
            for k, (x, y) in checks.items():
                if x != y:
                    print("   ", k, "python:", x if k != "ccodes" else len(x), " g1v:", y if k != "ccodes" else len(y))
    print("ALL AGREE" if bad == 0 else f"{bad} DISAGREEMENTS")
