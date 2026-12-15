"""analyze26.py -- rule 26 on an even ring: types of the cycles, the closed class, and the G1 edges from cycles
without 111 into cycles with 111 (PROOF_26.md, Section 4).

Input: the cycle file and the edge file written by g1ring (rule 26, ring size n).
Cycle types (paper, Lemma 26:lem:kinds): 'zero' ({0}), 'EO' (contained in E u O, chi = 0, not {0}), 'domain'
(a domain cycle), '111' (a cycle that contains 111).  A cycle of none of these types would contradict the lemma
and is reported as 'OTHER'.
Every edge from a cycle without 111 into a cycle with 111 is replayed from its witness (y periodic on the source
cycle, cell j): the orbit of y + e_j is followed with an independent step function until it is periodic, and the
cycle reached must contain 111.
Usage: python3 analyze26.py N CYCLEFILE EDGEFILE [maxlist]
"""
import sys

def step26(x, n, mask):
    l = ((x << 1) | (x >> (n - 1))) & mask
    r = ((x >> 1) | (x << (n - 1))) & mask
    return ((~l & r) | (l & ~x & ~r)) & mask

def has111(x, n, mask):
    l = ((x << 1) | (x >> (n - 1))) & mask
    r = ((x >> 1) | (x << (n - 1))) & mask
    return (x & l & r) != 0

def ones(x, n):
    return [i for i in range(n) if (x >> i) & 1]

def chi(x, n):
    o = ones(x, n)
    if len(o) < 2:
        return 0
    return sum(1 for a, b in zip(o, o[1:] + [o[0] + n]) if (b - a) % 2 == 1)

def is_domain(x, n):
    o = ones(x, n)
    if not any(i % 2 == 0 for i in o) or not any(i % 2 == 1 for i in o):
        return False
    S = set(o)
    for j in o:
        if (j + 1) % n in S:
            # the one preceding j in cyclic order
            k = 1
            while (j - k) % n not in S:
                k += 1
            if k % 2 == 1:
                return False
    return True

def orbit_cycle(x, n, mask, limit=10**7):
    seen = {}
    t = 0
    while x not in seen:
        seen[x] = t
        x = step26(x, n, mask); t += 1
        if t > limit:
            return None
    t0 = seen[x]
    return [s for s, tt in seen.items() if tt >= t0]

def canon(cyc, n, mask):
    best = None
    for s in cyc:
        for k in range(n):
            y = ((s << k) | (s >> (n - k))) & mask if k else s
            if best is None or y < best:
                best = y
    return best

def main():
    n = int(sys.argv[1]); cf, ef = sys.argv[2], sys.argv[3]
    maxlist = int(sys.argv[4]) if len(sys.argv) > 4 else 20
    mask = (1 << n) - 1
    cyc = {}
    for line in open(cf):
        c, rep, L, codes, scc, closed, outdeg = map(int, line.split())
        cyc[c] = dict(rep=rep, len=L, codes=codes, closed=closed)
    # types
    for c, d in cyc.items():
        x = d['rep']
        if x == 0:
            d['type'] = 'zero'
        elif d['codes'] >> 7 & 1:
            d['type'] = '111'
        elif chi(x, n) == 0:
            d['type'] = 'EO'
        elif is_domain(x, n):
            d['type'] = 'domain'
        else:
            d['type'] = 'OTHER'
        d['chi'] = chi(x, n)
    from collections import Counter
    cnt = Counter(d['type'] for d in cyc.values())
    cntK = Counter(d['type'] for d in cyc.values() if d['closed'])
    print(f"n={n} cycles={len(cyc)} types={dict(cnt)} in_closed_class={dict(cntK)}")
    ok = cnt.get('OTHER', 0) == 0
    # every cycle without 111 in the closed class (Prop 26:prop:even), n not a power of two
    pw = (n & (n - 1)) == 0
    if not pw:
        no111_out = [c for c, d in cyc.items() if d['type'] != '111' and not d['closed']]
        print(f"cycles without 111 outside the closed class: {len(no111_out)}")
        ok &= len(no111_out) == 0
    chis = sorted(Counter(d['chi'] for d in cyc.values() if d['type'] == '111').items())
    print(f"chi on the cycles with 111: {chis}")
    chisK = sorted(Counter(d['chi'] for d in cyc.values() if d['type'] == '111' and d['closed']).items())
    print(f"chi on the cycles with 111 in the closed class: {chisK}")
    # edges from cycles without 111 into cycles with 111
    ent = []
    for line in open(ef):
        a, b, y, j = map(int, line.split())
        if cyc[a]['type'] != '111' and cyc[b]['type'] == '111':
            ent.append((a, b, y, j))
    srcs = Counter(cyc[a]['type'] for a, b, y, j in ent)
    tg = sorted(set(b for a, b, y, j in ent))
    print(f"edges from cycles without 111 into cycles with 111: {len(ent)} (by source type {dict(srcs)}); "
          f"target cycles: {len(tg)}")
    # replay the witnesses
    bad = 0
    for k, (a, b, y, j) in enumerate(ent):
        cy = orbit_cycle(y, n, mask)
        if cy is None or y not in set(cy):
            bad += 1; continue
        z = orbit_cycle(y ^ (1 << j), n, mask)
        if z is None or not any(has111(s, n, mask) for s in z):
            bad += 1; continue
        if k < maxlist:
            src = cyc[a]['type']
            yb = ''.join(str((y >> i) & 1) for i in range(n))
            zc = canon(z, n, mask)
            zb = ''.join(str((zc >> i) & 1) for i in range(n))
            print(f"  witness: source {src} y={yb} cell={j} -> 111-cycle canon={zb} period={len(z)} "
                  f"chi={chi(zc, n)} in_closed={cyc[b]['closed']}")
    print(f"witnesses replayed: {len(ent)}, failed: {bad}")
    ok &= bad == 0
    has_in_K = any(d['type'] == '111' and d['closed'] for d in cyc.values())
    print(f"RESULT n={n} power_of_two={pw} cycle_with_111_in_closed_class={has_in_K} "
          f"edge_from_no111_into_111={len(ent) > 0}")
    print("ALL OK" if ok else "FAIL")

if __name__ == '__main__':
    main()
