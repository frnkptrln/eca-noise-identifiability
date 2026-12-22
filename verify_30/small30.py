"""small30.py -- three small checks for the report.  (1) n = 10: the cycles with all eight codes, on which of them the flips of (11100)^2 end, and how the cycles are related.  (2) for every state x with p(x) < n and every cell j: p(x + e_j) = n
(a general statement that covers {0}, the alternating states, Q for n >= 10 and w for n >= 24).  (3) preimages of a constant state and the last step before it: every orbit of a state of period n >= 4 that becomes constant passes a state of period 3.
usage: small30.py NMAX"""
import sys
f = [(30 >> v) & 1 for v in range(8)]
def F(x, n):
    M = (1 << n) - 1; a = (x << 1 | x >> (n-1)) & M; c = (x >> 1 | x << (n-1)) & M; y = 0
    for v in range(8):
        if f[v]: y |= (a if v & 4 else ~a) & (x if v & 2 else ~x) & (c if v & 1 else ~c)
    return y & M
rot = lambda x, k, n: (x << k | x >> (n-k)) & ((1 << n) - 1) if k % n else x
per = lambda x, n: next(p for p in range(1, n+1) if n % p == 0 and rot(x, p % n, n) == x)
codes = lambda x, n: {4*(x >> ((i-1) % n) & 1) + 2*(x >> i & 1) + (x >> ((i+1) % n) & 1) for i in range(n)}
def end(x, n):
    seen = {}
    while x not in seen: seen[x] = len(seen); x = F(x, n)
    t = seen[x]; return frozenset(y for y in seen if seen[y] >= t)
n = 10; cyc = sorted({end(x, n) for x in range(1 << n)}, key=min); full = [c for c in cyc if len(set().union(*(codes(x, n) for x in c))) == 8]
q = sum(1 << i for i in range(n) if "11100"[i % 5] == "1"); e = [end(q ^ 1 << j, n) for j in range(5)]
print(f"(1) n = 10: {len(cyc)} cycles, {len(full)} with all eight codes, lengths {[len(c) for c in full]}; flips of (11100)^2 at the cells 0..4 end on", ["Q" if c not in full else f"full cycle {full.index(c)+1}" for c in e])
print("    the second full cycle is the first one moved by j cells for j =", [j for j in range(n) if frozenset(rot(x, j, n) for x in full[0]) == full[1]], "; the first one is its own image for j =", [j for j in range(n) if frozenset(rot(x, j, n) for x in full[0]) == full[0]])
tot = 0
for n in range(3, int(sys.argv[1])+1):
    for p in range(1, n):
        if n % p: continue
        for w in range(1 << p):
            x = sum(w << (p*k) for k in range(n//p))
            if per(x, n) != p: continue
            for j in range(n): assert per(x ^ 1 << j, n) == n, (n, x, j); tot += 1
print(f"(2) n = 3..{sys.argv[1]}: p(x + e_j) = n for all {tot} flips of states with p(x) < n")
cnt = 0
for n in range(4, 17):
    M = (1 << n) - 1
    for x in range(1, M):
        if per(x, n) != n: continue
        y = x; last = None; s = 0
        while y not in (0, M) and s < 400: last = y; y = F(y, n); s += 1
        if y in (0, M): assert y == M and per(last, n) == 3; cnt += 1
print(f"(3) n = 4..16: {cnt} states of period n become constant within 400 steps, all of them through a state of period 3 and then 1")
