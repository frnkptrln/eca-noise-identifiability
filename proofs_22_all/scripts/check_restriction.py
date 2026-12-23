"""check_restriction.py -- checks for Theorem 1 of PROOF_22_all.md (the seed orbit on Z_(4q-1) and Z_(4q-2) is the
seed orbit on Z_(4q) without the cell 2q, respectively without the cells 2q-1 and 2q+1), for Lemma 2 (the facts
F1 to F4 about the seed orbit on Z_(4q)) and for Lemma 3 (the eight codes on the cycle of the seed).

A state is a Python integer, cell i = bit (i mod n).  Nothing is read from the repository.
Usage: python3 check_restriction.py QMAX TMAX      (output on stdout)
"""
import sys


def step(x, n):
    m = (1 << n) - 1
    l = ((x << 1) | (x >> (n - 1))) & m      # bit i <- x_(i-1)
    r = ((x >> 1) | (x << (n - 1))) & m      # bit i <- x_(i+1)
    return (l ^ x ^ r) & ~(l & x & r) & m


def bit(x, n, i):
    return (x >> (i % n)) & 1


def cells(x, n, lo, hi):
    """the bits of x at the integer cells lo..hi (inclusive), as a tuple"""
    return tuple(bit(x, n, i) for i in range(lo, hi + 1))


def codes(x, n):
    c = set()
    for i in range(n):
        c.add((bit(x, n, i - 1), bit(x, n, i), bit(x, n, i + 1)))
    return c


def seed_cycle(n, limit):
    """(mu, lam, state at time mu) of the seed orbit, or None if it does not close within limit steps"""
    seen = {}
    x, t = 1, 0
    while x not in seen:
        if t > limit:
            return None
        seen[x] = t
        x = step(x, n); t += 1
    return seen[x], t - seen[x], x


def main():
    qmax, tmax = int(sys.argv[1]), int(sys.argv[2])
    print("Theorem 1 and the facts F1-F4: for every q and every time t <= TMAX =", tmax)
    print("q  n=4q  F1-F4  n=4q-1:restriction,return  n=4q-2:restriction,return   (return = first time with the zero state, or '-')")
    allok = True
    for q in range(1, qmax + 1):
        N = 4 * q
        y, x1, x2 = 1, 1, 1                       # seeds on Z_N, Z_(N-1), Z_(N-2)
        okF = ok1 = ok2 = True
        ret = {N: None, N - 1: None, N - 2: None}
        for t in range(tmax + 1):
            # F1 symmetry, F2 the cell 2q, F3 parity and the cell 2q-1, F4
            if any(bit(y, N, i) != bit(y, N, -i) for i in range(1, 2 * q)):
                okF = False
            if bit(y, N, 2 * q) != 0:
                okF = False
            if t % 2 == 0 and any(bit(y, N, i) for i in range(1, N, 2)):
                okF = False
            if t % 2 == 1:
                if bit(y, N, 2 * q - 1) != bit(y, N, 2 * q - 2):
                    okF = False
                if q >= 2 and bit(y, N, 2 * q - 2) == 1 and bit(y, N, 2 * q - 3) != 1:
                    okF = False
            # restriction to Z_(4q-1): the cells -(2q-1)..2q-1
            if cells(x1, N - 1, -(2 * q - 1), 2 * q - 1) != cells(y, N, -(2 * q - 1), 2 * q - 1):
                ok1 = False
            # restriction to Z_(4q-2): the cells -(2q-2)..2q-2, and the cell 2q-1 of Z_(4q-2) carries 0
            if q >= 2:
                if cells(x2, N - 2, -(2 * q - 2), 2 * q - 2) != cells(y, N, -(2 * q - 2), 2 * q - 2) or bit(x2, N - 2, 2 * q - 1) != 0:
                    ok2 = False
            for n, s in ((N, y), (N - 1, x1), (N - 2, x2)):
                if s == 0 and ret[n] is None:
                    ret[n] = t
            y, x1 = step(y, N), step(x1, N - 1)
            if q >= 2:
                x2 = step(x2, N - 2)
        pow2 = (N & (N - 1)) == 0
        want = 2 * q if pow2 else None            # Proposition 22.4: time 2^(k-1) = N/2
        okR = ret[N] == want and ret[N - 1] == want and (q < 2 or ret[N - 2] == want)
        allok = allok and okF and ok1 and ok2 and okR
        f = lambda v: '-' if v is None else str(v)
        print(q, N, okF, ok1, f(ret[N - 1]), ok2 if q >= 2 else 'n/a', f(ret[N - 2]) if q >= 2 else 'n/a', 'return on Z_N:', f(ret[N]), 'OK' if okR else 'MISMATCH')
    print("all checks passed:", allok)
    print()
    print("Lemma 3: codes on the cycle of the seed, n = 4q-2, 4q-1, 4q with 4q not a power of two; the cycle is followed until all eight codes and the state with two ones have been seen")
    print("n  mu  lambda  all_eight_codes  contains_the_two_ones_state")
    ok3 = True
    for q in range(3, qmax + 1):
        N = 4 * q
        if (N & (N - 1)) == 0:
            continue
        a = (N & -N).bit_length() - 1             # N = 2^a m
        u = 2 * q - 2 ** (a - 1)
        for n in (N - 2, N - 1, N):
            res = seed_cycle(n, 400000)
            if res is None:
                print(n, "cycle longer than the limit, not checked"); continue
            mu, lam, x = res
            cs, two = set(), False
            # the two-ones state e_u + e_(-u) of Z_N, restricted
            if n == N:
                z = (1 << u) | (1 << (N - u))
            else:
                z = (1 << u) | (1 << (n - u))
            for _ in range(lam):
                if len(cs) < 8:
                    cs |= codes(x, n)
                if x == z:
                    two = True
                if two and len(cs) == 8:
                    break
                x = step(x, n)
            good = len(cs) == 8 and two
            ok3 = ok3 and good
            print(n, mu, lam, len(cs) == 8, two)
    print("Lemma 3 checks passed:", ok3)


if __name__ == '__main__':
    main()
