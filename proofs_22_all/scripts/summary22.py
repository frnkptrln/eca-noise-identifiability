"""summary22.py -- reads the output files of proofs_22_all/out and the stored data of the repository, compares
them, and writes the tables of PROOF_22_all.md to stdout (out/summary22.md).

Inputs (own): out/g1neck22_N.txt, out/classes22_N.txt (g1neck22), out/seed22_3_320.txt,
out/seed22_quick_321_4093.txt (seed22), out/poor22.txt (poor22), out/sample22_61.txt (sample22).
Inputs (repository, read only): proofs_open_c/out/g1/g1_22_N.txt, proofs_open_c/out/r22/dist22.txt,
data/ring_size/seed_orbits.csv, data/fw_sweep.csv.
Usage: python3 summary22.py NMAX_GRAPH      (the largest n for which out/g1neck22_N.txt exists)
"""
import csv, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', 'out')
REPO = os.path.join(HERE, '..', '..')

UNITS = {'U2': ['01'], 'U4': ['0011'], 'U7': ['0001011', '0001101'], 'U8a': ['00000011', '00001001', '00111111'],
         'U8b': ['00000101', '00011011'], 'U10': ['0000001001', '0000111111'], 'U11': ['00001001111', '00001111001']}


def is_pow2(k):
    return k >= 1 and k & (k - 1) == 0


def family(n):
    """n = 2^k - 2 (k >= 3), 2^k - 1 (k >= 2) or 2^k (k >= 2)"""
    return (is_pow2(n) and n >= 4) or (is_pow2(n + 1) and n >= 3) or (is_pow2(n + 2) and n >= 6)


def keyvals(path):
    d = {}
    for line in open(path):
        if '=' in line:
            k, v = line.strip().split('=', 1)
            d[k] = v
    return d


def necklace(s):
    return min(s[i:] + s[:i] for i in range(len(s)))


def unit_type(word):
    """the type of a state that is a repetition of a unit, else None"""
    n = len(word)
    for name, units in UNITS.items():
        for u in units:
            p = len(u)
            if n % p == 0 and necklace(word) == necklace(u * (n // p)):
                return name
    return None


def main():
    nmax = int(sys.argv[1])
    ok = True
    # ---- seeds
    seed, later = {}, {}
    for name in ('seed22_3_320.txt', 'seed22_quick_321_4093.txt', 'seed22_209.txt', 'seed22_293_317.txt'):       # the later files have larger budgets
        p = os.path.join(OUT, name)
        if os.path.exists(p):
            for line in open(p):
                if line.startswith('#'):
                    continue
                f = line.split()
                if int(f[1]) == -1 and int(f[0]) in seed:
                    continue
                if name not in ('seed22_3_320.txt', 'seed22_quick_321_4093.txt'):
                    later[int(f[0])] = (int(f[1]), int(f[2]), int(f[3]), f[4])
                    continue
                seed[int(f[0])] = (int(f[1]), int(f[2]), int(f[3]), f[4])
    print("## A. The seed (output of seed22)\n")
    full = sorted(n for n in seed if n <= 320)
    rets = [n for n in full if seed[n][0] == 1]
    und = [n for n in full if seed[n][0] == -1]
    print("n = %d..%d, at most 200000000 steps per n." % (full[0], full[-1]))
    print("The orbit of e_0 reaches the zero state at n = " + ", ".join("%d (time %d)" % (n, seed[n][1]) for n in rets) + ".")
    print("Undecided within the budget: n = " + ", ".join(map(str, und)) + ".")
    bad = [n for n in full if n % 4 != 1 and seed[n][0] != -1 and (seed[n][0] == 1) != family(n)]
    print("Theorem 1 against this table (n not 1 mod 4, decided n): %d ring sizes, deviations: %s." % (len([n for n in full if n % 4 != 1 and seed[n][0] != -1]), bad or 'none'))
    ok = ok and not bad
    bad = [n for n in full if n % 4 != 1 and seed[n][0] == 1 and seed[n][1] != (n + 2) // 4 * 2]
    print("Return time at n = 4q-2, 4q-1, 4q equal to 2q: deviations: %s." % (bad or 'none'))
    ok = ok and not bad
    same = diff = 0
    for q in range(2, full[-1] // 4 + 1):
        t = [seed[n] for n in (4 * q - 2, 4 * q - 1, 4 * q)]
        if any(r[0] == -1 for r in t):
            continue
        if len({r[:3] for r in t}) == 1:
            same += 1
        else:
            diff += 1
    print("Triples n = 4q-2, 4q-1, 4q with q = 2..%d, all three decided: the same (returns, time or transient, period) at %d, different at %d." % (full[-1] // 4, same, diff))
    ok = ok and diff == 0
    und1 = [n for n in und if n % 4 == 1]
    print("Undecided n = 1 (mod 4): " + (", ".join(map(str, und1)) or 'none') + "; the other undecided n are decided by Theorem 1 (no return).")
    if later:
        dec = ["%d: %s" % (n, ('returns at time %d' % v[1]) if v[0] == 1 else ('does not return (transient %d, period %d, codes on the cycle %s)' % (v[1], v[2], v[3])))
               for n, v in sorted(later.items()) if v[0] != -1 and n in und1]
        print("With larger budgets (seed22_209.txt: 30000000000 steps; seed22_293_317.txt: 4000000000 steps): " + ("; ".join(dec) or 'nothing decided') + ".")
        for n, v in later.items():
            if v[0] != -1 and (n not in seed or seed[n][0] == -1):
                seed[n] = v
        ok = ok and all(v[3] == '01234567' for v in later.values() if v[0] == 0)
    poorseed = [n for n in full if seed[n][0] == 0 and seed[n][3] != '01234567']
    print("Ring sizes at which the orbit does not return and the cycle of the seed lacks a code: %s." % (poorseed or 'none'))
    ok = ok and not poorseed
    quick = sorted(n for n in seed if n > 320)
    if quick:
        qr = [n for n in quick if seed[n][0] == 1]
        print("n = 1 (mod 4), %d <= n <= %d, at most 200000 steps: the orbit reaches the zero state within this budget at n = " % (quick[0], quick[-1])
              + ", ".join("%d (time %d)" % (n, seed[n][1]) for n in qr) + "; closed without reaching it at "
              + (", ".join(str(n) for n in quick if seed[n][0] == 0) or 'no n') + "; the others are undecided.")
    fam3 = [(n, seed[n][1]) for n in sorted(seed) if is_pow2(n + 3) and n >= 5 and seed[n][0] != -1]
    print("n = 2^k - 3: " + ", ".join("n = %d: %s" % (n, ('returns at time %d = 2^k + %d' % (t, t - (n + 3))) if seed[n][0] == 1 else 'does not return') for n, t in fam3) + ".")
    # stored seed orbits
    st = {}
    with open(os.path.join(REPO, 'data', 'ring_size', 'seed_orbits.csv')) as fh:
        for row in csv.DictReader(fh):
            if row['rule'] == '22':
                st[int(row['n'])] = row
    dev = []
    for n, row in st.items():
        if n in seed and row['capped'] == '0' and seed[n][0] != -1:
            mine = seed[n]
            theirs = (int(row['returns_to_zero']), int(row['transient']), int(row['limit_period']))
            if mine[:3] != theirs:
                dev.append(n)
    print("Against data/ring_size/seed_orbits.csv (rule 22, n = 4..256; returns, transient, period, where both are decided): deviations: %s.\n" % (dev or 'none'))
    ok = ok and not dev

    # ---- one-flip graph
    print("## B. The one-flip graph up to rotation (output of g1neck22)\n")
    print("| n | classes | cycles | periodic states | R(n) | largest distance to {0} | cycles in K | zero alone | all codes on K | seed returns | k* |")
    print("|---|---|---|---|---|---|---|---|---|---|---|")
    rows = {}
    for n in range(3, nmax + 1):
        kv = keyvals(os.path.join(OUT, 'g1neck22_%d.txt' % n))
        rows[n] = kv
        ret = seed[n][0] == 1
        zero_alone = kv['zero_alone'] == '1'
        allc = kv['codes_on_K_all'] == '1'
        if kv['R'] != '1':
            kst = '?'
        elif zero_alone:
            kst = '1' if n >= 7 else 'see text'
        elif allc:
            kst = '0'
        else:
            kst = '>= 1'
        if zero_alone != ret:
            ok = False
        print("| %d | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s |" % (n, kv['classes'], kv['cycles'], kv['periodic_states'], 'holds' if kv['R'] == '1' else 'FAILS',
              kv['max_distance_to_zero'], kv['K_cycles'], 'yes' if zero_alone else 'no', 'yes' if allc else 'no', 'yes' if ret else 'no', kst))
    print()
    print("R(n) holds for every n = 3..%d: %s." % (nmax, all(rows[n]['R'] == '1' for n in rows)))
    print("Zero selected alone (K = {{0}}) exactly where the seed returns, n = 3..%d: %s." % (nmax, ok))
    za = [n for n in rows if rows[n]['zero_alone'] == '1']
    print("K = {{0}} at n = " + ", ".join(map(str, za)) + "; at every other n the cycles of K contain all eight codes: %s." % all(rows[n]['codes_on_K_all'] == '1' for n in rows if n not in za))
    # against the repository
    dev = []
    for n in range(8, 31):
        p = os.path.join(REPO, 'proofs_open_c', 'out', 'g1', 'g1_22_%d.txt' % n)
        kv = keyvals(p)
        line = [l for l in open(p) if l.startswith('closed_class_0:')][0]
        size = [t for t in line.split() if t.startswith('size=')][0][5:]
        codes = [t for t in line.split() if t.startswith('codes=')][0][6:]
        mine = rows[n]
        if (kv['cycles'], kv['periodic_states'], kv['closed_classes'], size, codes) != (mine['cycles'], mine['periodic_states'], '1', mine['K_cycles'], mine['codes_on_K']):
            dev.append(n)
    print("Against proofs_open_c/out/g1/g1_22_N.txt, N = 8..30 (cycles, periodic states, size and codes of the closed class): deviations: %s." % (dev or 'none'))
    ok = ok and not dev
    dev = []
    with open(os.path.join(REPO, 'data', 'fw_sweep.csv')) as fh:
        for row in csv.DictReader(fh):
            if row['rule'] == '22' and int(row['n']) in rows:
                n = int(row['n']); mine = rows[n]
                kst = 1 if mine['zero_alone'] == '1' else (0 if mine['codes_on_K_all'] == '1' else None)
                if (row['cycles'], row['n_stable'], int(row['kstar'])) != (mine['cycles'], mine['K_cycles'], kst):
                    dev.append(n)
                if max(int(k) for k in row['k_c'].split('-')) > 1:
                    dev.append(n)
    print("Against data/fw_sweep.csv, rule 22, n = 4..20 (number of cycles; number of selected cycles = size of K; k* = 1 where K = {{0}} and 0 elsewhere; every k_v at most 1): deviations: %s." % (dev or 'none'))
    ok = ok and not dev
    dev = []
    for line in open(os.path.join(REPO, 'proofs_open_c', 'out', 'r22', 'dist22.txt')):
        f = line.split()
        if len(f) == 7 and f[0].isdigit():
            n = int(f[0]); mine = rows[n]
            if (f[1], f[2], f[3], f[4]) != (mine['cycles'], 'True' if mine['R'] == '1' else 'False', mine['max_distance_to_zero'], mine['K_cycles']):
                dev.append(n)
    print("Against proofs_open_c/out/r22/dist22.txt, n = 3..30 (cycles, R(n), largest distance, size of K): deviations: %s.\n" % (dev or 'none'))
    ok = ok and not dev

    # ---- cycles that lack a code
    print("## C. Cycles that lack a code, n = 3..%d (from out/classes22_N.txt)\n" % nmax)
    print("| n | classes other than {0} that lack a code: type (codes missing; distance to {0}; in K) |")
    print("|---|---|")
    names = ['000', '001', '010', '011', '100', '101', '110', '111']
    allunit = True
    present_ok = True
    for n in range(3, nmax + 1):
        items = []
        found = set()
        for line in open(os.path.join(OUT, 'classes22_%d.txt' % n)):
            c, rep, t, r, P, g, L, codes, dist, inK = line.split()
            codes = int(codes)
            if int(rep, 16) == 0 or codes == 255:
                continue
            word = format(int(rep, 16), '0%db' % n)
            ty = unit_type(word)
            if ty is None:
                allunit = False
            found.add(ty)
            items.append("%s (%s; %s; %s)" % (ty, ",".join(names[v] for v in range(8) if not (codes >> v) & 1), dist, 'in K' if inK == '1' else 'not in K'))
        want = {name for name, units in UNITS.items() if n % len(units[0]) == 0}
        if found != want:
            present_ok = False
        print("| %d | %s |" % (n, "; ".join(items) or 'none'))
    print()
    # the claim in the proof of Theorem 8: no edge leads from a cycle of type U4 or U7 to a cycle of type U2, U4, U7 of another class
    bad_edges = []
    for n in range(9, nmax + 1):
        if n == 14:
            continue
        ty = {}
        for line in open(os.path.join(OUT, 'classes22_%d.txt' % n)):
            f = line.split()
            ty[f[0]] = unit_type(format(int(f[1], 16), '0%db' % n)) if int(f[1], 16) else None
        for line in open(os.path.join(OUT, 'edges22_%d.txt' % n)):
            a, b = line.split()[:2]
            if ty[a] in ('U4', 'U7') and ty[b] in ('U2', 'U4', 'U7'):
                bad_edges.append((n, a, b))
    print("Edges of classes from a cycle of type U4 or U7 to a cycle of type U2, U4 or U7, n = 9..%d without 14: %s." % (nmax, bad_edges or 'none'))
    ok = ok and not bad_edges
    print("Every class that lacks a code is a repetition of one of the words of Theorem 5: %s." % allunit)
    print("At every n the types found are exactly those whose word length divides n: %s.\n" % present_ok)
    ok = ok and allunit and present_ok

    # ---- witnesses
    wit = {}
    files = [f for f in ('poor22.txt', 'poor22_165_256.txt') if os.path.exists(os.path.join(OUT, f))]
    for name in files:
        for line in open(os.path.join(OUT, name)):
            if line.startswith('#'):
                continue
            f = line.split()
            wit.setdefault(int(f[0]), {})[f[1]] = (f[2], int(f[3]), f[4], int(f[5]), int(f[6]))
    more = {}
    pm = os.path.join(OUT, 'poor22_more.txt')
    if os.path.exists(pm):
        for line in open(pm):
            f = line.split()
            if len(f) == 7 and f[0].isdigit():
                more[(int(f[0]), f[1])] = (f[2], int(f[3]), f[4], int(f[5]), int(f[6]))
    if wit:
        print("## D. One flip of a cycle that lacks a code (output of poor22), and k* = 0 by Theorem 8\n")
        ns = sorted(wit)
        lo, hi = ns[0], ns[-1]
        NEED = {'U8a': 8, 'U8b': 8, 'U10': 10, 'U11': 11}
        for part, a, b in (('first file (at most 200000000 steps per flip)', lo, 164), ('second file (at most 50000000 steps per flip)', 165, hi)):
            sel = [n for n in ns if a <= n <= b]
            if not sel:
                continue
            pairs = [(n, ty, w) for n in sel for ty, w in wit[n].items()]
            none = ["%d:%s" % (n, ty) for n, ty, w in pairs if w[2] == 'NONE']
            zs = sum(1 for _, _, w in pairs if w[2] == 'Z'); rs = sum(1 for _, _, w in pairs if w[2] == 'R')
            longest = max((w[3], n, ty) for n, ty, w in pairs)
            print("n = %d..%d, %s: pairs (n, type) with the word length dividing n: %d; a flip found whose orbit ends in the zero state: %d; on a cycle with more than 11 rotations: %d; none found: %s. Longest orbit used: %d steps (n = %d, %s)."
                  % (sel[0], sel[-1], part, len(pairs), zs, rs, ", ".join(none) or 'no pair', longest[0], longest[1], longest[2]))
        if more:
            got = ["%d:%s (%s, %d steps)" % (n, ty, w[2], w[3]) for (n, ty), w in sorted(more.items()) if w[2] != 'NONE']
            miss = ["%d:%s" % (n, ty) for (n, ty), w in sorted(more.items()) if w[2] == 'NONE']
            print("Third file (the pairs with a type U8a, U8b, U10 or U11 left open by the second file, at most 2000000000 steps per flip): found: %s; none found: %s." % (", ".join(got) or 'no pair', ", ".join(miss) or 'no pair'))
            for (n, ty), w in more.items():
                if w[2] != 'NONE':
                    wit[n][ty] = w
        print()

        def returns(n):
            """True / False / None (undecided)"""
            if n % 4 != 1:
                return family(n)
            if n in seed and seed[n][0] != -1:
                return seed[n][0] == 1
            return None
        rng = list(range(nmax + 1, hi + 1))
        ret = [n for n in rng if returns(n) is True]
        und = [n for n in rng if returns(n) is None]
        non = [n for n in rng if returns(n) is False]
        # Theorem 8(b): neither 8 nor 10 divides n (for multiples of 11 this needs n >= 44, Lemma II)
        byb = [n for n in non if n % 8 and n % 10 and (n % 11 or n >= 44)]
        byc, missing = [], []
        for n in non:
            if n in byb:
                continue
            need = [ty for ty, p in NEED.items() if n % p == 0 and not (ty == 'U11' and n >= 44)]
            bad = [ty for ty in need if wit.get(n, {}).get(ty, ('', 0, 'NONE'))[2] == 'NONE']
            if bad:
                missing.append("%d (%s)" % (n, ",".join(bad)))
            else:
                byc.append(n)
        print("Ring sizes %d..%d: %d. The seed returns at %d of them: %s. Seed undecided (n = 1 mod 4): %s." % (nmax + 1, hi, len(rng), len(ret), ", ".join(map(str, ret)), ", ".join(map(str, und)) or 'none'))
        print("The seed does not return at %d of them. k* = 0 by Theorem 8(b) (neither 8 nor 10 divides n) at %d; by Theorem 8(c) with the flips of the files for the types U8a, U8b, U10 at %d; not settled, because no flip was found for a type: %s."
              % (len(non), len(byb), len(byc), ", ".join(missing) or 'none'))
        first_missing = min([int(m.split()[0]) for m in missing] + und + [hi + 1])
        print("So k* = 0 at every n with %d <= n <= %d at which the seed does not return.\n" % (nmax + 1, first_missing - 1))
        # the same criterion against the exhaustive computation, n = 12..nmax
        dev = []
        for n in range(12, nmax + 1):
            if returns(n) is False:
                need = [ty for ty, p in NEED.items() if n % p == 0 and not (ty == 'U11' and n >= 44)]
                if all(wit.get(n, {}).get(ty, ('', 0, 'NONE'))[2] != 'NONE' for ty in need) and rows[n]['codes_on_K_all'] != '1':
                    dev.append(n)
        print("Theorem 8 against the exhaustive computation, n = 12..%d (where it gives k* = 0, the closed class contains all codes): deviations: %s.\n" % (nmax, dev or 'none'))
        ok = ok and not dev
    print("all comparisons passed:", ok)


if __name__ == '__main__':
    main()
