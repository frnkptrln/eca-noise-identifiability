"""Reads the outputs of g1v (out/g1/g1v_RULE_N.{txt,cyc}) and checks the computed claims of
proofs_open_c against them.  Expected values are typed from the statements of the documents
(README.md, PROOF_26.md, PROOF_122.md, PROOF_94.md, COMPUTED_22_37_45_73.md), not from their output files.

Theorem A (paper, thm:A) and Lemma lem:kzero are used to read k* off G1 when G1 has exactly one closed class:
k* = 0 iff the states of the cycles of K contain all eight codes.

usage: python3 analyze_g1.py  > out/g1_checks.txt   (also writes out/g1_tables.md)
"""
import os, struct, math, gzip
from collections import Counter

D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "g1")
REC = struct.Struct("<IIIIBBBBi")
F_ZERO, F_ONE, F_CB, F_W, F_SOME111, F_ALL101, F_SOME101, F_DOM_ALL, F_DOM_SOME, F_EO_ALL, F_EO_SOME, F_011_100, F_CHI_CONST, F_DOUBLED_ALL, F_CLOSED = [1 << k for k in range(15)]
CODE = ["000", "001", "010", "011", "100", "101", "110", "111"]


def codestr(mask):
    return ", ".join(CODE[c] for c in range(8) if mask >> c & 1) or "none"


def load(rule, n):
    p = os.path.join(D, f"g1v_{rule}_{n}")
    if not os.path.exists(p + ".txt"):
        return None
    d = {"closedclasses": []}
    for line in open(p + ".txt"):
        q = line.split()
        if q[0] == "closedclass":
            d["closedclasses"].append(dict(size=int(q[3]), codes=int(q[5]), zero=int(q[7]), one=int(q[9]), cb=int(q[11]), w=int(q[13]), some111=int(q[15])))
        elif len(q) >= 2:
            try:
                d[q[0]] = int(q[1])
            except ValueError:
                d[q[0]] = " ".join(q[1:])
    raw = open(p + ".cyc", "rb").read() if os.path.exists(p + ".cyc") else gzip.open(p + ".cyc.gz", "rb").read()
    d["cyc"] = [REC.unpack_from(raw, k * REC.size) for k in range(len(raw) // REC.size)]
    return d


def unique_K(d):
    """members of the unique closed class (list of records) or None"""
    if d["closed"] != 1:
        return None
    return [r for r in d["cyc"] if r[3] & F_CLOSED]


def kstar_g1(d):
    K = unique_K(d)
    if K is None:
        return None
    cu = 0
    for r in K:
        cu |= r[4]
    return 0 if cu == 255 else ">=1"


def missing(d):
    K = unique_K(d)
    cu = 0
    for r in K:
        cu |= r[4]
    return 255 & ~cu


results = []


def check(name, ok, detail=""):
    results.append((name, ok, detail))
    print(("PASS " if ok else "FAIL ") + name + ((" -- " + detail) if detail else ""))


def is_pow2(n):
    return n & (n - 1) == 0


tables = []

# ------------------------------------------------------------------------------------------ rule 94
print("=== rule 94: Corollary R (cycles without 101 in K), n = 8..30, 3 not dividing n")
rows = []
for n in range(5, 31):
    d = load(94, n)
    if d is None:
        continue
    if d["mixed101"] != 0:
        check(f"94 n={n}: no cycle mixes states with and without 101", False)
    if n % 3 == 0:
        continue
    K = unique_K(d)
    if K is None:
        check(f"94 n={n}: unique closed class", False, f"closed = {d['closed']}")
        continue
    no101 = [r for r in K if not (r[3] & F_SOME101)]
    allno101 = [r for r in d["cyc"] if not (r[3] & F_SOME101)]
    cnt = len(no101)
    if n >= 8:
        if n % 6 == 2 and not is_pow2(n):
            pred = n // 2
        elif is_pow2(n) and int(math.log2(n)) % 2 == 1:
            pred = 1
        else:
            pred = 0
        ok = cnt == pred
        dbl = all((r[3] & F_DOUBLED_ALL) and r[0] != 0 for r in no101) if (n % 6 == 2 and not is_pow2(n)) else True
        check(f"94 n={n}: cycles without 101 in K = {cnt}, Corollary R predicts {pred}" + ("; all are cycles of non-zero doubled words" if n % 6 == 2 and not is_pow2(n) else ""), ok and dbl)
    rows.append((n, d["cycles"], d["closed"], len(K), len(allno101), cnt))
tables.append("### Rule 94, 3 not dividing n: cycles without 101 (empty frozen set) and how many lie in K\n\n| n | cycles | closed classes | size of K | cycles without 101 | of these in K |\n|---|---|---|---|---|---|\n" +
              "\n".join(f"| {a} | {b} | {c} | {e} | {f} | {g} |" for a, b, c, e, f, g in rows))

# rule 94, 3 not dividing n, n = 5..30: unique closed class with all eight codes (k* = 0, thm 3.43(ii), Corollary S)
k0_94 = []
for n in range(5, 31):
    if n % 3 == 0:
        continue
    d = load(94, n)
    if d is not None and kstar_g1(d) == 0:
        k0_94.append(n)
check(f"94: k* = 0 (one closed class carrying all codes) at every n = 5..30 with 3 not dividing n: {len(k0_94)} of 17", len(k0_94) == 17)
d4 = load(94, 4)
check(f"94 n=4: one closed class of size 2 with codes {codestr(d4['closedclasses'][0]['codes'])} (Proposition S4)", d4["closed"] == 1 and d4["closedclasses"][0]["size"] == 2 and d4["closedclasses"][0]["codes"] == (1 << 2 | 1 << 5))
d3 = load(94, 3)
check(f"94 n=3: one closed class, the cycle {{000}} (Proposition S3)", d3["closed"] == 1 and d3["closedclasses"][0]["size"] == 1 and d3["closedclasses"][0]["zero"] == 1)

# rule 94 at 3 | n: three closed classes (crystal phases) -- consistency with 94:thm:main(i)
for n in range(6, 31, 3):
    d = load(94, n)
    if d is None:
        continue
    cl = d["closedclasses"]
    ok = d["closed"] == 3 and all(c["size"] == 1 and c["codes"] == (1 << 3 | 1 << 5 | 1 << 6) for c in cl)
    check(f"94 n={n} (3|n): exactly three closed classes, singletons with codes 011, 101, 110 (thm 3.43(i))", ok)

# ------------------------------------------------------------------------------------------ rule 26
print("\n=== rule 26, even n = 6..30 (Table A, C26.5, C26.6)")
TA = {  # n: (cycles, EO, domain, with111, chi spectrum, inK (None: K={0}), edges no111->111)
    6: (7, 4, 3, 0, {}, 0, 0), 8: (10, 1, 8, 1, {4: 1}, None, 8), 10: (19, 6, 12, 1, {6: 1}, 0, 0),
    12: (64, 10, 54, 0, {}, 0, 0), 14: (76, 10, 64, 2, {6: 2}, 2, 4), 16: (552, 1, 548, 3, {8: 3}, None, 0),
    18: (567, 40, 526, 1, {10: 1}, 0, 0), 20: (2816, 46, 2766, 4, {8: 3, 12: 1}, 3, 8),
    22: (3695, 34, 3648, 13, {6: 3, 10: 10}, 2, 4), 24: (33606, 70, 33524, 12, {8: 2, 12: 10}, 0, 0),
    26: (28748, 66, 28672, 10, {10: 5, 14: 5}, 4, 4), 28: (164709, 298, 164388, 23, {12: 22, 16: 1}, 0, 0),
    30: (235767, 1112, 234612, 43, {14: 42, 18: 1}, 0, 0)}
rows = []
for n in range(4, 31, 2):
    d = load(26, n)
    if d is None:
        continue
    cyc = d["cyc"]
    eo = [r for r in cyc if r[3] & F_EO_ALL]
    dom = [r for r in cyc if r[3] & F_DOM_ALL]
    w111 = [r for r in cyc if r[3] & F_SOME111]
    other = [r for r in cyc if not (r[3] & (F_EO_ALL | F_DOM_ALL | F_SOME111))]
    overlap = [r for r in cyc if bool(r[3] & F_SOME111) + bool(r[3] & F_DOM_ALL) + bool(r[3] & F_EO_ALL) > 1]
    spec = dict(sorted(Counter(r[6] for r in w111).items()))
    K = unique_K(d)
    inK = None if (is_pow2(n)) else (len([r for r in w111 if r[3] & F_CLOSED]) if K is not None else "several closed classes")
    chiK = dict(sorted(Counter(r[6] for r in w111 if r[3] & F_CLOSED).items()))
    bound = 2 * (n // 6) + 2
    crit = all(r[6] > bound for r in w111)
    no111_inK = all((r[3] & F_CLOSED) for r in cyc if not (r[3] & F_SOME111)) if not is_pow2(n) else None
    kst = kstar_g1(d)
    rows.append((n, n % 6, d["cycles"], len(eo), len(dom), len(w111), spec, inK, chiK, d.get("edges_no111_to_111"),
                 d.get("edges_no111_to_111_from_domain"), d.get("edges_no111_to_111_from_EO"), d.get("edges_no111_to_111_from_other"),
                 bound, crit, d["closed"], kst, d.get("flips_no111_to_111"), d.get("flips_no111_to_111_create111_at_once"),
                 d.get("chi_viol"), d.get("maxchirise"), d.get("mixedDom"), d.get("chi_nonconst"), len(other), len(overlap), no111_inK))
    if n in TA:
        c, e, dm, w, sp, ik, ed = TA[n]
        check(f"26 n={n}: cycles/EO/domain/with111 = {d['cycles']}/{len(eo)}/{len(dom)}/{len(w111)} (Table A {c}/{e}/{dm}/{w})", (d['cycles'], len(eo), len(dom), len(w111)) == (c, e, dm, w))
        check(f"26 n={n}: chi spectrum of the cycles with 111 {spec} (Table A {sp})", spec == sp)
        if ik is None:
            check(f"26 n={n}: K = {{0}} (power of two)", d["closed"] == 1 and K is not None and len(K) == 1 and (K[0][3] & F_ZERO))
        else:
            check(f"26 n={n}: cycles with 111 in K = {inK} (Table A {ik})", inK == ik)
        check(f"26 n={n}: edges from cycles without 111 into cycles with 111 = {d.get('edges_no111_to_111')} (Table A {ed}), all from domain cycles",
              d.get("edges_no111_to_111") == ed and d.get("edges_no111_to_111_from_EO") == 0 and d.get("edges_no111_to_111_from_other") == 0)
        check(f"26 n={n}: every cycle is EO, domain or contains 111, exactly one of them; no mixed domain/non-domain cycle; chi constant on cycles", len(other) == 0 and len(overlap) == 0 and d.get("mixedDom") == 0 and d.get("chi_nonconst") == 0)
        check(f"26 n={n}: chi rises by at most 2 along every G1 edge (Lemma 26.4, first sentence)", d.get("chi_viol") == 0, f"max rise {d.get('maxchirise')}")
        if not is_pow2(n):
            check(f"26 n={n}: one closed class, every cycle without 111 in K (Prop 5.9)", d["closed"] == 1 and no111_inK)
tables.append("### Rule 26, even n: exhaustive G1 (own code `g1v.c`)\n\n| n | n mod 6 | cycles | in E u O | domain | with 111 | chi on cycles with 111 | with 111 in K | chi of those in K | edges no-111 -> 111 (from domain / E u O / other) | 2 floor(n/6)+2 | chi criterion holds | closed classes | k* by Theorem A | flips no-111 -> 111 (of which create 111 at once) |\n|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|\n" +
              "\n".join(f"| {r[0]} | {r[1]} | {r[2]} | {r[3]} | {r[4]} | {r[5]} | {r[6]} | {r[7] if r[7] is not None else '(K = {0})'} | {r[8]} | {r[9]} ({r[10]} / {r[11]} / {r[12]}) | {r[13]} | {r[14]} | {r[15]} | {r[16]} | {r[17]} ({r[18]}) |" for r in rows))

# C26.5: k* = 0 exactly at 14, 20, 22, 26 among even non-powers of two n <= 30
zero_at = [r[0] for r in rows if not is_pow2(r[0]) and r[0] >= 6 and r[16] == 0]
check(f"26 C26.5: even n <= 30 not powers of two with a cycle with 111 in K (k* = 0): {zero_at} (claimed [14, 20, 22, 26])", zero_at == [14, 20, 22, 26])
# C26.6: chi criterion holds at 6, 12, 10, 16, 18, 28, 30; fails at 24
holds = [r[0] for r in rows if r[0] >= 6 and r[14]]
check(f"26 C26.6: chi criterion (all cycles with 111 have chi > 2 floor(n/6) + 2) holds exactly at {holds} (claimed 6, 10, 12, 16, 18, 28, 30)", holds == [6, 10, 12, 16, 18, 28, 30])
# n = 16: Lemma 26.4 then gives k_111 = 2 = k*
r16 = [r for r in rows if r[0] == 16][0]
check("26 n=16: chi criterion holds (so k* = 2 by Lemma 26.4)", r16[14])

print("\n=== rule 26, odd n (PROOF_26 Section 4, 'Odd n')")
rows26o = []
for n in range(5, 31, 2):
    d = load(26, n)
    if d is None:
        continue
    K = unique_K(d)
    has111 = None if K is None else any(r[3] & F_SOME111 for r in K)
    rows26o.append((n, d["cycles"], d["closed"], len(K) if K else None, has111, kstar_g1(d)))
for n, exp in [(23, True), (25, False), (27, False), (29, True)]:
    r = [x for x in rows26o if x[0] == n][0]
    check(f"26 odd n={n}: one closed class, 111 on it: {r[4]} (claimed {exp})", r[2] == 1 and r[4] == exp)
odd_k0 = [r[0] for r in rows26o if r[5] == 0]
check(f"26 odd n <= 29: k* = 0 exactly at n = 2 (mod 3): {odd_k0}", all((n % 3 == 2) == (n in odd_k0) for n, *_ in rows26o))
tables.append("### Rule 26, odd n\n\n| n | cycles | closed classes | size of K | 111 on K | k* by Theorem A |\n|---|---|---|---|---|---|\n" + "\n".join(f"| {a} | {b} | {c} | {e} | {f} | {g} |" for a, b, c, e, f, g in rows26o))

# ------------------------------------------------------------------------------------------ rule 122
print("\n=== rule 122")
viol1 = []
violflip = []
rows122 = []
for n in range(3, 31):
    d = load(122, n)
    if d is None:
        continue
    for r in d["cyc"]:
        fl = r[3]
        special = (fl & F_ZERO) or (fl & F_CB) or (fl & F_W)
        if not special and not (fl & F_011_100):
            viol1.append((n, r[0]))
        if fl & F_W:
            if r[4] != (1 << 3 | 1 << 7 | 1 << 6 | 1 << 5):
                viol1.append((n, r[0], "W codes"))
            if r[5] != 255 & ~1:
                violflip.append((n, r[0], "W flips", r[5]))
        elif fl & F_ZERO:
            if r[5] != (1 << 0 | 1 << 1 | 1 << 2 | 1 << 4):
                violflip.append((n, r[0], "zero flips", r[5]))
        else:
            if r[5] != 255:
                violflip.append((n, r[0], r[5]))
    K = unique_K(d)
    nw = sum(1 for r in d["cyc"] if r[3] & F_W)
    if K is not None:
        zeroK = any(r[3] & F_ZERO for r in K)
        cbK = any(r[3] & F_CB for r in K) if n % 2 == 0 else None
        mis = missing(d)
        ks = kstar_g1(d)
    else:
        zeroK = cbK = mis = ks = None
    rows122.append((n, d["cycles"], d["closed"], len(K) if K else None, zeroK, cbK, mis, ks, nw))
check(f"122 Lemma 122.1, n = 3..30: every cycle other than {{0}}, CB, W-cycles has a state with 011 and 100; W-cycles carry exactly 011, 111, 110, 101", not viol1, str(viol1[:5]))
check(f"122 Theorem 122.3(a) cycle by cycle, n = 3..30: codes on states and single flips: all 8 except {{0}} (000,001,010,100) and W-cycles (all but 000)", not violflip, str(violflip[:5]))
W_ok = all((r[8] == 2) == (r[0] % 4 == 0) and (r[8] in (0, 2)) for r in rows122)
check("122: exactly two W-cycles when 4 | n, none otherwise (n = 3..30)", W_ok)
exp122 = {23: (509, 1, 230, False, None, 1 << 2, ">=1"), 24: (641, 1, 132, True, True, 0, 0), 25: (899, 1, 244, True, None, 1 << 2, ">=1"),
          26: (1506, 1, 1363, True, True, 0, 0), 27: (2332, 1, 1837, True, None, 1 << 2, ">=1"), 28: (3682, 1, 2371, True, True, 0, 0),
          29: (4564, 1, 2418, True, None, 1 << 2, ">=1"), 30: (5198, 1, 2, True, True, (1 << 1 | 1 << 3 | 1 << 4 | 1 << 6 | 1 << 7), ">=1")}
for n, e in exp122.items():
    r = [x for x in rows122 if x[0] == n][0]
    check(f"122 n={n}: cycles {r[1]}, closed {r[2]}, |K| {r[3]}, 0 in K {r[4]}, CB in K {r[5]}, missing {codestr(r[6]) if r[6] is not None else None} (C122.4 table)",
          (r[1], r[2], r[3], r[4], r[5], r[6], r[7]) == e)
evens = [r for r in rows122 if r[0] % 2 == 0 and r[0] >= 4]
cb_not = [r[0] for r in evens if r[5] is False]
k0 = [r[0] for r in evens if r[7] == 0]
uniq = all(r[2] == 1 for r in evens)
check(f"122 C122.5: even n = 4..30 all have one closed class: {uniq}; CB not in K at {cb_not} (claimed [10, 18]); k* = 0 at {k0} (claimed [8, 12, 16, 20, 22, 24, 26, 28])",
      uniq and cb_not == [10, 18] and k0 == [8, 12, 16, 20, 22, 24, 26, 28])
odd_one = all(r[2] == 1 for r in rows122 if r[0] % 2 == 1)
odd_miss = all(r[6] is not None and (r[6] >> 2 & 1) for r in rows122 if r[0] % 2 == 1)
check(f"122 odd n = 3..29: one closed class at every odd n ({odd_one}); 010 missing on K at every odd n ({odd_miss})", odd_one and odd_miss)
tables.append("### Rule 122\n\n| n | cycles | closed classes | size of K | {0} in K | CB in K | codes missing on K | k* by Theorem A | W-cycles |\n|---|---|---|---|---|---|---|---|---|\n" +
              "\n".join(f"| {a} | {b} | {c} | {e} | {f} | {g if g is not None else '-'} | {codestr(h) if h is not None else '-'} | {i} | {j} |" for a, b, c, e, f, g, h, i, j in rows122))

# ------------------------------------------------------------------------------------------ rule 22
print("\n=== rule 22")
rows22 = []
for n in range(3, 31):
    d = load(22, n)
    if d is None:
        continue
    K = unique_K(d)
    Rn = d["unreach0"] == 0
    zero_alone = bool(K is not None and len(K) == 1 and (K[0][3] & F_ZERO))
    rows22.append((n, d["cycles"], d["closed"], len(K) if K else None, d["maxdist0"], Rn, zero_alone, missing(d) if K else None))
check("22: R(n) holds for every n = 3..30", all(r[5] for r in rows22))
check("22: every cycle at G1 distance <= 2 from {0}, n = 3..30", all(r[4] <= 2 for r in rows22), str([(r[0], r[4]) for r in rows22 if r[4] > 2]))
za = [r[0] for r in rows22 if r[6]]
check(f"22: zero selected alone exactly at {za} (claimed [3, 4, 5, 6, 7, 8, 14, 15, 16, 30])", za == [3, 4, 5, 6, 7, 8, 14, 15, 16, 30])
oth = [r[0] for r in rows22 if not r[6] and r[7] != 0]
check(f"22: at the other n of 3..30 the closed class carries all eight codes (exceptions: {oth})", not oth)
exp22 = {23: (95, 49, 2, 0), 24: (163, 155, 2, 0), 25: (132, 107, 1, 0), 26: (208, 115, 1, 0), 27: (317, 92, 1, 0), 28: (543, 523, 2, 0), 29: (672, 61, 1, 0), 30: (945, 1, 1, 254)}
for n, e in exp22.items():
    r = [x for x in rows22 if x[0] == n][0]
    check(f"22 n={n}: cycles {r[1]}, |K| {r[3]}, max distance {r[4]}, missing {codestr(r[7])}", (r[1], r[3], r[4], r[7]) == e)
tables.append("### Rule 22\n\n| n | cycles | closed classes | size of K | largest G1 distance to {0} | R(n) | {0} selected alone | codes missing on K |\n|---|---|---|---|---|---|---|---|\n" +
              "\n".join(f"| {a} | {b} | {c} | {e} | {f} | {g} | {h} | {codestr(i) if i is not None else '-'} |" for a, b, c, e, f, g, h, i in rows22))

# ------------------------------------------------------------------------------------------ classes 37, 45, 73


def uniform2_inK(d):
    K = unique_K(d)
    return any((r[3] & F_ZERO) and (r[3] & F_ONE) for r in K)


def generic_rows(rule, ns):
    out = []
    for n in ns:
        d = load(rule, n)
        if d is None:
            continue
        K = unique_K(d)
        out.append((n, d["cycles"], d["periodic"], d["closed"], len(K) if K else None, uniform2_inK(d) if K else None, missing(d) if K else None, kstar_g1(d)))
    return out


print("\n=== rule 37")
r37 = generic_rows(37, range(3, 31))
for r in r37:
    n = r[0]
    if n < 8:
        continue
    exp0 = n % 6 in (0, 5)
    ok = r[3] == 1 and ((r[7] == 0) == exp0) and (exp0 or r[6] == (1 << 2 | 1 << 5))
    check(f"37 n={n}: k* = {r[7]}, missing {codestr(r[6])} (claim: k* = 0 iff n = 0, 5 mod 6, else exactly 010, 101 missing)", ok)
check("37: uniform 2-cycle outside K at every n = 23..30", all(r[5] is False for r in r37 if 23 <= r[0] <= 30))
exp37 = {23: (3293, 3085), 24: (4870, 4638), 25: (7076, 3325), 26: (10388, 5694), 27: (15249, 9414), 28: (22329, 1155), 29: (32679, 24065), 30: (47861, 37507)}
for n, e in exp37.items():
    r = [x for x in r37 if x[0] == n][0]
    check(f"37 n={n}: cycles {r[1]}, |K| {r[4]} (table {e})", (r[1], r[4]) == e)

print("\n=== rule 45")
r45 = generic_rows(45, range(3, 31))
for r in r45:
    n = r[0]
    if n >= 9:
        check(f"45 n={n}: one closed class, k* = {r[7]} (claim 0)", r[3] == 1 and r[7] == 0)
    if n == 8:
        check(f"45 n=8: k* >= 1 (claim)", r[7] == ">=1", f"closed {r[3]}, missing {codestr(r[6]) if r[6] is not None else None}")
u45 = {r[0]: r[5] for r in r45}
check(f"45: uniform 2-cycle in K at 24 ({u45.get(24)}), not at 26, 28, 30 ({u45.get(26)}, {u45.get(28)}, {u45.get(30)}), not at 18 ({u45.get(18)}), at 22 ({u45.get(22)})",
      u45.get(24) is True and u45.get(26) is False and u45.get(28) is False and u45.get(30) is False and u45.get(18) is False and u45.get(22) is True)
exp45 = {24: (4411, 4409), 26: (1353, 1348), 28: (6127, 6124), 30: (23528, 23525)}
for n, e in exp45.items():
    r = [x for x in r45 if x[0] == n]
    if r:
        r = r[0]
        check(f"45 n={n}: cycles {r[1]}, |K| {r[4]}, periodic states {r[2]} (table {e})", (r[1], r[4]) == e)

print("\n=== rule 73")
r73 = generic_rows(73, range(3, 31))
for r in r73:
    n = r[0]
    if n >= 10:
        check(f"73 n={n}: one closed class, k* = {r[7]} (claim 0)", r[3] == 1 and r[7] == 0)
    if n == 9:
        check(f"73 n=9: missing code on K = {codestr(r[6])} (claim 111)", r[3] == 1 and r[6] == 1 << 7)
    if n == 8:
        check(f"73 n=8: k* = {r[7]} (claim: k* = 0, since k* >= 1 only at 4, 6, 9)", r[3] == 1 and r[7] == 0)
out73 = [r[0] for r in r73 if 9 <= r[0] <= 30 and r[5] is False]
check(f"73: uniform 2-cycle outside K exactly at {out73} among n = 9..30 (claimed [9, 22, 23, 30])", out73 == [9, 22, 23, 30])
exp73 = {23: (22035, 22034), 24: (34354, 34110), 25: (52908, 52858), 26: (87075, 87075), 27: (139216, 139216), 28: (221105, 221101), 29: (353018, 352380), 30: (570829, 570718)}
for n, e in exp73.items():
    r = [x for x in r73 if x[0] == n][0]
    check(f"73 n={n}: cycles {r[1]}, |K| {r[4]} (table {e})", (r[1], r[4]) == e)

for rule, rr in ((37, r37), (45, r45), (73, r73)):
    tables.append(f"### Rule {rule}\n\n| n | cycles | periodic states | closed classes | size of K | uniform 2-cycle in K | codes missing on K | k* by Theorem A |\n|---|---|---|---|---|---|---|---|\n" +
                  "\n".join(f"| {a} | {b} | {c} | {e} | {f} | {g} | {codestr(h) if h is not None else '-'} | {i} |" for a, b, c, e, f, g, h, i in rr))

# COMPUTED_22_37_45_73.md, Method: "At every (rule, n) of this file G1 has exactly one closed class K"
multi = [(rule, n) for rule, ns in ((22, range(3, 31)), (37, range(8, 31)), (45, range(8, 31)), (73, range(8, 31))) for n in ns
         if load(rule, n) is not None and load(rule, n)["closed"] != 1]
check(f"COMPUTED file: exactly one closed class at every computed (rule, n) (22: n=3..30; 37, 45, 73: n=8..30); exceptions {multi}", not multi)

nf = sum(1 for _, ok, _ in results if not ok)
print(f"\n{len(results)} checks, {nf} FAIL")
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "g1_tables.md"), "w").write("# Tables from the own G1 computation (g1v.c)\n\n" + "\n\n".join(tables) + "\n")
