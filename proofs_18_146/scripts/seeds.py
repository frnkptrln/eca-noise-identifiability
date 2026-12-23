"""seeds.py -- the orbits of e_0 and of e_0 + e_1 under rules 18 and 146 on the ring of n cells, and the comparison with
rule 90 that Lemmas 5 and 6 of PROOF_18_146.md prove.

States are integers, cell i = bit i (as in the paper: (Fx)_i = f(x_(i-1), x_i, x_(i+1))).

Usage: python3 seeds.py NMIN NMAX
One line per ring size n:
  n  seed18 seed146  t0  special  dseed18 dseed146  dspecial  cyc11  conj
seed18, seed146   1 iff the orbit of e_0 under the rule reaches the zero state
t0                the number of steps after which it does (rule 18), or - if it does not
special           1 iff n is a power of two or one less than a power of two        (Lemma 5: seed = special)
dseed18, dseed146 1 iff the orbit of e_0 + e_1 reaches the zero state
dspecial          1 iff n is even and n + 2 is a power of two                      (Lemma 6: dseed = dspecial for even n)
cyc11             1 iff the cycle on which the orbit of e_0 + e_1 under rule 18 ends has a state with two adjacent ones
conj              1 iff, for the first 4n steps,
                    n even: F18^t(e_0) = F90^t(e_0) on n cells, and F18^t(e_0 + e_1) is F90^(t+1)(e_0) on n + 2 cells with
                            the cells 0 and n/2 + 1 deleted and the two halves glued as in Lemma 6;
                    n odd:  F18^t(e_0) is F90^t(e_0) on n + 1 cells with the cell (n+1)/2 deleted (Lemma 5);
                  and rule 146 gives the same states as rule 18 on these orbits.
The last line says whether seed = special for all n, dseed = dspecial for all even n, cyc11 = 1 for every power of two
n >= 4, and conj = 1 for all n.
"""
import sys


def rot(x, n, M):
    return ((x << 1) | (x >> (n - 1))) & M, ((x >> 1) | (x << (n - 1))) & M     # bit i <- x_(i-1), bit i <- x_(i+1)


def step(rule, x, n):
    M = (1 << n) - 1
    l, r = rot(x, n, M)
    if rule == 90:
        return l ^ r
    y = ~x & (l ^ r) & M
    if rule == 146:
        y |= x & l & r
    return y


def orbit_end(rule, x, n):
    """(reaches zero, number of steps to zero or None, states of the cycle on which the orbit ends)"""
    seen = {}
    path = []
    while x not in seen:
        seen[x] = len(path)
        path.append(x)
        x = step(rule, x, n)
    cyc = path[seen[x]:]
    zero = cyc == [0]
    return zero, (seen[x] if zero else None), cyc


def has11(x, n):
    M = (1 << n) - 1
    return (x & rot(x, n, M)[0]) != 0


def pow2(n):
    return n >= 1 and (n & (n - 1)) == 0


def cell(u, i, N):
    return (u >> (i % N)) & 1


def conj_ok(n):
    T = 4 * n
    ok = True
    if n % 2 == 0:
        x = y = 1
        for t in range(T):
            ok &= (x == y)
            ok &= step(146, x, n) == step(18, x, n)
            x = step(18, x, n); y = step(90, y, n)
        # e_0 + e_1 on n cells and rule 90 on N = n + 2 cells, Lemma 6(b): x_i = u_i (1 <= i <= L), x_(1-i) = u_i
        N = n + 2; L = n // 2
        x = 3; u = step(90, 1, N)
        for t in range(T):
            img = 0
            for i in range(1, L + 1):
                b = cell(u, i, N)
                img |= b << i
                img |= b << ((1 - i) % n)
            ok &= (x == img)
            ok &= step(146, x, n) == step(18, x, n)
            x = step(18, x, n); u = step(90, u, N)
    else:
        N = n + 1; a = N // 2
        x = 1; u = 1
        for t in range(T):
            img = 0                                   # cells -(a-1)..(a-1) of u, the cell a deleted
            for i in range(-(a - 1), a):
                img |= cell(u, i, N) << (i % n)
            ok &= (x == img)
            ok &= step(146, x, n) == step(18, x, n)
            x = step(18, x, n); u = step(90, u, N)
    return ok


def main():
    nmin, nmax = int(sys.argv[1]), int(sys.argv[2])
    allok = True
    for n in range(nmin, nmax + 1):
        z18, t0, _ = orbit_end(18, 1, n)
        z146, _, _ = orbit_end(146, 1, n)
        special = pow2(n) or pow2(n + 1)
        d18, _, cyc = orbit_end(18, 3, n)
        d146, _, _ = orbit_end(146, 3, n)
        dspecial = n % 2 == 0 and pow2(n + 2)
        c11 = any(has11(s, n) for s in cyc)
        cj = conj_ok(n)
        print(n, int(z18), int(z146), t0 if t0 is not None else '-', int(special), int(d18), int(d146), int(dspecial), int(c11), int(cj))
        allok &= (z18 == special) and (z146 == special) and cj
        if n % 2 == 0:
            allok &= (d18 == dspecial) and (d146 == dspecial)
        if pow2(n) and n >= 4:
            allok &= c11
    print('all_as_proved', int(allok))


if __name__ == '__main__':
    main()
