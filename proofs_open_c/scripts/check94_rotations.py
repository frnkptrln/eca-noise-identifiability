"""check94_rotations.py -- rule 94, n = 6k + 2: the number of distinct cycles sigma^i C_Z (PROOF_94.md, Theorem R).

Two independent checks.

(D) Dynamics, no algebra: Z = 1^6 00 (111100)^(k-1) (cell 0 first) is iterated under rule 94 on the ring of n
    cells until a state repeats; C_Z is the set of states from the first repeated state on.  For every i in Z_n
    the test "sigma^i y0 in C_Z" (y0 a state of C_Z) gives the stabiliser Stab of C_Z under rotation; the number
    of distinct rotations is n / |Stab|.  Done for every n = 6k + 2 <= NDYN whose cycle has at most PMAX states.

(A) Algebra of the proof, for every n = 6k + 2 <= NALG:  h = n/2 = 2^e q (q odd), Phi = 1 + x + ... + x^(q-1).
    A1  gcd(v1(x), Phi^(2^e)) = 1  (pi_1(v1) is a unit; Step 2 of the proof)
    A2  the order of x modulo Phi^(2^e) is h, tested as: x^h = 1 and x^(h/p) != 1 for every prime p | h
    A3  e = 0: (1 + x)^N = 1 mod Phi with N = lcm of 2^(ord_d 2) - 1 over the d | q, d > 1 (N odd);
        e >= 1: (y + y^-1)^N = y^q mod Phi(y)^2 (the identity of Step 4), then
        (x + x^-1)^(2^(e-1) N) = x^(h/2) mod Phi(x)^(2^e).
    For n a power of two (q = 1) the proof uses Theorem D(b) of PROOF_94_zero_8.md (C_Z = {0}); (D) checks it.
Prints one line per n and ALL OK at the end if nothing failed.
Usage: python3 check94_rotations.py NDYN PMAX NALG
"""
import sys
from math import gcd

def rule94_step_cells(x, n):
    """cell by cell from the rule number, for testing the bit-parallel step"""
    y = 0
    for i in range(n):
        a, b, c = (x >> ((i - 1) % n)) & 1, (x >> i) & 1, (x >> ((i + 1) % n)) & 1
        if (94 >> (4 * a + 2 * b + c)) & 1:
            y |= 1 << i
    return y

def rule94_step_table(x, n, mask):
    l = ((x << 1) | (x >> (n - 1))) & mask
    r = ((x >> 1) | (x << (n - 1))) & mask
    y = 0
    for v in range(8):
        if (94 >> v) & 1:
            a, b, c = (v >> 2) & 1, (v >> 1) & 1, v & 1
            t = (l if a else ~l) & (x if b else ~x) & (r if c else ~r)
            y |= t
    return y & mask

def rot(x, i, n, mask):
    i %= n
    return ((x << i) | (x >> (n - i))) & mask if i else x

def word_to_int(w):
    return sum(1 << i for i, ch in enumerate(w) if ch == '1')

def Z_word(n):
    k = (n - 2) // 6
    return '1' * 6 + '00' + '111100' * (k - 1)

# ---------- GF(2)[x] arithmetic on Python ints ----------
def pmul(a, b):
    r = 0
    while b:
        if b & 1:
            r ^= a
        a <<= 1; b >>= 1
    return r

def pmod(a, m):
    dm = m.bit_length() - 1
    while a and a.bit_length() - 1 >= dm:
        a ^= m << (a.bit_length() - 1 - dm)
    return a

def pgcd(a, b):
    while b:
        a, b = b, pmod(a, b)
    return a

def ppow(a, e, m):
    r = 1; a = pmod(a, m)
    while e:
        if e & 1:
            r = pmod(pmul(r, a), m)
        a = pmod(pmul(a, a), m); e >>= 1
    return r

def ppow_plain(a, e):
    r = 1
    while e:
        if e & 1:
            r = pmul(r, a)
        a = pmul(a, a); e >>= 1
    return r

def mult_order_2(d):
    o, v = 1, 2 % d
    while v != 1:
        v = (v * 2) % d; o += 1
    return o

def primes_of(m):
    ps, p = [], 2
    while p * p <= m:
        if m % p == 0:
            ps.append(p)
            while m % p == 0:
                m //= p
        p += 1
    if m > 1:
        ps.append(m)
    return ps

def lcm(a, b):
    return a // gcd(a, b) * b

def dyn_check(n, pmax):
    mask = (1 << n) - 1
    Z = word_to_int(Z_word(n))
    seen = {}
    x, t = Z, 0
    while x not in seen:
        if t > pmax + 10 * n:
            return None
        seen[x] = t
        x = rule94_step_table(x, n, mask); t += 1
    t0 = seen[x]; period = t - t0
    cyc = [s for s, tt in seen.items() if tt >= t0]
    cycset = set(cyc)
    y0 = x
    stab = [i for i in range(n) if rot(y0, i, n, mask) in cycset]
    # no state of C_Z contains 101 (cycles with empty frozen set)
    has101 = any((rot(s, 1, n, mask) & ~s & rot(s, n - 1, n, mask)) & mask for s in cyc)
    return dict(transient=t0, period=period, stab=stab, count=n // len(stab), is_zero=(cycset == {0}), has101=has101)

def alg_check(n):
    h = n // 2
    e, q = 0, h
    while q % 2 == 0:
        q //= 2; e += 1
    if q == 1:
        return dict(skip='power of two')
    Phi = (1 << q) - 1                     # 1 + x + ... + x^(q-1) as bit mask
    M = ppow_plain(Phi, 1 << e)            # Phi^(2^e)
    k = (n - 2) // 6
    v1 = word_to_int('1110' + '110' * (k - 1))
    A1 = pgcd(M, pmod(v1, M)) == 1
    xh = ppow(2, h, M)                     # x is the int 2
    A2 = (xh == 1) and all(ppow(2, h // p, M) != 1 for p in primes_of(h))
    N = 1
    for d in range(3, q + 1, 2):
        if q % d == 0:
            N = lcm(N, (1 << mult_order_2(d)) - 1)
    if e == 0:
        A3 = ppow(0b11, N, M) == 1 and N % 2 == 1
    else:
        B = pmul(Phi, Phi)                 # Phi(y)^2
        yinv = ppow(2, 2 * q - 1, B)       # y^(2q-1) = y^-1 in GF(2)[y]/Phi^2 (y^(2q) = 1 there)
        G = 2 ^ yinv
        lhs = ppow(G, N, B)
        rhs = ppow(2, q, B)
        ok1 = lhs == rhs
        xinv = ppow(2, h - 1, M)
        Gx = 2 ^ xinv
        ok2 = ppow(Gx, (1 << (e - 1)) * N, M) == ppow(2, h // 2, M)
        A3 = ok1 and ok2 and N % 2 == 1
    return dict(A1=A1, A2=A2, A3=A3, e=e, q=q)

def main():
    ndyn, pmax, nalg = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    # the bit-parallel step against the cell-by-cell step, on random states
    import random
    rnd = random.Random(1)
    fails = 0
    for n in (3, 4, 8, 14, 20, 33, 64):
        mask = (1 << n) - 1
        for _ in range(2000):
            x = rnd.getrandbits(n)
            if rule94_step_table(x, n, mask) != rule94_step_cells(x, n):
                fails += 1
    print(f"# bit-parallel step = cell-by-cell step on 14000 random states: {'OK' if fails == 0 else 'FAIL'}")
    print("# (D) dynamics")
    for n in range(8, ndyn + 1, 6):
        pw = (n & (n - 1)) == 0
        r = dyn_check(n, pmax)
        if r is None:
            print(f"n={n} D: period above {pmax}, not followed")
            continue
        expect = 1 if pw else n // 2
        ok = (r['count'] == expect) and (r['is_zero'] == pw) and (not r['has101']) and \
             (pw or r['stab'] == [0, n // 2])
        fails += not ok
        print(f"n={n} D: transient={r['transient']} period={r['period']} stabiliser={r['stab']} "
              f"rotations={r['count']} expected={expect} C_Z=={{0}}:{r['is_zero']} no101:{not r['has101']} "
              f"{'OK' if ok else 'FAIL'}")
    print("# (A) algebra")
    nal = 0
    for n in range(8, nalg + 1, 6):
        r = alg_check(n)
        if 'skip' in r:
            print(f"n={n} A: power of two, C_Z = {{0}} (Theorem D(b) of PROOF_94_zero_8.md)")
            continue
        ok = r['A1'] and r['A2'] and r['A3']
        fails += not ok; nal += 1
        if n <= 200 or not ok:
            print(f"n={n} A: e={r['e']} q={r['q']} A1={r['A1']} A2={r['A2']} A3={r['A3']} {'OK' if ok else 'FAIL'}")
    print(f"# algebra checked for {nal} ring sizes n = 6k+2 <= {nalg} that are not powers of two")
    print("ALL OK" if fails == 0 else f"FAILURES: {fails}")

if __name__ == '__main__':
    main()
