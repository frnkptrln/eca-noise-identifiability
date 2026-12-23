"""kinks122.py -- states without the code 010, by their number of odd runs, and whether their orbit reaches the zero state.

For every even n in the range and every non-constant state x without the code 010: kappa(x) = the number of maximal
runs of odd length, and the fate of the orbit of x (dead = it reaches the zero state). Also checked on every such state
(Lemma 1 of PROOF_122_even.md): F(x) has no 010, (Fx)_i = 1 exactly at the first and last cells of the runs of x, and
kappa(F x) <= kappa(x).

Usage: python3 scripts/kinks122.py [NMAX]      (default 18; all 2^n states, pure Python)
"""
import sys
from collections import Counter


def table(n):
    mask = (1 << n) - 1
    rl = lambda x: ((x << 1) | (x >> (n - 1))) & mask
    rr = lambda x: ((x >> 1) | (x << (n - 1))) & mask

    def step(x):
        l, r = rl(x), rr(x)
        return (l | r) & ~(l & x & r) & mask

    def kappa(x):
        b = x ^ rr(x)                      # b_i = x_i + x_(i+1): the walls
        pos = [i for i in range(n) if (b >> i) & 1]
        if not pos:
            return 0
        return sum(1 for a, c in zip(pos, pos[1:] + [pos[0] + n]) if (c - a) & 1)

    fate = {0: True}
    res = Counter()
    lemma1 = True
    for x in range(1, mask):
        if ~rl(x) & x & ~rr(x) & mask:
            continue                        # contains 010
        y = step(x)
        ends = (x ^ rl(x)) | (x ^ rr(x))    # cells with a different neighbour
        if y != ends & mask or (~rl(y) & y & ~rr(y) & mask) or kappa(y) > kappa(x):
            lemma1 = False
        path = []
        z = x
        while z not in fate:
            fate[z] = None
            path.append(z)
            z = step(z)
        f = fate[z] if fate[z] is not None else False
        for w in path:
            fate[w] = f
        res[(kappa(x), 'dead' if fate[x] else 'alive')] += 1
    return res, lemma1


def main():
    nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 18
    print('n; Lemma 1 holds on every state without 010; then kappa: dead/alive')
    for n in range(4, nmax + 1, 2):
        res, ok = table(n)
        ks = sorted({k for k, _ in res})
        print(n, ok, '  '.join('%d: %d/%d' % (k, res[(k, 'dead')], res[(k, 'alive')]) for k in ks))


if __name__ == '__main__':
    main()
