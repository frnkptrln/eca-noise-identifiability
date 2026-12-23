"""kinkpath.py -- the construction in the proof of Theorem 12 of PROOF_18_146.md, carried out for every cycle with at
least one kink on small rings.

For a cycle D of rule 18 with kappa >= 1 kinks and a state y_0 of D, u_0 is the state on n + kappa cells with one
zero added to every kink (Proposition 9), with its ones on even cells.  The proof of Proposition 7(b) gives even
cells j_1, ..., j_r (the ones of u_0) and periodic states x_i = pi(x_(i-1) + e_(j_i)) of rule 90, x_0 = u_0, x_r = 0.
Step i of the construction flips one cell of a state y_(i-1) of the present cycle (Claim A of the proof) and follows
the orbit of the flip under the rule (18 or 146).  The program checks at every step what the proof asserts:
  * the flip z has fewer kinks than D, or it has as many and its kink-free image is x_(i-1) + e_(j_i) up to rotation;
  * z contains no 111;
  * the orbit of z ends on a cycle with fewer kinks, or on a cycle with a state whose kink-free image is x_i;
and that a cycle with fewer kinks is reached at some step.

Usage: python3 kinkpath.py NMIN NMAX
One line per rule and ring size: rule n cycles_with_kinks reached_fewer_kinks most_flips_used; last line all_ok.

Usage: python3 kinkpath.py sample N COUNT SEED
The same construction, for both rules, from one state of the cycle on which the orbit of each of COUNT random states
ends (Python's random.Random(SEED); a state is n random bits, and for every second state the bitwise AND of two such
words).  One line: n, the number of states whose cycle is {0} or has no kink (nothing to do), the number of cycles
with kinks tried, for how many the construction reached a cycle with fewer kinks under both rules, most flips used.
"""
import random
import sys
from seeds import step


def gaps_from(x, n):
    """(cells of the ones in increasing order, gap after each one)"""
    ones = [i for i in range(n) if (x >> i) & 1]
    return ones, [(ones[(k + 1) % len(ones)] - ones[k] - 1) % n for k in range(len(ones))]


def kappa(x, n):
    return sum(1 for g in gaps_from(x, n)[1] if g % 2 == 0) if x else 0


def necklace(seq):
    return min(tuple(seq[i:] + seq[:i]) for i in range(len(seq))) if seq else ()


def phi_gaps(g):
    return [h + 1 if h % 2 == 0 else h for h in g]


def build(g):
    x, pos = 0, 0
    for h in g:
        x |= 1 << pos; pos += h + 1
    return x, pos


def periodic_states(rule, n):
    s = set(range(1 << n))
    while True:
        t = {step(rule, x, n) for x in s}
        if t == s:
            return s
        s = t


def end_cycle(rule, x, n):
    seen, path = {}, []
    while x not in seen:
        seen[x] = len(path); path.append(x); x = step(rule, x, n)
    return path[seen[x]:]


def proj(w, N):
    """pi(w) for a state w on even cells of the ring of N cells: the periodic state with the same image under H^M"""
    H = lambda v: step(90, step(90, v, N), N)
    M = N // 2
    v = w
    for _ in range(M):
        v = H(v)
    lam, t = 1, H(v)
    while t != v:
        t = H(t); lam += 1
    for _ in range((-M) % lam):
        v = H(v)
    return v


def construct(rule, y0, n):
    """returns the number of flips used until a cycle with fewer kinks is reached, or raises AssertionError"""
    k = kappa(y0, n)
    N = n + k
    x, total = build(phi_gaps(gaps_from(y0, n)[1]))
    assert total == N and proj(x, N) == x
    y = y0
    js = [j for j in range(N) if (x >> j) & 1]
    for used, j in enumerate(js, 1):
        # align y with x: a cyclic shift of the ones of x that matches the gaps
        ones_y, gy = gaps_from(y, n)
        ones_x, gx = gaps_from(x, N)
        pg = phi_gaps(gy)
        shift = next(s for s in range(len(gx)) if gx[s:] + gx[:s] == pg)        # one k of y <-> one (k + shift) of x
        if (x >> j) & 1:                                                       # Claim A, case A
            kx = ones_x.index(j)
            m = ones_y[(kx - shift) % len(ones_y)]
        else:                                                                  # case B
            kx = max(i for i in range(len(ones_x)) if ones_x[i] < j) if any(c < j for c in ones_x) else len(ones_x) - 1
            o = (j - ones_x[kx]) % N
            ky = (kx - shift) % len(ones_y)
            g = gy[ky]
            assert o % 2 == 0 and 2 <= o <= g
            m = (ones_y[ky] + o) % n
            q = ones_y[(ky + 1) % len(ones_y)]
            if g % 2 == 0 and o == g and (y >> ((q + 1) % n)) & 1:
                m = q
        z = y ^ (1 << m)
        assert all(not ((z >> i) & (z >> ((i + 1) % n)) & (z >> ((i + 2) % n)) & 1) for i in range(n))     # no 111
        w = x ^ (1 << j)
        if kappa(z, n) == k:
            assert necklace(phi_gaps(gaps_from(z, n)[1])) == necklace(gaps_from(w, N)[1])
        else:
            assert kappa(z, n) < k
        cyc = end_cycle(rule, z, n)
        if kappa(cyc[0], n) < k:
            return used
        x = proj(w, N)
        assert x != 0
        want = necklace(gaps_from(x, N)[1])
        y = next(s for s in cyc if necklace(phi_gaps(gaps_from(s, n)[1])) == want)
    raise AssertionError('no cycle with fewer kinks reached')


def sample(n, count, seed):
    rng = random.Random(seed)
    nothing = tried = good = most = 0
    for i in range(count):
        x = rng.getrandbits(n)
        if i % 2:
            x &= rng.getrandbits(n)
        c = end_cycle(18, x, n)
        y = c[rng.randrange(len(c))]
        if y == 0 or kappa(y, n) == 0:
            nothing += 1
            continue
        tried += 1
        try:
            most = max(most, construct(18, y, n), construct(146, y, n))
            good += 1
        except (AssertionError, StopIteration):
            pass
    print(f'n={n} count={count} seed={seed} nothing_to_do={nothing} cycles_with_kinks_tried={tried} reached_fewer_kinks={good} most_flips_used={most}')


def main():
    if sys.argv[1] == 'sample':
        sample(int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]))
        return
    nmin, nmax = int(sys.argv[1]), int(sys.argv[2])
    ok = True
    for rule in (18, 146):
        for n in range(nmin, nmax + 1):
            per = periodic_states(18, n)
            seen, ncyc, good, most = set(), 0, 0, 0
            for y0 in sorted(per):
                if y0 in seen or y0 == 0:
                    continue
                c = end_cycle(18, y0, n)
                seen.update(c)
                if kappa(y0, n) == 0:
                    continue
                ncyc += 1
                for y in c:                      # the construction from every state of the cycle
                    try:
                        most = max(most, construct(rule, y, n))
                    except (AssertionError, StopIteration):
                        ok = False
                        break
                else:
                    good += 1
            print(rule, n, ncyc, good, most)
    print('all_ok', int(ok))


if __name__ == '__main__':
    main()
