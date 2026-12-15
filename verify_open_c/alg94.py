"""Algebra of Theorem R (proofs_open_c/PROOF_94.md, Steps 2, 4, 5) checked with own GF(2)[x] code, for every
n = 6k + 2 <= NMAX that is not a power of two.  Polynomials are Python ints (bit i = coefficient of x^i).

For h = n/2 = 2^e q (q odd), Phi = 1 + x + ... + x^(q-1), M = Phi^(2^e):
  A1  gcd(v1, Phi) = 1 (so v1 is a unit mod M),  v1 = 1110(110)^(k-1)
  A2  the order of x modulo M is exactly h
  A3  with N = lcm(2^ord_d(2) - 1 : d | q, d > 1) (exponent of the unit group of GF(2)[z]/(Phi)):
      e = 0:  (1+x)^N = 1 mod Phi, h | N  (so (s, b) = (N, 0) gives 2b - s = -N = h mod 2h)
      e >= 1: (x + x^-1)^(2^(e-1) N) = x^(h/2) mod M, hence (1+x)^(2^e N) = x^(2^(e-1) N + h/2) mod M
  A4  end-to-end in A = GF(2)[x]/(x^h - 1): with t1 the least even number >= 2^e, u = x^(t1/2) lambda^t1 v1,
      lambda = x^-1 (1+x), and s from A3: x^((h - s)/2) u = lambda^s u  (equation (3.1) of the proof with i = h)
  A5  Stab is contained in {0, h} (Step 4): checked for small n by brute force over s < ord and all b, n <= 60
usage: python3 alg94.py NMAX
"""
import sys
from math import gcd


def pmul(a, b):
    if a.bit_length() < b.bit_length():
        a, b = b, a
    r = 0
    i = 0
    while b:
        if b & 1:
            r ^= a << i
        b >>= 1
        i += 1
    return r


def pmod(a, m):
    dm = m.bit_length() - 1
    while a.bit_length() - 1 >= dm and a:
        a ^= m << (a.bit_length() - 1 - dm)
    return a


def pgcd(a, b):
    while b:
        a, b = b, pmod(a, b)
    return a


def ppowmod(a, e, m):
    r = 1
    a = pmod(a, m)
    while e:
        if e & 1:
            r = pmod(pmul(r, a), m)
        a = pmod(pmul(a, a), m)
        e >>= 1
    return r


def cyc_reduce(a, h):  # mod x^h - 1
    mask = (1 << h) - 1
    while a >> h:
        a = (a & mask) ^ (a >> h)
    return a


def cmul(a, b, h):
    return cyc_reduce(pmul(a, b), h)


def cpow(a, e, h):
    r = 1
    while e:
        if e & 1:
            r = cmul(r, a, h)
        a = cmul(a, a, h)
        e >>= 1
    return r


def xpow_cyc(j, h):  # x^j in A
    return 1 << (j % h)


def ord2(d):
    o, v = 1, 2 % d
    while v != 1:
        v = v * 2 % d
        o += 1
    return o


def primes(m):
    out, p = [], 2
    while p * p <= m:
        if m % p == 0:
            out.append(p)
            while m % p == 0:
                m //= p
        p += 1
    if m > 1:
        out.append(m)
    return out


def lcm(a, b):
    return a // gcd(a, b) * b


def check(n):
    k = (n - 2) // 6
    h = n // 2
    e = (h & -h).bit_length() - 1
    q = h >> e
    Phi = (1 << q) - 1  # 1 + x + ... + x^(q-1)
    M = 1
    for _ in range(1 << e):
        M = pmul(M, Phi)
    # v1 = 1110 (110)^(k-1), letter i -> x^i
    word = "1110" + "110" * (k - 1)
    assert len(word) == h
    v1 = sum(1 << i for i, ch in enumerate(word) if ch == "1")
    A1 = pgcd(v1, Phi) == 1
    xh = ppowmod(2, h, M)
    A2 = xh == 1 and all(ppowmod(2, h // p, M) != 1 for p in primes(h))
    N = 1
    for d in range(3, q + 1, 2):
        if q % d == 0:
            N = lcm(N, (1 << ord2(d)) - 1)
    if e == 0:
        A3 = ppowmod(3, N, Phi) == 1 and N % h == 0 and (N // h) % 2 == 1  # 3 = 1 + x
        s = N
    else:
        # x^-1 mod M: x^(h-1) since x^h = 1 mod M
        xinv = ppowmod(2, h - 1, M)
        g = 2 ^ xinv  # x + x^-1
        lhs = ppowmod(g, (1 << (e - 1)) * N, M)
        rhs = ppowmod(2, h // 2, M)
        c1 = lhs == rhs
        s = (1 << e) * N
        b = (1 << (e - 1)) * N + h // 2
        c2 = ppowmod(3, s, M) == ppowmod(2, b % h, M)
        c3 = (2 * b - s) % n == h
        A3 = c1 and c2 and c3
    # A4: end-to-end in A = GF(2)[x]/(x^h - 1)
    t1 = max(2, (1 << e) + ((1 << e) & 1))
    if t1 % 2:
        t1 += 1
    xinvA = xpow_cyc(h - 1, h)
    lam = cmul(xinvA, 3, h)  # x^-1 (1 + x)
    u = cmul(xpow_cyc(t1 // 2, h), cmul(cpow(lam, t1, h), v1, h), h)
    assert (h - s) % 2 == 0
    lhs = cmul(xpow_cyc(((h - s) // 2) % h, h), u, h)
    rhs = cmul(cpow(lam, s, h), u, h)
    A4 = lhs == rhs and u != 0
    return A1, A2, A3, A4, e, q, N.bit_length()


def brute_stab(n, smax=10 ** 6):
    """A5: the set (3.2), {2b - s mod n : s >= 0, (1+x)^s = x^b mod M}, by brute force.  (1+x) is a unit mod M,
    so (1+x)^s is purely periodic in s with period T (the order); for s >= T the pairs repeat with 2b - s
    shifted by multiples of -T."""
    h = n // 2
    e = (h & -h).bit_length() - 1
    q = h >> e
    Phi = (1 << q) - 1
    M = 1
    for _ in range(1 << e):
        M = pmul(M, Phi)
    xp = {}
    v = 1
    for b in range(h):
        xp.setdefault(v, []).append(b)
        v = pmod(pmul(v, 2), M)
    base = []
    p = 1
    s = 0
    while True:
        for b in xp.get(p, []):
            base.append((2 * b - s) % n)
        p = pmod(pmul(p, 3), M)
        s += 1
        if p == 1:
            break
        if s > smax:
            return None
    T = s
    return sorted({(i - j * T) % n for i in base for j in range(n)})


if __name__ == "__main__":
    NMAX = int(sys.argv[1])
    bad = 0
    cnt = 0
    for n in range(8, NMAX + 1, 6):
        if n & (n - 1) == 0:
            continue
        r = check(n)
        ok = all(r[:4])
        cnt += 1
        bad += not ok
        if not ok or n <= 200:
            print(f"n {n} e {r[4]} q {r[5]} bits(N) {r[6]} A1 {r[0]} A2 {r[1]} A3 {r[2]} A4 {r[3]}")
    print(f"A1-A4: {cnt} ring sizes n = 6k+2 <= {NMAX} (not powers of two), {bad} failures")
    for n in range(14, 61, 6):
        if n & (n - 1) == 0:
            continue
        st = brute_stab(n)
        print(f"A5 n {n}: set (3.2) by brute force = {sorted(st) if st is not None else 'too long'}")
