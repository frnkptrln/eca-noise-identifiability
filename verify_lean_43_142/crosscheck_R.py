"""Cross-check of System.dist_from against Dijkstra on the complete graph of steps (weight H(Fx, y)), n <= 6."""
import heapq, sys
from model import System, CODES, contains
def dijkstra(s, A):
    n = s.n; S = 1 << n
    d = [10**9] * S; pq = []
    for a in A: d[a] = 0; heapq.heappush(pq, (0, a))
    while pq:
        c, x = heapq.heappop(pq)
        if c > d[x]: continue
        fx = int(s.F[x])
        for y in range(S):
            w = c + bin(fx ^ y).count("1")
            if w < d[y]: d[y] = w; heapq.heappush(pq, (w, y))
    return d
bad = 0
for n in (4, 5, 6):
    for N in (43, 142):
        s = System(N, n)
        for C in s.cycles:
            a = s.dist_from(C); b = dijkstra(s, C)
            bad += sum(int(a[y]) != b[y] for y in range(1 << n))
        print(f"rule {N} n={n}: {len(s.cycles)} cycles, distance tables compared")
print("mismatches:", bad)
