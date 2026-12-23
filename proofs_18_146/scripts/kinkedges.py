"""kinkedges.py -- kinks and the one-flip graph at the ring sizes n = 2^k and 2^k - 1 (Section 6 of PROOF_18_146.md).

A kink of a state is a pair of cyclically consecutive ones with an even number of zeros between them.  The program
reads the class file and the edge file that big18.c writes (big18 N CLASSFILE EDGEFILE) and prints, for rule 18 and
rule 146, how many rotation classes of cycles other than {0} and {1} have a given number of kinks (counted in the
least state of one cycle of the class), how many of them have an edge of G1 to {0}, and how many have an edge to a
cycle with fewer kinks.  For every class without an edge to {0} it prints the length of its cycles and the numbers
of zeros between the consecutive ones of that state.

Usage: python3 kinkedges.py DIR N [N ...]      (DIR holds classes_N.txt and edges_N.txt)
"""
import os, sys
from collections import Counter


def main():
    d = sys.argv[1]
    for n in map(int, sys.argv[2:]):
        cls = [l.split() for l in open(os.path.join(d, f'classes_{n}.txt'))]
        kinks = {int(c[0]): int(c[9]) for c in cls}
        ncls = len(cls)
        for rule in (18, 146):
            out = {}
            for l in open(os.path.join(d, f'edges_{n}.txt')):
                r, a, b = map(int, l.split())
                if r == rule:
                    out.setdefault(a, set()).add(b)
            total, direct, fewer, noedge = Counter(), Counter(), Counter(), []
            for a in range(1, ncls):
                k = kinks[a]
                total[k] += 1
                nb = [b for b in out.get(a, ()) if b < ncls]          # b = ncls is {1}; no edge enters it
                direct[k] += int(0 in nb)
                fewer[k] += int(any(kinks[b] < k for b in nb))
                if 0 not in nb:
                    noedge.append(a)
            print(f'n={n} rule={rule} classes_other_than_zero={ncls - 1}')
            for k in sorted(total):
                print(f'  kinks={k} classes={total[k]} with_edge_to_zero={direct[k]} with_edge_to_fewer_kinks={fewer[k]}')
            for a in noedge:
                x = int(cls[a][1])
                ones = [i for i in range(n) if (x >> i) & 1]
                gaps = [(ones[(k + 1) % len(ones)] - ones[k] - 1) % n for k in range(len(ones))]
                print(f'  no_edge_to_zero: length={cls[a][2]} kinks={kinks[a]} gaps={"-".join(map(str, gaps))}')


if __name__ == '__main__':
    main()
