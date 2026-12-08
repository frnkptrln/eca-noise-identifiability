"""Rule 22 from the definitions (no Theorem A): gamma, Sel, k_v, k* for n = 3..NMAX (default 12),
and the statements of PROOF_22.md that can be tested on them.

Usage: python3 check22_direct.py [NMAX=12]
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from direct import solve
from eca import F_table, limit_labels

NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 12
ok_all = True
for n in range(3, NMAX + 1):
    r = solve(22, n)
    F = F_table(22, n); per, lab = limit_labels(F)
    seed_ret = int(lab[1]) == 0
    zero_alone = r["sel"] == [0]
    i0 = r["cycles"].index(0)
    radius0 = min((r["V"][i0][j] for j in range(r["m"]) if j != i0), default=None)
    good = True
    # Lemma 22.1: radius of 0 >= 2 iff the seed returns (when there is another cycle)
    if radius0 is not None:
        good &= (radius0 >= 2) == seed_ret
    # Corollary 22.7(a): zero selected alone -> seed returns
    if zero_alone:
        good &= seed_ret
    # in this range also the converse (uses R(n), computed)
    good &= zero_alone == seed_ret
    # Proposition 22.8: zero selected alone and n >= 8 -> k_v = (0,1,1,1,1,1,1,1)
    if zero_alone and n >= 8:
        good &= r["kv"] == [0, 1, 1, 1, 1, 1, 1, 1]
    if zero_alone:
        good &= r["kstar"] >= 1 and r["kv"][0] == 0
    # Corollary 22.10(b): 4 | n, not a power of two -> k* = 0
    if n % 4 == 0 and n & (n - 1):
        good &= r["kstar"] == 0 and 0 in r["sel"]
    good &= r["gmin"] == r["m"] - 1
    ok_all &= good
    print(f"rule 22 n={n:2d} m={r['m']:3d} gamma_min={r['gmin']:3d} |Sel|={len(r['sel']):3d} zero_selected={int(0 in r['sel'])} "
          f"zero_alone={int(zero_alone)} seed_returns={int(seed_ret)} radius(0)={radius0} k_v={r['kv']} k*={r['kstar']}  {'OK' if good else 'FAIL'}",
          flush=True)
print("ALL OK" if ok_all else "SOME CHECK FAILED")
