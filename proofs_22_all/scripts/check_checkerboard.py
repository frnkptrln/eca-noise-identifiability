"""check_checkerboard.py -- checks for Proposition 7 of PROOF_22_all.md (one flip of a checkerboard state).

c = the checkerboard state with ones at the even cells of Z_n (n even), h = n/2, x_t = F^t(c + e_0).
 (H)  for 0 <= t <= h-2:  x_t equals the seed state of the line at time t+2 on the cells |i| <= t+1 and c elsewhere;
 (a)  n = 2 (mod 4):  x_(h-2) = F^h(e_0);
 (b)  n = 0 (mod 4):  x_(h-2+s) = F^(h+s)(e_0) + F^s(e_h)  (sum mod 2) for 0 <= s <= SMAX;
      n a power of two:  x_(h-2) = e_h, and the orbit reaches the zero state at time n-2.
A state is a Python integer, cell i = bit (i mod n).  Usage: python3 check_checkerboard.py NMAX SMAX
"""
import sys


def step(x, n):
    m = (1 << n) - 1
    l = ((x << 1) | (x >> (n - 1))) & m
    r = ((x >> 1) | (x << (n - 1))) & m
    return (l ^ x ^ r) & ~(l & x & r) & m


def bit(x, n, i):
    return (x >> (i % n)) & 1


def main():
    nmax, smax = int(sys.argv[1]), int(sys.argv[2])
    print("n  (H)  (a) or (b)  remark")
    allok = True
    for n in range(4, nmax + 1, 2):
        h = n // 2
        c = sum(1 << i for i in range(0, n, 2))
        x = c ^ 1
        # the seed of the line, on a ring that is too large to wrap within h+1 steps
        M = 2 * (h + 3) + 1
        yl = 1
        for _ in range(2):
            yl = step(yl, M)
        okH = True
        for t in range(0, h - 1):                      # t = 0 .. h-2
            for i in range(-(h - 1), h + 1):           # the cells of Z_n as integers -(h-1) .. h
                want = bit(yl, M, i) if abs(i) <= t + 1 else (1 if i % 2 == 0 else 0)
                if bit(x, n, i) != want:
                    okH = False
            if t < h - 2:
                x = step(x, n); yl = step(yl, M)
        # now x = x_(h-2)
        seed = 1
        for _ in range(h):
            seed = step(seed, n)                       # F^h(e_0)
        remark = ''
        if n % 4 == 2:
            ok2 = (x == seed)
        else:
            ok2 = True
            a, b, z = seed, 1 << h, x                  # F^(h+s) e_0, F^s e_h, x_(h-2+s)
            for s in range(smax + 1):
                if z != a ^ b:
                    ok2 = False
                a, b, z = step(a, n), step(b, n), step(z, n)
            if n & (n - 1) == 0:
                z, t = x, h - 2
                if x != 1 << h:
                    ok2 = False
                while z and t < 4 * n:
                    z = step(z, n); t += 1
                if z != 0 or t != n - 2:
                    ok2 = False
                remark = 'power of two: x_(h-2) = e_h, zero state at time %d' % t
        allok = allok and okH and ok2
        print(n, okH, ok2, remark)
    print("all checks passed:", allok)


if __name__ == '__main__':
    main()
