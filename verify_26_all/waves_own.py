"""waves_own.py -- Proposition 5, Lemma 7, Lemma 8 (first part) and the witnesses, with an own implementation on Python integers.
usage: waves_own.py NMAX NMAX_ARITHMETIC"""
import sys
class Ring:
    def __init__(s, n): s.n, s.mask = n, (1 << n) - 1
    def rot(s, x, k):                                   # (sigma^k x)_i = x_(i-k)
        k %= s.n; return ((x << k) | (x >> (s.n - k))) & s.mask
    def F(s, x):
        a, c, y, nx, na, nc = s.rot(x, 1), s.rot(x, -1), 0, 0, 0, 0
        nx, na, nc = x ^ s.mask, a ^ s.mask, c ^ s.mask
        for v in range(8):
            if 26 >> v & 1: y |= (a if v & 4 else na) & (x if v & 2 else nx) & (c if v & 1 else nc)
        return y
    def U(s, x): return s.rot(s.F(x), 1)
    def sources(s, x):
        ones = [i for i in range(s.n) if x >> i & 1]
        return [q for j, q in enumerate(ones) if ((q - ones[j-1]) % s.n or s.n) % 2]
    def lengths(s, x):
        q = s.sources(x); return [((q[(i+1) % len(q)] - q[i]) % s.n or s.n) for i in range(len(q))]
    def has111(s, x): return bool(x & s.rot(x, 1) & s.rot(x, 2))
    def show(s, x): return "".join(str(x >> i & 1) for i in range(s.n))
def binom_odd(N, k): return (k & ~N) == 0
def wave(n, a, p):
    """the state y(n,a,p) of Proposition 5, or None if (n,a,p) is not admissible"""
    r = 2**a; d = 2*r + 1
    if n <= p or (n - p) % d: return None
    M = (n - p)//d
    if not ((a == 0 and p == 2) or (a >= 1 and M % r == 0 and (M//r - p) % 2 == 0)): return None
    x = (1 << p) - 1
    for i in range(1, M+1):
        b = p + (i-1)*d; x |= 1 << b
        for k in range(1, r+1):
            if binom_odd((M-i)*(r+1), k): x |= 1 << (b + 2*k)
    return x, M
def inW(n):
    if n % 3 == 2 and n >= 5: return True
    b = 2
    while 2**(b-1)*(2**b+1) + 1 <= n:
        B = 2**b*(2**b+1)
        if n % B == 2 and n > 2 or n % B == 1 + B//2: return True
        b += 1
    return False
def check(n, a, p):
    y, M = wave(n, a, p); R = Ring(n); r = 2**a; d = 2*r+1
    ly = R.lengths(y); assert ly.count(1) == p and len(ly) == M+p and set(ly) == {1, d}
    z, seen = y, False                                  # (a) U^(r+1) y = sigma^d y
    for t in range(r+1):
        seen |= R.has111(z); z = R.U(z)
    assert z == R.rot(y, d)
    z = y                                               # Theorem 4(c) for this cycle: F^(r+1) = sigma^r
    for t in range(r+1): z = R.F(z)
    assert z == R.rot(y, r)
    x = y ^ (1 << (p-1)); lx = R.lengths(x)             # (b)
    assert lx and min(lx) >= 3 and not R.has111(x) and seen
    assert sorted(lx) == sorted([d]*(M-1) + [d+2]) if p == 2 else sorted(lx) == sorted([d]*(M-2) + [2*d+1])
    q = R.sources(x); u = x                             # x is periodic: U keeps the sources, and U is injective on these states;
    for t in range(200): u = R.U(u); assert R.sources(u) == q and not R.has111(u)
    return x, y
def follow(R, x, limit):
    """length of the cycle through x, or None if x does not come back within limit steps"""
    y = R.F(x); t = 1; h = R.has111(x)
    while y != x and t < limit: h |= R.has111(y); y = R.F(y); t += 1
    return (t, h) if y == x else (None, h)
if __name__ == "__main__":
    NM, NA = int(sys.argv[1]), int(sys.argv[2]); cnt = {}; Ws = set()
    for n in range(3, NM+1):
        for a in range(0, 12):
            for p in (1, 2):
                if wave(n, a, p): check(n, a, p); cnt[(a, p)] = cnt.get((a, p), 0) + 1; Ws.add(n)
    assert Ws == {n for n in range(3, NM+1) if inW(n)}
    print(f"Proposition 5 (a), (b), 111 on the cycle, F^(r+1) = sigma^r: all {sum(cnt.values())} admissible (n, a, p) with n <= {NM}; number by (a, p):", dict(sorted(cnt.items())))
    A = set()                                           # Lemma 7: admissible n from the conditions against the clauses of W
    for a in range(0, 20):
        r = 2**a; d = 2*r+1
        for p in (1, 2):
            if a == 0:
                if p == 2: A |= set(range(2 + d, NA+1, d))
            else:
                q0 = 1 if p == 1 else 2
                A |= {n for n in range(p + r*q0*d, NA+1, 2*r*d)}
    assert A == {n for n in range(3, NA+1) if inW(n)}
    fermat = [2**(2**e)+1 for e in range(5)]
    assert all(inW(n) == any((n-2) % (f*(f-1)) == 0 for f in fermat) for n in range(4, NA+1, 2))
    for k in range(2, 200): assert inW(2**k) == (k % 2 == 1)
    print(f"Lemma 7: n <= {NA}; the Fermat form for every even n in this range; 2^k for k < 200")
    print("W, n <= 130, not 2 mod 3:", [n for n in range(3, 131) if inW(n) and n % 3 != 2])
    print("W, n <= 30:", [n for n in range(3, 31) if inW(n)])
    for (n, a, p) in ((22, 1, 2), (31, 1, 1), (37, 2, 1), (42, 1, 2), (51, 1, 1), (82, 1, 2), (91, 1, 1), (109, 2, 1), (137, 3, 1), (274, 3, 2), (62, 1, 2), (74, 2, 2), (529, 4, 1), (1058, 4, 2)):
        x, y = check(n, a, p); R = Ring(n); ty, hy = follow(R, y, 4*n*n); tx, hx = follow(R, x, 3*10**6)
        print(f"n={n} a={a} p={p}: y {R.show(y) if n <= 82 else '...'}; period of y {ty}, 111 on it {hy}; x = y + e_{p-1}: lengths {sorted(set(R.lengths(x)))}, period {tx if tx else '> 3000000'}, 111 on the followed part {hx}")
