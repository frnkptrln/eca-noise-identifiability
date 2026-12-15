"""Small independent checks (own code), verification of proofs_open_c:
  S94a  rule 94, n = 3, 4: cycles and the complete list of G1 edges (Propositions S3, S4), by brute force
  S94b  rule 94, Step 1 of Theorem R: F Delta_0(v) = Delta_1(v + tau v), F Delta_1(v) = Delta_0(x (v + tau v)),
        on random v, even n = 4..60
  S26   rule 26, n = 14, 20, 26: the cycles of y = 11100 (100)^r and of x = y + e_1 lie in the closed class of the
        own G1 computation (Theorem 26.1); and x + e_1 = y is an edge C_x -> C_y
  S122a rule 122, odd n = 3..401: the orbit of e_0 contains all eight codes (the conclusion used in Case 2a)
  S122b rule 122, even n = 4..200: F^(n/2 - 1)(e_0) is a checkerboard state (Lemma R1, as used: {0} -> CB)
  S122c rule 122, 4 | n, n = 4..200: F W = sigma^2 W for W = (1110)^(n/4) (Lemma 122.1, last paragraph)
usage: python3 small_checks.py
"""
import random, struct, os, gzip

REC = struct.Struct("<IIIIBBBBi")
F_CLOSED = 1 << 14


def step(x, n, rule):
    y = 0
    for i in range(n):
        a = (x >> ((i - 1) % n)) & 1
        b = (x >> i) & 1
        c = (x >> ((i + 1) % n)) & 1
        if (rule >> (4 * a + 2 * b + c)) & 1:
            y |= 1 << i
    return y


def word(x, n):
    return "".join(str((x >> i) & 1) for i in range(n))


def fromword(s):
    return sum(1 << i for i, ch in enumerate(s) if ch == "1")


def sigma(x, n, k=1):
    for _ in range(k % n):
        x = ((x << 1) | (x >> (n - 1))) & ((1 << n) - 1)
    return x


def cycle_of(x, n, rule):
    seen = {}
    t = 0
    while x not in seen:
        seen[x] = t
        x = step(x, n, rule)
        t += 1
    start = x
    cyc = [start]
    z = step(start, n, rule)
    while z != start:
        cyc.append(z)
        z = step(z, n, rule)
    return frozenset(cyc)


def codes(x, n):
    s = set()
    for i in range(n):
        s.add(4 * ((x >> ((i - 1) % n)) & 1) + 2 * ((x >> i) & 1) + ((x >> ((i + 1) % n)) & 1))
    return s


out = []

# S94a
for n in (3, 4):
    N = 1 << n
    cycs = []
    allc = {}
    for x in range(N):
        c = cycle_of(x, n, 94)
        allc[x] = c
        if c not in cycs:
            cycs.append(c)
    edges = set()
    for c in cycs:
        for y in c:
            for j in range(n):
                t = allc[y ^ (1 << j)]
                if t != c:
                    edges.add((min(word(s, n) for s in c), min(word(s, n) for s in t)))
    out.append(f"S94a n={n}: cycles {sorted(sorted(word(s, n) for s in c) for c in cycs)}; G1 edges {sorted(edges)}")

# S94b
rnd = random.Random(5)
bad = 0
cnt = 0
for n in range(4, 61, 2):
    h = n // 2
    for _ in range(50):
        v = [rnd.randint(0, 1) for _ in range(h)]
        d0 = sum((v[i] << (2 * i)) | (v[i] << (2 * i + 1)) for i in range(h))
        d1 = sum((v[i] << ((2 * i + 1) % n)) | (v[i] << ((2 * i + 2) % n)) for i in range(h))
        lv = [v[i] ^ v[(i + 1) % h] for i in range(h)]  # v + tau v
        xlv = [lv[(i - 1) % h] for i in range(h)]  # x * (lambda v): (x w)_i = w_(i-1)
        e1 = sum((lv[i] << ((2 * i + 1) % n)) | (lv[i] << ((2 * i + 2) % n)) for i in range(h))
        e0 = sum((xlv[i] << (2 * i)) | (xlv[i] << (2 * i + 1)) for i in range(h))
        cnt += 2
        bad += step(d0, n, 94) != e1
        bad += step(d1, n, 94) != e0
        # sigma Delta_0(v) = Delta_1(v), sigma Delta_1(v) = Delta_0(x v)
        xv = [v[(i - 1) % h] for i in range(h)]
        bad += sigma(d0, n) != d1
        bad += sigma(d1, n) != sum((xv[i] << (2 * i)) | (xv[i] << (2 * i + 1)) for i in range(h))
out.append(f"S94b: Step 1 identities (F and sigma on doubled words), even n = 4..60, {cnt} images: {bad} mismatches")

# S26
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "g1")
for n in (14, 20, 26):
    r = (n - 5) // 3
    y = fromword("11100" + "100" * r)
    x = y ^ (1 << 1)
    cy, cx = cycle_of(y, n, 26), cycle_of(x, n, 26)
    pc = os.path.join(D, f"g1v_26_{n}.cyc")
    raw = open(pc, "rb").read() if os.path.exists(pc) else gzip.open(pc + ".gz", "rb").read()
    recs = [REC.unpack_from(raw, k * REC.size) for k in range(len(raw) // REC.size)]
    ry = [rc for rc in recs if rc[0] in cy]
    rx = [rc for rc in recs if rc[0] in cx]
    ok = len(ry) == 1 and len(rx) == 1 and (ry[0][3] & F_CLOSED) and (rx[0][3] & F_CLOSED) and cy != cx
    has111y = any(7 in codes(s, n) for s in cy)
    has111x = any(7 in codes(s, n) for s in cx)
    out.append(f"S26 n={n}: C_y in K {bool(ry and ry[0][3] & F_CLOSED)}, C_x in K {bool(rx and rx[0][3] & F_CLOSED)}, C_y has 111 {has111y}, C_x has 111 {has111x}, periods {len(cy)}, {len(cx)}: {'OK' if ok and has111y and not has111x else 'MISMATCH'}")

# S122a
bad = []
for n in range(3, 402, 2):
    # faster bit-parallel step for rule 122: f = 0 exactly on 000, 010, 111
    mask = (1 << n) - 1
    def st(z):
        L = ((z << 1) | (z >> (n - 1))) & mask
        R = ((z >> 1) | (z << (n - 1))) & mask
        y0 = L | R  # a or c
        return (y0 & ~(L & z & R)) & mask
    x = 1
    cs = {0}  # the state 0 itself (k_000 = 0 when {0} is selected)
    t = 0
    while len(cs) < 8 and t <= n:  # Lemma S: all codes by time (n-1)/2 + 1
        cs |= codes(x, n)
        x = st(x)
        t += 1
    if cs != set(range(8)):
        bad.append(n)
out.append(f"S122a: odd n = 3..401, the orbit of e_0 (with the state 0) contains all eight codes; failures: {bad}")
# cross-check of the bit-parallel rule-122 step against the table at a few n
okst = all(step(z, n, 122) == (lambda z, n: ((((((z << 1) | (z >> (n - 1))) & ((1 << n) - 1)) | (((z >> 1) | (z << (n - 1))) & ((1 << n) - 1))) & ~((((z << 1) | (z >> (n - 1))) & ((1 << n) - 1)) & z & (((z >> 1) | (z << (n - 1))) & ((1 << n) - 1)))) & ((1 << n) - 1)))(z, n)
           for n in (5, 8, 13) for z in range(1 << n))
out.append(f"S122a: bit-parallel rule 122 equals the rule table on all states of n = 5, 8, 13: {okst}")

# S122b, S122c
bad_b, bad_c = [], []
for n in range(4, 201, 2):
    mask = (1 << n) - 1
    def st(z):
        L = ((z << 1) | (z >> (n - 1))) & mask
        R = ((z >> 1) | (z << (n - 1))) & mask
        return ((L | R) & ~(L & z & R)) & mask
    x = 1
    for _ in range(n // 2 - 1):
        x = st(x)
    cb0 = sum(1 << i for i in range(0, n, 2))
    if x not in (cb0, cb0 << 1):
        bad_b.append(n)
    if n % 4 == 0:
        W = fromword("1110" * (n // 4))
        if st(W) != sigma(W, n, 2) or st(st(W)) != W:
            bad_c.append(n)
out.append(f"S122b: even n = 4..200, F^(n/2-1)(e_0) is a checkerboard state; failures: {bad_b}")
out.append(f"S122c: 4 | n, n = 4..200, F W = sigma^2 W and F^2 W = W; failures: {bad_c}")
print("\n".join(out))
