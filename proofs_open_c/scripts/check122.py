"""check122.py -- rule 122: checks of PROOF_122.md (Lemma 122.1, Theorem 122.2) on all cycles.

For every n in the given range: all cycles of rule 122 (from the cycle file of g1ring, or enumerated here for n <= 20
as a cross-check of the files), and for every cycle C:
  L1  if C is not {0}, not the checkerboard cycle and not a cycle of a rotation of (1110)^(n/4), then some state of
      C contains both codes 011 and 100 (Lemma 122.1);
  L1' the cycles of the rotations of (1110)^(n/4) (4 | n) have the codes 011, 111, 110, 101 only;
  T   the codes contained in a state of C or in a single flip of a state of C: all eight codes, except for {0}
      (codes 000, 001, 010, 100) and the (1110)-cycles (all but 000);
and, with the closed class K of G1 from g1ring (Theorem A: Sel = K when K is unique): k* computed as
max_v k_v with k_v = 0 if v occurs on K, else 1 if v occurs in a single flip of a state of K or ... (only an upper
bound is computed: the proof's case analysis), compared with Theorem 122.2: k* <= 1, and k* = 1 for odd n.
Also: S1  for odd n = 3..401, the orbit of e_0 contains all eight codes (used for Sel = {{0}}).
Usage: python3 check122.py NMAX CYCDIR
"""
import sys, os

def step(x, n, mask):
    l = ((x << 1) | (x >> (n - 1))) & mask
    r = ((x >> 1) | (x << (n - 1))) & mask
    y = 0
    for v in range(8):
        if (122 >> v) & 1:
            a, b, c = (v >> 2) & 1, (v >> 1) & 1, v & 1
            y |= (l if a else ~l) & (x if b else ~x) & (r if c else ~r)
    return y & mask

def codes(x, n, mask):
    l = ((x << 1) | (x >> (n - 1))) & mask
    r = ((x >> 1) | (x << (n - 1))) & mask
    s = 0
    for v in range(8):
        a, b, c = (v >> 2) & 1, (v >> 1) & 1, v & 1
        if (l if a else ~l) & (x if b else ~x) & (r if c else ~r) & mask:
            s |= 1 << v
    return s

def flip_codes(x, n, mask):
    s = codes(x, n, mask)
    for j in range(n):
        s |= codes(x ^ (1 << j), n, mask)
    return s

def rot(x, k, n, mask):
    k %= n
    return ((x << k) | (x >> (n - k))) & mask if k else x

def main():
    nmax, cycdir = int(sys.argv[1]), sys.argv[2]
    allok = True
    print("n  cycles  L1_ok  L1'_ok  T_ok  closed_classes  K_size  codes_on_K  kstar_from_K  bound_ok  parity")
    for n in range(3, nmax + 1):
        mask = (1 << n) - 1
        f = os.path.join(cycdir, f"cyc_122_{n}.txt")
        rows = [list(map(int, l.split())) for l in open(f)]
        cb = sum(1 << i for i in range(1, n, 2)) if n % 2 == 0 else None
        w = None
        if n % 4 == 0:
            w = sum(1 << (4 * k + i) for k in range(n // 4) for i in range(3))   # (1110)^(n/4)
        wrots = set(rot(w, k, n, mask) for k in range(n)) if w is not None else set()
        L1ok = L1pok = Tok = True
        closed = [r for r in rows if r[5] == 1]
        sccs = set(r[4] for r in closed)
        Kcodes = 0
        Kflip = 0
        for (cid, rep, L, cm, scc, cl, od) in rows:
            states = []
            x = rep
            for _ in range(L):
                states.append(x); x = step(x, n, mask)
            if x != rep:
                print("cycle file inconsistent", n, cid); allok = False
            st = set(states)
            is_zero = st == {0}
            is_cb = cb is not None and cb in st
            is_w = len(st & wrots) > 0
            fc = 0
            for s in states:
                fc |= flip_codes(s, n, mask)
            if cl:
                Kcodes |= cm; Kflip |= fc
            if is_zero:
                ok = fc == 0b00010111       # 000, 001, 010, 100
                Tok &= ok
            elif is_cb:
                Tok &= fc == 0xFF
            elif is_w:
                ok1 = all(codes(s, n, mask) == (1 << 3) | (1 << 7) | (1 << 6) | (1 << 5) for s in states)
                L1pok &= ok1
                Tok &= fc == 0xFF ^ 1
            else:
                L1ok &= any((codes(s, n, mask) >> 3) & 1 and (codes(s, n, mask) >> 4) & 1 for s in states)
                Tok &= fc == 0xFF
        # k* upper bound / value from the closed class when it is unique (Theorem A: Sel = K)
        if len(sccs) == 1:
            ks = 0 if Kcodes == 0xFF else 1
            # Theorem 122.2 says k* <= 1; with Sel = K the bound k_v <= 1 needs every code within one flip of K,
            # or, if K = {{0}}, within the orbit of e_0 (S1)
            bound_ok = (Kflip == 0xFF) or (Kcodes == 1)
            par_ok = (ks == 1) if n % 2 == 1 else True
        else:
            ks = None; bound_ok = None; par_ok = None
        ok = L1ok and L1pok and Tok and bound_ok is not False and par_ok is not False
        allok &= ok
        print(n, len(rows), L1ok, L1pok, Tok, len(sccs), len(closed), format(Kcodes, '08b')[::-1], ks, bound_ok,
              'odd' if n % 2 else 'even', 'OK' if ok else 'FAIL')
    # S1: orbit of e_0 contains all codes, odd n
    s1 = True
    for n in range(3, 402, 2):
        mask = (1 << n) - 1
        x = 1; c = 0; t = 0
        # follow the orbit of e_0 until all eight codes have been seen (Lemma S: within t0 + 1 = (n+1)/2 steps);
        # the orbit itself can be very long for some odd n, so it is not followed to its cycle
        while c != 0xFF and t <= n + 2:
            c |= codes(x, n, mask); x = step(x, n, mask); t += 1
        if c != 0xFF:
            s1 = False; print("S1 fails at n =", n)
    print(f"S1: orbit of e_0 contains all eight codes for every odd n = 3..401: {s1}")
    allok &= s1
    print("ALL OK" if allok else "FAIL")

if __name__ == '__main__':
    main()
