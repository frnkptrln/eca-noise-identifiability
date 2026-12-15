"""dist22.py -- rule 22: the statement R(n) of the paper (every cycle has a directed path of G1 to {0}) and the
largest G1 distance to {0}, from the cycle and edge files of g1ring.  Also: is {{0}} the closed class (zero selected
alone, by Theorem A), and do the cycles of the closed class contain all eight codes.
Usage: python3 dist22.py CYCDIR N [N ...]
"""
import sys, os
from collections import deque

def main():
    cyc_dir = sys.argv[1]
    print("n  cycles  R(n)  max_distance_to_zero  closed_class_size  zero_alone  codes_on_K_all")
    allok = True
    for n in map(int, sys.argv[2:]):
        rows = [list(map(int, l.split())) for l in open(os.path.join(cyc_dir, f"c22_{n}.txt"))]
        zero = [r[0] for r in rows if r[1] == 0][0]
        rev = {}
        for l in open(os.path.join(cyc_dir, f"e22_{n}.txt")):
            a, b = map(int, l.split()[:2])
            rev.setdefault(b, []).append(a)
        dist = {zero: 0}
        dq = deque([zero])
        while dq:
            v = dq.popleft()
            for u in rev.get(v, []):
                if u not in dist:
                    dist[u] = dist[v] + 1; dq.append(u)
        Rn = len(dist) == len(rows)
        K = [r for r in rows if r[5] == 1]
        codes = 0
        for r in K:
            codes |= r[3]
        print(n, len(rows), Rn, max(dist.values()), len(K), len(K) == 1 and K[0][0] == zero, codes == 0xFF)
    print("done")

if __name__ == '__main__':
    main()
