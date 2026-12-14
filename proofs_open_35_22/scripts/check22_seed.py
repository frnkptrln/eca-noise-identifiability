"""Rule 22: the orbit of the single flip e_0.  Checks of Lemmas 22.2-22.6 of PROOF_22.md.

Usage: python3 check22_seed.py [KMAX=13] [NMAX4=160] [CAP=3000000]
 (a) Line lemma 22.2 on Z: y_t = R_t (t even), R_t + R_{t-1} (t odd), R_t the rule-90 orbit; t <= 2^10.
 (b) Lemma 22.3 (ring = line while 2t+1 <= n): every n = 3..200.
 (c) Proposition 22.4: for n = 2^k - 2 (k >= 3), 2^k - 1 (k >= 2), 2^k (k >= 2), k <= KMAX, the orbit of e_0
     reaches 0 at time exactly 2^(k-1).
 (d) Proposition 22.5 (4 | n): seed orbit = R_t / R_t + R_{t-1} on the ring for t <= 4n; and for n not a
     power of two, n <= NMAX4, the orbit enters a cycle that does not contain 0 (Brent, at most CAP steps;
     an n whose cycle is not found within CAP steps is reported as 'not decided', not as a pass).
 (e) Lemma 22.6: for 4 | n, n not a power of two, the cycle of the seed contains all eight codes, and the
     state e_0 + e_D, D = 2^a (n = 2^a m, m odd), lies on it.
 (f) the return set for all n <= 64 by simulation, for the status table.
States are Python integers, bit i = cell i.
"""
import sys

KMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 13
NMAX4 = int(sys.argv[2]) if len(sys.argv) > 2 else 160
CAP = int(sys.argv[3]) if len(sys.argv) > 3 else 3000000
ok_all = True


def report(name, cond, extra=""):
    global ok_all
    ok_all &= bool(cond)
    print(f"{name:76s} {extra:30s} {'OK' if cond else 'FAIL'}", flush=True)


def step22(x, n, full):
    l = ((x << 1) | (x >> (n - 1))) & full
    r = ((x >> 1) | (x << (n - 1))) & full
    return (l ^ x ^ r) & ~(l & x & r) & full


def step90(x, n, full):
    l = ((x << 1) | (x >> (n - 1))) & full
    r = ((x >> 1) | (x << (n - 1))) & full
    return l ^ r


def codes(x, n, full):
    l = ((x << 1) | (x >> (n - 1))) & full
    r = ((x >> 1) | (x << (n - 1))) & full
    m = 0
    for c in range(8):
        a, b, cc = (c >> 2) & 1, (c >> 1) & 1, c & 1
        if (l if a else ~l) & (x if b else ~x) & (r if cc else ~r) & full:
            m |= 1 << c
    return m


# (a) line lemma: a ring so large that nothing wraps is the line
T = 1 << 10
n = 2 * T + 8; full = (1 << n) - 1
y = 1 << (n // 2); R = y; Rprev = 0; good = True
for t in range(1, T + 1):
    y = step22(y, n, full); Rprev, R = R, step90(R, n, full)
    good &= y == (R if t % 2 == 0 else R | Rprev) and (R & Rprev) == 0
report("(a) L22.2 line: y_t = R_t (t even), R_t + R_{t-1} (t odd), t <= 1024", good)

# (b) ring = line while 2t+1 <= n
good = True
for n in range(3, 201):
    full = (1 << n) - 1
    N = 2 * n + 8; fullN = (1 << N) - 1; mid = N // 2
    x = 1; y = 1 << mid
    for t in range(1, (n - 1) // 2 + 1):
        x = step22(x, n, full); y = step22(y, N, fullN)
        fold = 0
        for i in range(-t, t + 1):
            if (y >> (mid + i)) & 1:
                fold |= 1 << (i % n)
        good &= fold == x
report("(b) L22.3 ring orbit = line orbit for 2t+1 <= n, n = 3..200", good)

# (c) the three families
for k in range(2, KMAX + 1):
    for n, name in ((2 ** k - 2, "2^k-2"), (2 ** k - 1, "2^k-1"), (2 ** k, "2^k")):
        if n < 3 or (name == "2^k-2" and k < 3):
            continue
        full = (1 << n) - 1
        x = 1; t = 0
        while x and t <= 2 ** k:
            x = step22(x, n, full); t += 1
        report(f"(c) P22.4 n = {n} = {name}, k = {k}: seed dies at time 2^(k-1) = {2 ** (k - 1)}", x == 0 and t == 2 ** (k - 1), f"time={t}")

# (d), (e): 4 | n
for n in range(4, NMAX4 + 1, 4):
    full = (1 << n) - 1
    x = 1; R = 1; Rprev = 0; good = True
    for t in range(1, 4 * n + 1):
        x = step22(x, n, full); Rprev, R = R, step90(R, n, full)
        good &= x == (R if t % 2 == 0 else R | Rprev)
    report(f"(d) P22.5 n = {n}: seed orbit = R_t / R_t + R_(t-1), t <= 4n", good)
    if n & (n - 1) == 0:
        continue
    # Brent cycle detection on the seed orbit
    power = lam = 1; tort = 1; hare = step22(1, n, full); steps = 1
    while tort != hare and steps < CAP:
        if power == lam:
            tort = hare; power *= 2; lam = 0
        hare = step22(hare, n, full); lam += 1; steps += 1
    if tort != hare:
        print(f"(d) n = {n}: cycle of the seed not found within {CAP} steps: NOT DECIDED (no verdict)")
        continue
    cyc = []; z = hare
    for _ in range(lam):
        cyc.append(z); z = step22(z, n, full)
    assert z == hare
    report(f"(d) P22.5 n = {n}: the seed orbit ends on a cycle without the state 0", 0 not in cyc, f"period={lam}")
    cm = 0
    for z in cyc:
        cm |= codes(z, n, full)
    a = (n & -n)                       # 2^a, the largest power of two dividing n
    S = set(cyc)
    two = any((((1 << p) | (1 << ((p + a) % n))) in S) for p in range(n))
    report(f"(e) L22.6 n = {n}: seed cycle contains all 8 codes and a state e_p + e_(p+{a})", cm == 255 and two)

# (f) return set for n <= 64
ret = []; undec = []
for n in range(3, 65):
    full = (1 << n) - 1
    power = lam = 1; tort = 1; hare = step22(1, n, full); steps = 1
    while tort != hare and steps < CAP:
        if power == lam:
            tort = hare; power *= 2; lam = 0
        hare = step22(hare, n, full); lam += 1; steps += 1
    if tort != hare:
        undec.append(n)
    elif hare == 0:
        ret.append(n)
print("(f) seed orbit returns to 0 at n =", ret, "; not decided within CAP:", undec)
fam = sorted({2 ** k - d for k in range(2, 7) for d in (0, 1, 2) if 3 <= 2 ** k - d <= 64 and not (d == 2 and k < 3)})
print("    families 2^k-2, 2^k-1, 2^k in 3..64:", fam, "; returns outside the families:", [n for n in ret if n not in fam])
report("(f) every n of the families returns (n <= 64)", all(n in ret for n in fam))

# (g) the repository's data/ring_size/seed_orbits.csv (n = 4..256): families and 4 | n
import os, csv
pth = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data", "ring_size", "seed_orbits.csv")
if os.path.exists(pth):
    rows = {int(r["n"]): r for r in csv.DictReader(open(pth)) if r["rule"] == "22"}
    famt = {}
    for k in range(2, 9):
        for d in (0, 1, 2):
            if 2 ** k - d >= 4 and not (d == 2 and k < 3):
                famt[2 ** k - d] = 2 ** (k - 1)
    good = all(rows[n]["returns_to_zero"] == "1" and int(rows[n]["transient"]) == t for n, t in famt.items() if n in rows)
    report("(g) seed_orbits.csv: every n of the families returns, at time 2^(k-1)", good, f"n checked={sum(1 for n in famt if n in rows)}")
    good = not any(rows[n]["returns_to_zero"] == "1" for n in rows if n % 4 == 0 and n & (n - 1))
    report("(g) seed_orbits.csv: no return flagged at 4 | n, n not a power of two", good)
    print("    seed_orbits.csv: returns outside the families at n =",
          [n for n in sorted(rows) if rows[n]["returns_to_zero"] == "1" and n not in famt],
          "; rows marked capped (undetermined there):", sum(1 for n in rows if rows[n]["capped"] == "1"))
print("ALL OK" if ok_all else "SOME CHECK FAILED")
