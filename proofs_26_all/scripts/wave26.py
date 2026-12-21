"""Proposition 5 and Theorem 6 of PROOF_26_all.md, tested with the rule itself (its number, no formula of the proof).

wave(n, a, p): the state y of Proposition 5 with p = 1 or 2 short domains and long domains of length 2^(a+1) + 1.
Checked for every admissible (a, p) with n < nmax:
  * F^(2^a+1) y = sigma^(2^a) y (so y is periodic), and a state of the orbit of y contains 111;
  * y has exactly p short domains, and one flip of y gives a state without short domains (a domain state);
  * that domain state is periodic too (its orbit returns to it; only for n < nperiod, the period can be long).
Then the arithmetic: W by its three congruences and by the search over (a, p, M); the powers of two; the values of k*.
"""
import json, sys


def F(x):
    n = len(x)
    return [26 >> (4 * x[i - 1] + 2 * x[i] + x[(i + 1) % n]) & 1 for i in range(n)]


def rotate(x, k):                          # (sigma^k x)_i = x_(i-k)
    k %= len(x)
    return x[len(x) - k:] + x[:len(x) - k]


def domains(x):                            # list of (source, length); a source has an odd distance from the preceding one
    n = len(x)
    q = [i for i, v in enumerate(x) if v]
    s = [q[i] for i in range(len(q)) if ((q[i] - q[i - 1] - 1) % n + 1) % 2]
    return [(s[i], (s[(i + 1) % len(s)] - s[i] - 1) % n + 1) for i in range(len(s))]


def has111(x):
    return any(x[i - 1] and x[i] and x[(i + 1) % len(x)] for i in range(len(x)))


def admissible(n):                         # all (a, p) with p in {1, 2} that Theorem 4 allows and Proposition 5 realises
    out = []
    for a in range(0, 20):
        d = 2 ** (a + 1) + 1
        for p in (1, 2):
            if n - p < d or (n - p) % d:
                continue
            M = (n - p) // d
            if a == 0 and p == 2 or a >= 1 and M % 2 ** a == 0 and (M // 2 ** a - p) % 2 == 0:
                out.append((a, p))
    return out


def binom_odd(N, k):                       # Lucas
    return (N & k) == k


def wave(n, a, p):
    r, d = 2 ** a, 2 ** (a + 1) + 1
    M = (n - p) // d
    y = [0] * n
    for i in range(p):
        y[i] = 1
    for i in range(1, M + 1):
        s = p + (i - 1) * d
        y[s] = 1
        for k in range(1, r + 1):
            y[s + 2 * k] = int(binom_odd((M - i) * (r + 1), k))
    return y


def in_W(n):
    if n >= 5 and n % 3 == 2:
        return True
    for b in range(2, 20):
        B = 2 ** b * (2 ** b + 1)
        if n > 2 and n % B == 2 or n % B == 1 + B // 2:
            return True
    return False


def power_of_two(n):
    return n & (n - 1) == 0


def kstar(n):                              # Theorem 6
    if power_of_two(n):
        return 2 if n.bit_length() % 2 == 1 else 1
    return 0 if in_W(n) else 1


def check(nmax, nperiod):
    done, bad = 0, []
    for n in range(3, nmax):
        for a, p in admissible(n):
            r = 2 ** a
            y = wave(n, a, p)
            w, seen = y, has111(y)
            for _ in range(r + 1):
                w = F(w)
                seen = seen or has111(w)
            x = list(y)
            x[p - 1] = 0
            ok = w == rotate(y, r) and seen
            ok = ok and sum(1 for _, l in domains(y) if l == 1) == p
            ok = ok and domains(x) and min(l for _, l in domains(x)) >= 3
            if n < nperiod:
                w, t = F(x), 1
                while w != x and t < 10 ** 5:
                    w, t = F(w), t + 1
                ok = ok and w == x
            done += 1
            if not ok:
                bad.append((n, a, p))
    return done, bad


if __name__ == '__main__':
    nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 1200
    done, bad = check(nmax, 80)
    print('waves tested: %d, all admissible (n, a, p) with n < %d; failures: %s' % (done, nmax, bad))
    diff = [n for n in range(3, 200000) if in_W(n) != bool(admissible(n))]
    print('W by the congruences = W by the search over (a, p), 3 <= n < 200000; differences:', diff[:5])
    pw = [k for k in range(2, 60) if in_W(2 ** k) != (k % 2 == 1)]
    print('2^k in W iff k odd, 2 <= k < 60; exceptions:', pw)
    fermat = [2 ** 2 ** e + 1 for e in range(5)]
    ev = [n for n in range(4, 200000, 2) if in_W(n) != any((n - 2) % (f * (f - 1)) == 0 for f in fermat)]
    print('even n < 200000: n in W iff n - 2 is a multiple of f(f - 1) for a Fermat number f; exceptions:', ev[:5])
    print('n <= 130 in W:', [n for n in range(3, 131) if in_W(n)])
    print('of these not 2 mod 3:', [n for n in range(3, 131) if in_W(n) and n % 3 != 2])
    print('k* for n = 3..30:', json.dumps({n: kstar(n) for n in range(3, 31)}))
    for n, a, p in ((22, 1, 2), (31, 1, 1), (37, 2, 1), (42, 1, 2)):
        print('y for n = %d, a = %d, p = %d: %s' % (n, a, p, ''.join(map(str, wave(n, a, p)))))
