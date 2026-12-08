"""Sampled checks of rule 35 beyond the exhaustive range (evidence only, not proof):
orbit endpoint (Lemma 6(d), Lemma 5 for the end state), F^2 = sigma on S, F = sigma^-1 on W, hop (Lemma 11)."""
import random
import numpy as np
random.seed(20261208)
def F(x):
    a, b, c = np.roll(x, 1), x, np.roll(x, -1)          # a = x_{i-1}, c = x_{i+1}
    return ((b == 0) & ~((a == 1) & (c == 0))).astype(np.uint8)
def kap(x): return int(((x == 1) & (np.roll(x, 1) == 0)).sum())
def has(x, v):
    a, b, c = np.roll(x, 1), x, np.roll(x, -1)
    return bool(((a == v[0]) & (b == v[1]) & (c == v[2])).any())
def inS(x): return 0 < x.sum() < len(x) and not has(x, (1, 0, 1))
def inW(x): return not has(x, (1, 1, 0)) and not has(x, (1, 1, 1)) and not has(x, (0, 0, 0)) and not has(x, (0, 1, 1))
def orbit_end(x):
    seen = {}; t = 0
    while x.tobytes() not in seen:
        seen[x.tobytes()] = t; x = F(x); t += 1
    return x
def pairs(x):
    n = len(x); st = [i for i in range(n) if x[i] == 1 and x[i - 1] == 0]; out = []
    for s in st:
        p = 0
        while x[(s + p) % n]: p += 1
        q = 0
        while not x[(s + p + q) % n]: q += 1
        out.append((s, p, q))
    return out
def neck(u): k = len(u); return min(tuple(u[(t + r) % k] for t in range(k)) for r in range(k))
fails = 0; tot = 0
for n in (19, 20, 21, 23, 26, 31, 37, 48, 64):
    for _ in range(150):
        x = np.array([random.randint(0, 1) for _ in range(n)], np.uint8)
        if x.sum() in (0, n): continue
        k = kap(x); y = orbit_end(x); tot += 1
        ok = kap(y) == k and (inS(y) if 3 * k <= n else (inW(y) and not inS(y) or 3*k==n))
        ok &= has(y, (1, 0, 1)) == (3 * k > n)
        if inS(y): ok &= bool((F(F(y)) == np.roll(y, 1)).all())
        if inW(y): ok &= bool((F(y) == np.roll(y, -1)).all())
        fails += not ok
    # hops: random W-states with c >= 1
    for _ in range(150):
        k = random.randint(n // 3 + 1, n // 2)       # 3k > n, 2k <= n
        a = 3 * k - n; b = k - a
        if b < 1 or a < 1: continue
        blocks = ['10'] * a + ['100'] * b; random.shuffle(blocks)
        x = np.array([int(ch) for ch in ''.join(blocks)], np.uint8)
        P = pairs(x); u = [q for (_, _, q) in P]; kk = len(u)
        i = random.choice([t for t in range(kk) if u[t] == 2])
        j = next((i + t) % kk for t in range(1, kk + 1) if u[(i + t) % kk] == 1)
        u2 = list(u); u2[i] = 1; u2[j] = 2
        xp = x.copy(); xp[(P[(i + 1) % kk][0] - 1) % n] ^= 1
        y = orbit_end(xp); tot += 1
        ok = inW(y) and neck([q for (_, _, q) in pairs(y)]) == neck(u2)
        fails += not ok
    print(f"n={n} sampled so far {tot}, failures {fails}", flush=True)
print("ALL OK" if fails == 0 else "SOME FAIL")
