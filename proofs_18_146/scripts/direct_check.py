"""direct_check.py -- gamma, the selected cycles and all k_v of rules 18, 146, 183 and 182 on small rings, computed from
the definitions (paper, Section sec:setting) by proofs_open_c/scripts/direct.py, which uses neither Theorem A nor the
one-flip graph, and compared with Theorem 2 and Corollary 3 of PROOF_18_146.md.

Usage: python3 direct_check.py NMIN NMAX
One line per rule and ring size:
  rule n cycles gamma_min selected(=number of selected cycles) zero_alone k=k_000-...-k_111 kstar ones_gamma_excess
zero_alone = 1 iff the zero state is the only selected state (rules 18, 146) or the state 1 is (rules 183, 182);
ones_gamma_excess (rule 146 only) = gamma({1}) - gamma_min.
The last line says whether every line agrees with the theorem:
  k* = 2 and k = 0-1-1-1-1-1-1-2 if zero_alone, k* = 1 and k_111 = 1 otherwise        (rules 18, 146, n >= 4)
  the same with every code complemented, that is with the k-vector read backwards     (rules 183, 182, n >= 4)
  zero_alone implies n = 2^k or n = 2^k - 1.
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'proofs_open_c', 'scripts'))
import direct

def special(n):
    return (n & (n - 1)) == 0 or ((n + 1) & n) == 0

def main():
    nmin, nmax = int(sys.argv[1]), int(sys.argv[2])
    ok = True
    for rule in (18, 146, 183, 182):
        comp = rule in (183, 182)
        for n in range(nmin, nmax + 1):
            r = direct.analyse(rule, n)
            full = (1 << n) - 1
            home = full if comp else 0
            sel_states = [s for c in r['sel'] for s in r['cycles'][c]]
            alone = int(sel_states == [home])
            kv = r['kv']
            excess = ''
            if rule == 146:
                c1 = [c for c, cy in enumerate(r['cycles']) if cy == [full]]
                excess = str(r['gamma'][c1[0]] - r['gmin']) if c1 else 'not_periodic'
            print(rule, n, r['m'], r['gmin'], len(r['sel']), alone, '-'.join(map(str, kv)), r['kstar'], excess)
            if n >= 4:
                k = kv[::-1] if comp else kv
                if alone:
                    ok &= (k == [0, 1, 1, 1, 1, 1, 1, 2]) and special(n)
                else:
                    ok &= (r['kstar'] == 1 and k[7] == 1)
                if rule == 146:
                    ok &= int(excess) >= (2 if alone else 1)
    print('agrees_with_theorem', int(ok))

if __name__ == '__main__':
    main()
