"""seeds73.py -- Sections 6.1 and 6.2 of PROOF_73.md with integers of any length: the runs of the seeds for odd n, the wall; for n = 8K every cell of x(t), 0 <= t <= 4K - 3, against Lemma 6, the cells at t_0,
the period 3 with the cells named in the text, and that t_0 is not later than necessary.   usage: seeds73.py ODDMAX KMAX"""
import sys
def F(x, n):
    M = (1 << n) - 1; a = ((x << 1) | (x >> (n-1))) & M; c = ((x >> 1) | (x << (n-1))) & M; na, nx, nc = M ^ a, M ^ x, M ^ c
    return (na & nx & nc) | (na & x & c) | (a & x & nc)          # codes 000, 011, 110
f = [(73 >> v) & 1 for v in range(8)]
for n in range(3, 10):                                           # the formula against the rule number
    for x in range(1 << n):
        y = sum(f[4*(x >> ((i-1) % n) & 1) + 2*(x >> i & 1) + (x >> ((i+1) % n) & 1)] << i for i in range(n)); assert y == F(x, n)
def walls(x, n):
    M = (1 << n) - 1; r = lambda y, k: ((y << k) | (y >> (n-k))) & M if k else y
    return x & r(x, n-1) & ~r(x, 1) & ~r(x, n-2) & M
def runs(x, n):
    s = next(i for i in range(n) if (x >> i & 1) != (x >> ((i-1) % n) & 1)); out = []; i = s
    while i < s+n:
        k = 1
        while (x >> ((i+k) % n) & 1) == (x >> (i % n) & 1): k += 1
        out.append((i % n, k, x >> (i % n) & 1)); i += k
    return out
O, K1 = int(sys.argv[1]), int(sys.argv[2]); cnt = 0
for n in range(5, O+1, 2):
    for seed in (1, ((1 << n) - 1) ^ 1):
        x = seed; T = (n-3)//2; first = None
        for t in range(T+1):
            if n <= 201:                                         # the run of length n-1-2t and its symbol, cells t+1 .. n-1-t
                r = [q for q in runs(x, n) if q[0] == t+1]; assert r and r[0][1] == n-1-2*t and r[0][2] == ((t + (seed != 1)) % 2)
            if first is None and walls(x, n): first = t
            if t < T: x = F(x, n)
        right = (seed == 1) == (n % 4 == 1)
        if right: assert first == T, (n, first)                  # the seed that the proof takes: the wall comes at the time (n-3)/2 and not before
        cnt += right
print(f"6.1: odd n = 5..{O}: the seed of the proof has its first wall exactly at the time (n-3)/2 ({cnt} rings); the run of length n-1-2t with its symbol for n <= 201: ok")
H = [[1, 0, 0], [1, 0, 1], [0, 0, 0], [0, 1, 1]]; cells = 0
for K in range(1, K1+1):
    n = 8*K; M = (1 << n) - 1; x = M ^ 1; t0 = 4*K-3
    def want(t, i):
        r = t - i
        return (t+1) % 2 if r < 0 else t % 2 if r == 0 else 0 if r == 1 else H[i % 4][r % 3]
    small = K <= 40 or K % 25 == 0
    for t in range(t0+1):
        if small or t >= t0-3:
            for i in range(4*K+1): assert (x >> i & 1) == want(t, i) == (x >> ((n-i) % n) & 1), (K, t, i); cells += 1
        if t < t0: x = F(x, n)
    y = x; three = [(0, 0, 0), (1, 1, 1), (1, 0, 1)]
    for s in range(7):
        for i in range(4*K-1): assert (y >> i & 1) == H[i % 4][(t0+s-i) % 3] == (y >> ((n-i) % n) & 1), (K, s, i)
        assert (y >> (4*K-1) & 1, y >> 4*K & 1, y >> (4*K+1) & 1) == three[s % 3]
        assert (y >> (4*K-2) & 1) == 0 and (y >> (4*K-3) & 1) == (1, 0, 1)[s % 3]
        if s in (1, 2): assert y != x
        if s in (3, 6): assert y == x
        assert y not in (0, M); y = F(y, n)
print(f"6.2: K = 1..{K1} (n = 8..{8*K1}): Lemma 6 for every cell and every t <= 4K-3 (all t for K <= 40 and every 25th K, the last four t otherwise; {cells} cells), the cells at t_0 = 4K-3 and after, least period 3: ok")
