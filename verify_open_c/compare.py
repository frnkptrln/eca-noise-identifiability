"""Comparison, done after all own computations:
  (a) own G1 results against data/ring_size/mechanisms.csv (repository data; n = 8..22, seven rules):
      cycles, number of closed classes, number of selected cycles (= |K| when K is unique), k* = 0 or not
  (b) own G1 results against the author's out/g1/g1_RULE_N.txt (cycles, periodic states, edges, SCCs, closed classes,
      size and codes of each closed class)
usage: python3 compare.py > out/compare.txt
"""
import csv, os, re, struct

ME = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "g1")
AU = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "proofs_open_c", "out", "g1")
MECH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", "ring_size", "mechanisms.csv")
REC = struct.Struct("<IIIIBBBBi")
F_CLOSED = 1 << 14


def mine(rule, n):
    p = os.path.join(ME, f"g1v_{rule}_{n}")
    if not os.path.exists(p + ".txt"):
        return None
    d = {"cls": []}
    for line in open(p + ".txt"):
        q = line.split()
        if q[0] == "closedclass":
            d["cls"].append((int(q[3]), int(q[5])))
        elif len(q) == 2:
            try:
                d[q[0]] = int(q[1])
            except ValueError:
                pass
    return d


rules = [22, 26, 37, 45, 73, 94, 122]
# (a)
rows = list(csv.DictReader(open(MECH)))
na = 0
bad = []
noclosed = []
for r in rows:
    rule, n = int(r["rule"]), int(r["n"])
    if rule not in rules:
        continue
    d = mine(rule, n)
    if d is None:
        continue
    na += 1
    my_k0 = None
    if d["closed"] == 1:
        my_k0 = d["cls"][0][1] == 255
    gc = int(float(r["g1_closed"])) if r["g1_closed"] not in ("", None) else None
    ok = int(r["cycles"]) == d["cycles"] and (gc is None or gc == d["closed"])
    if gc is None:
        noclosed.append((rule, n))
    if d["closed"] == 1:
        ok = ok and int(r["n_selected"]) == d["cls"][0][0] and ((int(r["kstar"]) == 0) == my_k0)
    if not ok:
        bad.append((rule, n, r["cycles"], r["g1_closed"], r["n_selected"], r["kstar"], d["cycles"], d["closed"], d["cls"][:3]))
print(f"(a) mechanisms.csv: {na} rows compared (rules {rules}), disagreements: {len(bad)}; rows without g1_closed (only cycles, n_selected, k* compared): {noclosed}")
for b in bad:
    print("   ", b)

# (b)
nb = 0
badb = []
for rule in rules:
    for n in range(3, 31):
        p = os.path.join(AU, f"g1_{rule}_{n}.txt")
        d = mine(rule, n)
        if not os.path.exists(p) or d is None:
            continue
        a = {}
        acls = []
        for line in open(p):
            line = line.strip()
            m = re.match(r"closed_class_\d+: scc=\d+ size=(\d+) codes=(\S+)", line)
            if m:
                codes = 0 if m.group(2) in ("-", "none") else sum(1 << int(c) for c in m.group(2))
                acls.append((int(m.group(1)), codes))
            elif "=" in line and ":" not in line:
                k, v = line.split("=", 1)
                try:
                    a[k] = int(v)
                except ValueError:
                    pass
        nb += 1
        mine_t = (d["cycles"], d["periodic"], d["edges"], d["sccs"], d["closed"], sorted(d["cls"]))
        au_t = (a.get("cycles"), a.get("periodic_states"), a.get("edges"), a.get("sccs"), a.get("closed_classes"), sorted(acls))
        if mine_t != au_t:
            badb.append((rule, n, mine_t[:5], au_t[:5], mine_t[5][:3], au_t[5][:3]))
print(f"(b) author's out/g1 files: {nb} (rule, n) compared on cycles, periodic states, edges, SCCs, closed classes (sizes, codes); disagreements: {len(badb)}")
for b in badb[:20]:
    print("   ", b)
