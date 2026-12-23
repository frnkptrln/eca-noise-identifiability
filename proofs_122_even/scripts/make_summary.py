"""make_summary.py -- one table from the outputs out/q122_N.txt of scripts/q122.c (even N).

Columns: n; number of cycles; number of closed classes of G1; size of the closed class K (if there is exactly one);
is {0} in a closed class; is CB in a closed class; number of cycles with an edge of G1 into {0} (in-degree of {0});
number of cycles with a directed path of G1 to {0} (the cycle {0} itself is counted); in-degree of CB; codes missing
on K; k* (0 if one closed class and no code missing, else 1; this uses Theorem thm:A and Theorem 122:thm:kst);
the three descriptions of the set {k* = 1}: n = 2^k +- 2 (or n = 4), "n/2 is a binary palindrome", and agreement.

Usage: python3 scripts/make_summary.py > out/summary_122_even.md
"""
import glob, os, re, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CODES = ['000', '001', '010', '011', '100', '101', '110', '111']


def read(n):
    d = {}
    with open(os.path.join(HERE, 'out', 'q122_%d.txt' % n)) as fh:
        for line in fh:
            line = line.strip()
            if line.startswith('closed_class_'):
                m = re.match(r'closed_class_(\d+): size=(\d+) codes=(\d*)', line)
                d.setdefault('classes', []).append((int(m.group(2)), m.group(3)))
            elif line.startswith('special_') or line.startswith('out_neighbour_of_cb'):
                k, v = line.split(':', 1)
                d[k] = dict(p.split('=') for p in v.split())
            elif '=' in line:
                k, v = line.split('=', 1)
                d[k] = v
    return d


def pow2(x):
    return x >= 1 and x & (x - 1) == 0


def main():
    ns = sorted(int(re.search(r'q122_(\d+)\.txt', p).group(1)) for p in glob.glob(os.path.join(HERE, 'out', 'q122_*.txt'))
                if re.search(r'q122_(\d+)\.txt$', p))
    ns = [n for n in ns if n % 2 == 0 and 'closed_classes' in read(n)]      # unfinished runs leave an empty file
    print('| n | cycles | closed classes | size of K | {0} in K | CB in K | in-degree of {0} | cycles with a path to {0} | in-degree of CB | codes missing on K | k* | n = 2^k +- 2 or n = 4 | n/2 binary palindrome |')
    print('|---|---|---|---|---|---|---|---|---|---|---|---|---|')
    for n in ns:
        d = read(n)
        ncl = int(d['closed_classes'])
        size, codes = d['classes'][0] if ncl == 1 else (None, None)
        missing = [CODES[v] for v in range(8) if str(v) not in codes] if codes is not None else None
        kstar = (0 if not missing else 1) if ncl == 1 else None
        fam = (n == 4) or (n >= 6 and (pow2(n + 2) or pow2(n - 2)))
        b = bin(n // 2)[2:]
        pal = b == b[::-1]
        print('| %d | %s | %d | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s |' % (
            n, d['cycles'], ncl, size, 'yes' if d['special_zero']['closed'] == '1' else 'no',
            'yes' if d['special_cb']['closed'] == '1' else 'no', d['in_degree_of_zero'], d['cycles_with_path_to_zero'],
            d['in_degree_of_cb'], ('none' if not missing else ', '.join(missing)) if missing is not None else '?',
            kstar, 'yes' if fam else 'no', 'yes' if pal else 'no'))
    print()
    print('k* = 1 at n = ' + ', '.join(str(n) for n in ns if int(read(n)['closed_classes']) == 1 and
                                        any(str(v) not in read(n)['classes'][0][1] for v in range(8))))
    print('range: even n = %d..%d' % (ns[0], ns[-1]))


if __name__ == '__main__':
    main()
