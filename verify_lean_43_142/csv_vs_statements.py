"""Compare all records of rules 43 and 142 in data/fw_sweep.csv with what Corollary_div, Corollary_ndiv and
Theorem_main assert: k*, the eight k_v (order 000..111), gamma_min = m - 1, and one selected cycle for 4 | n."""
import csv, sys
bad = cnt = 0
for r in csv.DictReader(open(sys.argv[1])):
    if r["rule"] not in ("43", "142"): continue
    n = int(r["n"]); cnt += 1
    kc = [int(t) for t in r["k_c"].split("-")]
    if n % 4 == 0:
        ok = kc == [1,0,1,0,0,1,0,1] and int(r["kstar"]) == 1 and int(r["n_stable"]) == 1
    else:
        ok = kc == [0]*8 and int(r["kstar"]) == 0
    ok = ok and int(r["gamma_min"]) == int(r["cycles"]) - 1
    bad += not ok
    print(("ok   " if ok else "FAIL ") + f"rule {r['rule']:>3} n={n:2d} m={r['cycles']} gmin={r['gamma_min']} n_stable={r['n_stable']} k*={r['kstar']} k_c={r['k_c']}")
print(f"{cnt} records, {bad} disagreements")
