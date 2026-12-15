"""count94_doubled.py -- rule 94: cycles without 101 (empty frozen set) in the closed class K, read from g1ring cycle
files, against Corollary R of PROOF_94.md (n/2 for n = 2 mod 6 not a power of two; the cycle {0} for n = 2^m, m odd;
none otherwise).
Usage: python3 count94_doubled.py CYCDIR N [N ...]   (files CYCDIR/cyc_94_N.txt)
"""
import sys, os

def main():
    d = sys.argv[1]
    print("rule 94: cycles without 101 (empty frozen set) in the closed class K, from the whole one-flip graph (g1ring)")
    print("n  n_mod_6  cycles_without_101  in_K  zero_in_K  predicted_in_K(Thm D + Thm R)  agree")
    allok = True
    for n in map(int, sys.argv[2:]):
        rows = [list(map(int, l.split())) for l in open(os.path.join(d, f"cyc_94_{n}.txt"))]
        no101 = [r for r in rows if not (r[3] >> 5) & 1]
        inK = [r for r in no101 if r[5] == 1]
        zero = [r for r in rows if r[1] == 0][0]
        pw = (n & (n - 1)) == 0
        pred = (1 if pw else n // 2) if n % 6 == 2 else 0
        ok = len(inK) == pred and (zero[5] == 1) == (pw and n % 6 == 2)
        allok &= ok
        print(n, n % 6, len(no101), len(inK), zero[5], pred, ok)
    print("ALL OK" if allok else "FAIL")

if __name__ == '__main__':
    main()
