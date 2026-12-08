"""Exhaustive checks of Lemmas 8-12 and of Theorem 35 (PROOF_35.md) on the one-flip graph of rule 35.

Usage: python3 check35_graph.py [NMAX=18]
For every n = 3..NMAX the script recomputes all cycles and the one-flip graph G1 from the definition
(Lemma lem:edge of the paper: C -> C' iff the orbit of a one-cell flip of a state of C ends on C'),
then checks each statement.  It also compares with data/ring_size/mechanisms.csv where that file has the n.
Every line ends in OK or FAIL; the last line is the overall verdict.
"""
import sys, os, csv, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np
from eca import F_table, limit_labels, bits, codes_mask_table, cycle_states, one_flip_graph, closed_classes

RULE = 35
NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 18
ok_all = True


def report(n, name, cond, extra=""):
    global ok_all
    ok_all &= bool(cond)
    print(f"n={n:2d}  {name:66s} {extra:34s} {'OK' if cond else 'FAIL'}", flush=True)


def kappa_of(x, n):
    return sum(1 for i in range(n) if (x >> i) & 1 and not (x >> ((i - 1) % n)) & 1)


def runs(x, n):
    b = [(x >> i) & 1 for i in range(n)]
    starts = [i for i in range(n) if b[i] == 1 and b[i - 1] == 0]
    out = []
    for s in starts:
        p = 0
        while b[(s + p) % n] == 1:
            p += 1
        q = 0
        while b[(s + p + q) % n] == 0:
            q += 1
        out.append((s, p, q))
    return out


def reach(edges, src):
    seen = {src}; st = [src]
    while st:
        v = st.pop()
        for w in edges[v]:
            if w not in seen:
                seen.add(w); st.append(w)
    return seen


def word_to_state(qs, s0, n):
    """W-state with 1-runs of length 1, first at cell s0, followed by zero runs qs."""
    x = 0; s = s0
    for q in qs:
        x |= 1 << (s % n); s += 1 + q
    return x


csvrows = {}
p = os.path.join(HERE, "..", "..", "data", "ring_size", "mechanisms.csv")
if os.path.exists(p):
    for r in csv.DictReader(open(p)):
        if r["rule"] == "35":
            csvrows[int(r["n"])] = r

for n in range(3, NMAX + 1):
    F = F_table(RULE, n); per, lab = limit_labels(F); cm = codes_mask_table(n)
    E = one_flip_graph(F, n, per, lab)
    cyc = sorted(E); m = len(cyc)
    kap = {c: kappa_of(c, n) for c in cyc}
    states = {c: cycle_states(F, c) for c in cyc}
    codes = {c: int(np.bitwise_or.reduce(cm[states[c]])) for c in cyc}
    top = -(-n // 3)                                   # ceil(n/3)
    isW = {c: all(pp == 1 and q <= 2 for _, pp, q in runs(c, n)) and kap[c] > 0 for c in cyc}
    isS = {c: kap[c] > 0 and not (codes[c] >> 5) & 1 for c in cyc}

    # Lemma 8: from every cycle with kappa >= 1 a G1-path leads to a cycle with kappa - 1 (hence to C0)
    good = all(any(kap[d] == kap[c] - 1 for d in reach(E, c)) for c in cyc if kap[c] >= 1)
    report(n, "L8  every cycle with kappa>=1 reaches kappa-1 in G1", good)
    report(n, "L8' every cycle reaches C0 = {0,1}", all(0 in reach(E, c) for c in cyc))
    # Lemma 9: G1-edge to kappa + 1 when 3 kappa < n
    good = all(any(kap[d] == kap[c] + 1 for d in E[c]) for c in cyc if 3 * kap[c] < n)
    report(n, "L9  3 kappa < n: G1-edge to a cycle with kappa+1", good)
    # Lemma 10 / 12: cycles of equal kappa are mutually reachable inside their level
    good10 = good12 = True
    for k in set(kap.values()):
        level = [c for c in cyc if kap[c] == k]
        sub = {c: {d for d in E[c] if kap[d] == k} for c in level}
        conn = all(set(level) == reach(sub, c) for c in level)
        if k >= 1 and 3 * k <= n:
            good10 &= conn
        if 3 * k > n:
            good12 &= conn
    report(n, "L10 S-cycles with equal kappa: strongly connected level", good10)
    report(n, "L12 W-cycles with equal kappa (3 kappa > n): strongly conn. level", good12)
    # Lemma 11 (hop): every W-state with c >= 1, every i with q_i = 2
    good = True; cnt = 0
    for c in cyc:
        if not isW[c] or 3 * kap[c] <= n:
            continue
        for x in states[c]:
            r = runs(x, n); k = len(r)
            for i, (s, pp, q) in enumerate(r):
                if q != 2:
                    continue
                j = next(t for t in range(1, k + 1) if r[(i + t) % k][2] == 1)
                qs = [rr[2] for rr in r]
                qs[i] = 1; qs[(i + j) % k] = 2
                target = word_to_state(qs, r[0][0], n)
                y = x ^ (1 << ((s + 2) % n))
                cnt += 1
                if lab[y] != lab[target] or not per[target]:
                    good = False
    report(n, "L11 hop: flip of last 0 of a block 100 moves the next 10 back", good, f"cases={cnt}")
    # flips of W-states never increase kappa; no G1 edge leaves L = {kappa <= ceil(n/3)}
    L = {c for c in cyc if kap[c] <= top}
    report(n, "T   no G1-edge leaves L = {kappa <= ceil(n/3)}", all(E[c] <= L for c in L))
    cc = closed_classes(E)
    report(n, "T   G1 has exactly one closed class", len(cc) == 1, f"m={m}")
    K = set(cc[0])
    report(n, "T   closed class K = L", K == L, f"|K|={len(K)}")
    notsel = [c for c in cyc if c not in K]
    a0 = 3 * top - n
    report(n, "T   cycles outside K = W-cycles with c >= a0+3",
           all(isW[c] and 3 * kap[c] - n >= a0 + 3 for c in notsel) and
           all(c not in K for c in cyc if isW[c] and 3 * kap[c] - n >= a0 + 3), f"outside={len(notsel)}")
    # number of W-cycles outside K by the necklace formula
    def neck(a, b):
        t = a + b
        return sum(sum(1 for u in range(1, d + 1) if math.gcd(u, d) == 1) * math.comb(t // d, a // d)
                   for d in range(1, t + 1) if a % d == 0 and b % d == 0) // t
    form = sum(neck(a, (n - 2 * a) // 3) for a in range(a0 + 3, n // 2 + 1, 3))
    report(n, "T   #cycles outside K = necklace count", form == len(notsel), f"formula={form}")
    cover = 0
    for c in K:
        cover |= codes[c]
    cov = "".join(str(v) for v in range(8) if cover >> v & 1)
    exp = "01247" if n == 3 else ("0123467" if n % 3 == 0 else "01234567")
    report(n, "T   codes on K", cov == exp, f"codes={cov}")
    # k_101 <= 1 and (n = 3) k_011, k_110 <= 1: a flip of a state of K contains the code
    need = [v for v in range(8) if not cover >> v & 1]
    good = True
    for v in need:
        found = any((int(cm[x ^ (1 << j)]) >> v) & 1 for c in K for x in states[c] for j in range(n))
        good &= found
    report(n, "T   every missing code is contained in a flip of a state of K", good, f"missing={need}")
    if n in csvrows:
        r = csvrows[n]
        kst = 1 if n % 3 == 0 else 0
        good = (int(r["cycles"]) == m and int(r["n_selected"]) == len(K) and r["selected_cover"] == cov
                and int(r["kstar"]) == kst and int(r["gamma_min"]) == m - 1)
        report(n, "CSV mechanisms.csv: cycles, n_selected, cover, kstar, gamma_min", good,
               f"csv: m={r['cycles']} sel={r['n_selected']} k*={r['kstar']}")

# beyond NMAX: the counts of the theorem against the CSV (no enumeration of states)
def neck(a, b):
    t = a + b
    return sum(sum(1 for u in range(1, d + 1) if math.gcd(u, d) == 1) * math.comb(t // d, a // d)
               for d in range(1, t + 1) if a % d == 0 and b % d == 0) // t
for n in sorted(csvrows):
    if n <= NMAX:
        continue
    r = csvrows[n]; top = -(-n // 3); a0 = 3 * top - n
    form = sum(neck(a, (n - 2 * a) // 3) for a in range(a0 + 3, n // 2 + 1, 3))
    good = (int(r["cycles"]) - int(r["n_selected"]) == form and int(r["kstar"]) == (1 if n % 3 == 0 else 0)
            and r["selected_cover"] == ("0123467" if n % 3 == 0 else "01234567"))
    report(n, "CSV only (not enumerated here): #unselected = necklace count, kstar, cover", good,
           f"csv unsel={int(r['cycles']) - int(r['n_selected'])} formula={form}")
print("ALL OK" if ok_all else "SOME CHECK FAILED")
