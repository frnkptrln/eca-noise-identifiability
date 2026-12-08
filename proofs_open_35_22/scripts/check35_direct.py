"""Theorem 35 against a direct computation from the definitions (no Theorem A), n = 3..NMAX (default 13),
and the transfer to the other rules of the class (49, 59, 115), n = 3..NCLASS (default 11).

Usage: python3 check35_direct.py [NMAX=13] [NCLASS=11]
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from direct import solve
from eca import bits

NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 13
NCLASS = int(sys.argv[2]) if len(sys.argv) > 2 else 11
ok_all = True


def kappa_of(x, n):
    return sum(1 for i in range(n) if (x >> i) & 1 and not (x >> ((i - 1) % n)) & 1)


for n in range(3, NMAX + 1):
    r = solve(35, n)
    top = -(-n // 3)
    L = sorted(c for c in r["cycles"] if kappa_of(c, n) <= top)
    kv_exp = [0] * 8
    if n % 3 == 0:
        kv_exp[5] = 1
    if n == 3:
        kv_exp[3] = kv_exp[6] = 1
    good = (r["sel"] == L and r["gmin"] == r["m"] - 1 and r["kv"] == kv_exp and r["kstar"] == (1 if n % 3 == 0 else 0))
    ok_all &= good
    print(f"rule 35 n={n:2d} m={r['m']:3d} gamma_min={r['gmin']:3d} |Sel|={len(r['sel']):3d} k_v={r['kv']} k*={r['kstar']}"
          f"  Sel = {{kappa <= ceil(n/3)}}, gamma_min = m-1, k_v as in Theorem 35: {'OK' if good else 'FAIL'}", flush=True)

for rule in (49, 59, 115):
    for n in range(3, NCLASS + 1):
        r = solve(rule, n)
        good = r["kstar"] == (1 if n % 3 == 0 else 0)
        ok_all &= good
        print(f"rule {rule:3d} n={n:2d} m={r['m']:3d} k_v={r['kv']} k*={r['kstar']}  k* = [3|n]: {'OK' if good else 'FAIL'}", flush=True)
print("ALL OK" if ok_all else "SOME CHECK FAILED")
