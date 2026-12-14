"""Cross-check against the repository's own independent verifier (code/ring_size/verify_mech.py,
function independent; imported read-only, nothing of the repository is modified).

Usage: python3 crosscheck_repo.py [NMAX=9]
For rules 35 and 22 and n = 4..NMAX: cycles, n_selected, gamma_min, k_c, kstar, selected_cover of the
repository's verifier against scripts/direct.py.
"""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", "..", "code", "ring_size"))
sys.dont_write_bytecode = True
import verify_mech
from direct import solve

NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 9
ok_all = True
for rule in (35, 22):
    for n in range(4, NMAX + 1):
        a = verify_mech.independent(rule, n)
        b = solve(rule, n)
        kc = "-".join(str(k) for k in b["kv"])
        good = (a["cycles"] == b["m"] and a["n_selected"] == len(b["sel"]) and a["gamma_min"] == b["gmin"]
                and a["k_c"] == kc and a["kstar"] == b["kstar"])
        ok_all &= good
        print(f"rule {rule} n={n}: repo cycles={a['cycles']} n_selected={a['n_selected']} gamma_min={a['gamma_min']} "
              f"k_c={a['k_c']} kstar={a['kstar']} cover={a['selected_cover']} | here k_v={kc} |Sel|={len(b['sel'])}  {'OK' if good else 'FAIL'}", flush=True)
print("ALL OK" if ok_all else "SOME CHECK FAILED")
