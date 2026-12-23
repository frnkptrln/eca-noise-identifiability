"""kappa_cycles.py -- the cycles of rule 122 by their number kappa of runs of odd length, from out/q122_N.classes.txt.

kappa is the same for all states of a cycle other than CB (Lemma 11 of PROOF_122_even.md: it cannot grow along the
orbit) and for all rotations of a cycle; it is computed here from the representative state of every rotation class.
The cycle {0} has kappa = 0 and the checkerboard cycle has kappa = n. One line per even n:
    n | kappa: number of cycles (all rotations counted) ... | the same for the cycles of the closed class K

Usage: python3 scripts/kappa_cycles.py > out/kappa_cycles.txt
"""
import glob, os, re
from collections import Counter

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def kappa(x, n):
    b = x ^ ((x >> 1) | ((x & 1) << (n - 1)))          # walls
    pos = [i for i in range(n) if (b >> i) & 1]
    if not pos:
        return 0
    return sum(1 for a, c in zip(pos, pos[1:] + [pos[0] + n]) if (c - a) & 1)


def main():
    ns = sorted(int(re.search(r'q122_(\d+)\.classes', p).group(1)) for p in glob.glob(os.path.join(HERE, 'out', 'q122_*.classes.txt')))
    print('n | cycles by kappa | cycles of the closed class by kappa')
    for n in ns:
        if n % 2:
            continue
        allc, inK = Counter(), Counter()
        for line in open(os.path.join(HERE, 'out', 'q122_%d.classes.txt' % n)):
            f = line.split()
            k = kappa(int(f[1], 16), n)
            allc[k] += int(f[3])
            if f[6] == '1':
                inK[k] += int(f[3])
        fmt = lambda c: '  '.join('%d: %d' % kv for kv in sorted(c.items()))
        print('%d | %s | %s' % (n, fmt(allc), fmt(inK)))


if __name__ == '__main__':
    main()
