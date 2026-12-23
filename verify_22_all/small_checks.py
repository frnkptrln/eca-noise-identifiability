#!/usr/bin/env python3
"""small_checks.py -- verification session, own program.
Plain simulations on rings (states as Python integers, bit i = cell i):
  A. Lemma II, the consequence: F^10(s + e_j) against F^10(s), s the repetition of 00001001111, on rings of 44..132 cells.
  B. Theorem 1 (a), (b), (c) and Lemma 2 (F1)-(F4) coordinate by coordinate, q = 1..70, t <= 1500.
  C. Proposition 7 (H), (a), (b) for even n = 6..240.
  D. Theorem 6: for each type and each code that it lacks, a flip of a state of the cycle that contains the code (rings of >= 7 cells).
  E. Lemma I by brute force for n <= 20: every state of a cycle of type U2, U4, U7, U7' has exactly one preimage.
  F. The table of types: cycle length, the codes lacking and the words of the cycle, on rings of 1, 2, 3 word lengths.
"""
import sys
def mk(n):
    M = (1 << n) - 1
    def F(x):
        a = ((x << 1) | (x >> (n - 1))) & M      # a_i = x_(i-1)
        c = ((x >> 1) | (x << (n - 1))) & M      # c_i = x_(i+1)
        return (a ^ x ^ c) & ~(a & x & c) & M
    return F
def rep(word, n, shift=0):
    p = len(word); assert n % p == 0
    x = 0
    for i in range(n):
        if word[(i - shift) % p] == '1': x |= 1 << i
    return x
def codes(x, n):
    s = set()
    for i in range(n):
        s.add(((x >> ((i - 1) % n)) & 1, (x >> i) & 1, (x >> ((i + 1) % n)) & 1))
    return s
def bit(x, i, n): return (x >> (i % n)) & 1
ALL = [(a, b, c) for a in (0, 1) for b in (0, 1) for c in (0, 1)]
cs = lambda t: ''.join(map(str, t))
ok_all = True
def report(name, ok, extra=''):
    global ok_all
    ok_all &= bool(ok)
    print(f"{name}: {'ok' if ok else 'DEVIATION'} {extra}", flush=True)

# A ---------------------------------------------------------------
w11 = '00001001111'
res = []
for n in (44, 55, 66, 77, 88, 99, 110, 121, 132):
    F = mk(n); s = rep(w11, n)
    y = s
    for _ in range(10): y = F(y)
    rots = {rep(w11, n, r) for r in range(11)}
    assert y in rots
    mirror = {rep('00001111001', n, r) for r in range(11)}
    for j in range(11):
        z = s ^ (1 << j)
        for _ in range(10): z = F(z)
        d = y ^ z
        cells = [i for i in range(n) if (d >> i) & 1]
        rel = sorted(((i - j + n // 2) % n) - n // 2 for i in cells)
        res.append((n, j, len(cells), rel[0] if rel else 0, rel[-1] if rel else 0, z in rots, z in mirror))
ok = all(5 <= r[2] <= 10 and -10 <= r[3] and r[4] <= 10 and not r[5] and not r[6] for r in res)
report("A  Lemma II consequence, n = 44..132 (multiples of 11), all 11 cells j", ok,
       f"number of differing cells: min {min(r[2] for r in res)}, max {max(r[2] for r in res)}; relative positions within [{min(r[3] for r in res)}, {max(r[4] for r in res)}]; F^10(s+e_j) is a state of type U11/U11' in {sum(1 for r in res if r[5] or r[6])} cases")

# B ---------------------------------------------------------------
ok = True; first_zero = {}
for q in range(1, 71):
    N = 4 * q; FN = mk(N); F1 = mk(N - 1); F2 = mk(N - 2) if q >= 2 else None
    y = 1; x1 = 1; x2 = 1
    for t in range(0, 1501):
        for i in range(1, 2 * q):                                     # (F1)
            if bit(y, i, N) != bit(y, -i, N): ok = False
        if bit(y, 2 * q, N): ok = False                                # (F2)
        if t % 2 == 0:
            if any(bit(y, i, N) for i in range(1, N, 2)): ok = False   # (F3) even
        else:
            if bit(y, 2 * q - 1, N) != bit(y, 2 * q - 2, N): ok = False
            if bit(y, 2 * q - 2, N) and not bit(y, 2 * q - 3, N): ok = False   # (F4)
        for i in range(-(2 * q - 1), 2 * q):                           # (a)
            if bit(x1, i, N - 1) != bit(y, i, N): ok = False
        if q >= 2:                                                     # (b)
            for i in range(-(2 * q - 2), 2 * q - 1):
                if bit(x2, i, N - 2) != bit(y, i, N): ok = False
            if bit(x2, 2 * q - 1, N - 2): ok = False
        if (x1 == 0) != (y == 0): ok = False                           # (c)
        if q >= 2 and (x2 == 0) != (y == 0): ok = False
        if y == 0 and q not in first_zero: first_zero[q] = t
        y = FN(y); x1 = F1(x1)
        if q >= 2: x2 = F2(x2)
exp = {q: 2 * q for q in range(1, 71) if (4 * q) & (4 * q - 1) == 0}
report("B  Theorem 1 (a),(b),(c), Lemma 2 (F1)-(F4), q = 1..70, t = 0..1500", ok and first_zero == exp, f"first zero time by q: {first_zero} (expected: 2q exactly where 4q is a power of two)")

# C ---------------------------------------------------------------
ok = True; nchecked = 0
def line_seed(tmax):
    out = []; cur = {0}
    for t in range(tmax + 1):
        out.append(cur)
        cnt = {}
        for i in cur:
            for d in (-1, 0, 1): cnt[i + d] = cnt.get(i + d, 0) + 1
        cur = {i for i, c in cnt.items() if c == 1}
    return out
LS = line_seed(125)
for n in range(6, 241, 2):
    h = n // 2; F = mk(n)
    c = sum(1 << i for i in range(0, n, 2))
    x = c ^ 1
    seed = [1]
    for t in range(h + 300): seed.append(F(seed[-1]))
    eh = [1 << h]
    for t in range(300): eh.append(F(eh[-1]))
    xs = [x]
    for t in range(h - 2 + 300): xs.append(F(xs[-1]))
    for t in range(0, h - 1):                                   # (H), t = 0..h-2
        if t + 2 > 125: break
        for i in range(-(h - 1), h + 1):
            want = (1 if i in LS[t + 2] else 0) if abs(i) <= t + 1 else (1 if i % 2 == 0 else 0)
            if bit(xs[t], i, n) != want: ok = False
    if n % 4 == 2:
        if xs[h - 2] != seed[h]: ok = False                     # (a)
    else:
        for s in range(0, 301):                                 # (b)
            if xs[h - 2 + s] != seed[h + s] ^ eh[s]: ok = False
        if n & (n - 1) == 0 and xs[h - 2] != (1 << h): ok = False
    nchecked += 1
report("C  Proposition 7 (H) (for t+2 <= 125), (a), (b) with s <= 300, even n = 6..240", ok, f"{nchecked} ring sizes")

# D, F ------------------------------------------------------------
types = {'U2': ['01'], 'U4': ['0011'], 'U7': ['0001011'], "U7'": ['0001101'], 'U8a': ['00000011', '00001001', '00111111'],
         'U8b': ['00000101', '00011011'], 'U10': ['0000001001', '0000111111'], 'U11': ['00001001111'], "U11'": ['00001111001']}
claimed_len = {'U2': 1, 'U4': 2, 'U7': 7, "U7'": 7, 'U8a': 6, 'U8b': 4, 'U10': 4, 'U11': 11, "U11'": 11}
claimed_lack = {'U2': {'000', '001', '011', '100', '110', '111'}, 'U4': {'000', '010', '101', '111'}, 'U7': {'111'}, "U7'": {'111'},
                'U8a': {'101'}, 'U8b': {'111'}, 'U10': {'101'}, 'U11': {'101'}, "U11'": {'101'}}
okF = True; okD = True; lines = []
def canon(x, n, p):
    w = ''.join(str((x >> i) & 1) for i in range(p)); return min(w[i:] + w[:i] for i in range(p))
for name, words in types.items():
    p = len(words[0])
    for mult in (1, 2, 3):
        n = p * mult
        if n < 3: continue
        F = mk(n)
        x0 = rep(words[0], n); cyc = [x0]; x = F(x0)
        while x != x0 and len(cyc) < 100: cyc.append(x); x = F(x)
        periodic = (x == x0)
        got = set()
        for s in cyc: got |= codes(s, n)
        lack = {cs(v) for v in ALL if v not in got}
        seenw = {canon(s, n, p) for s in cyc}
        wantw = {min(w[i:] + w[:i] for i in range(p)) for w in words}
        good = periodic and len(cyc) == claimed_len[name] and lack == claimed_lack[name] and seenw == wantw
        okF &= good
    for n in [m for m in range(p, 8 * p + 1, p) if m >= 7][:2]:      # the two least rings of >= 7 cells
        F = mk(n)
        x0 = rep(words[0], n); cyc = [x0]; x = F(x0)
        while x != x0 and len(cyc) < 100: cyc.append(x); x = F(x)
        if True:
            for v in sorted(claimed_lack[name]):
                vt = tuple(int(ch) for ch in v); hit = None
                for s in cyc:
                    for j in range(n):
                        if vt in codes(s ^ (1 << j), n): hit = (s, j); break
                    if hit: break
                if not hit: okD = False
                lines.append(f"   {name} n={n} code {v}: flip found = {hit is not None}")
report("F  table of types (cycle length, codes lacking, words of the cycle), rings of 1, 2, 3 word lengths", okF)
report("D  Theorem 6: a flip of a state of each type that contains each lacking code (rings of >= 7 cells)", okD, f"{len(lines)} triples (type, n, code)")

# E ---------------------------------------------------------------
ok = True; cnt = 0
for n in range(4, 21):
    F = mk(n); targets = {}
    for name in ('U2', 'U4', 'U7', "U7'"):
        p = len(types[name][0])
        if n % p: continue
        for r in range(p): targets[rep(types[name][0], n, r)] = 0
    if not targets: continue
    for x in range(1 << n):
        y = F(x)
        if y in targets: targets[y] += 1
    if any(v != 1 for v in targets.values()): ok = False
    cnt += len(targets)
report("E  Lemma I by brute force, n = 4..20", ok, f"{cnt} states, each with exactly one preimage")
print("ALL OK" if ok_all else "SOME DEVIATION")
