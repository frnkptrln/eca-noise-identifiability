"""Theorem 35 against the repository's per-cycle table data/ring_size/rule35_blocks.csv (n = 8..22).

Usage: python3 check35_blocks_csv.py
Each row of the CSV is one cycle of rule 35 (every cycle of rule 35 is invariant under rotation: sigma is
F^2 on S and F^-1 on W), with a representative state ('pattern'), its codes, and whether it is
noise-selected according to the repository's solver.  Checked per row, without enumerating states:
  * the pattern is periodic by Lemma 5 (constant, in S, or in W), and its orbit, followed with the rule,
    closes after 'temporal_period' steps;
  * selected  ==  [ kappa(pattern) <= ceil(n/3) ]                      (Theorem 35.3)
  * has_code5 ==  [ 3 kappa(pattern) > n ]                             (Theorem 35.2 / Lemma 6)
  * for W-patterns outside S the CSV column a equals 3 kappa - n       (Lemma 6)
  * the codes on the cycle, recomputed, equal the CSV column 'codes'.
The completeness of the CSV's list of cycles is not checked here (check35_graph.py compares the number
of cycles for n <= 18).
"""
import os, csv, sys, math

HERE = os.path.dirname(os.path.abspath(__file__))
p = os.path.join(HERE, "..", "..", "data", "ring_size", "rule35_blocks.csv")
rows = list(csv.DictReader(open(p)))
ok_all = True


def step(x):
    n = len(x)
    return tuple(1 if x[i] == 0 and not (x[i - 1] == 1 and x[(i + 1) % n] == 0) else 0 for i in range(n))


def kappa(x):
    return sum(1 for i in range(len(x)) if x[i] == 1 and x[i - 1] == 0)


def c101(x):
    n = len(x)
    return sum(1 for i in range(n) if x[i - 1] == 1 and x[i] == 0 and x[(i + 1) % n] == 1)


def inW(x):
    n = len(x)
    return all(not (x[i] and x[i - 1]) for i in range(n)) and all(x[i - 1] or x[i] or x[(i + 1) % n] for i in range(n))


def codes_of(x):
    n = len(x)
    return {4 * x[i - 1] + 2 * x[i] + x[(i + 1) % n] for i in range(n)}


byn = {}
for r in rows:
    byn.setdefault(int(r["n"]), []).append(r)
for n in sorted(byn):
    top = -(-n // 3); good = True; unsel = 0
    for r in byn[n]:
        x = tuple(int(ch) for ch in r["pattern"])
        assert len(x) == n
        k = kappa(x); const = sum(x) in (0, n)
        S = (not const) and c101(x) == 0; W = inW(x)
        good &= const or S or W
        T = int(r["temporal_period"]); y = x; cs = set()
        for _ in range(T):
            cs |= codes_of(y); y = step(y)
        good &= y == x
        good &= "".join(str(c) for c in sorted(cs)) == r["codes"]
        good &= (r["selected"] == "1") == (k <= top)
        good &= (r["has_code5"] == "1") == (3 * k > n)
        if W and not S:
            good &= int(r["a"]) == 3 * k - n
        unsel += r["selected"] != "1"
    ok_all &= good
    print(f"n={n:2d}  rows={len(byn[n]):4d}  unselected rows={unsel:2d}  every row as in Theorem 35  {'OK' if good else 'FAIL'}", flush=True)
print("ALL OK" if ok_all else "SOME CHECK FAILED")
