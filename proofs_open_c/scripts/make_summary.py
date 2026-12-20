"""make_summary.py -- the table of COMPUTED_22_37_45_73.md and of the README from the g1ring outputs out/g1/g1_R_N.txt.
For every rule and n: number of cycles, number of closed classes, size of the closed class, codes missing on it, whether
the zero state / the uniform 2-cycle {0, 1} lies in it, and k* when the closed class is unique (Theorem A of the paper:
Sel = K; k* = 0 iff the cycles of K contain all eight codes; otherwise only k* >= 1 is read off).
Also compares the rows n <= 22 with data/ring_size/mechanisms.csv where the file has them.
Usage: python3 make_summary.py OUTDIR REPOROOT
"""
import sys, os, csv, re

def parse(path):
    d = {'closed': []}
    for line in open(path):
        line = line.strip()
        if line.startswith('closed_class_'):
            m = re.search(r'size=(\d+) codes=(\d*)', line)
            d['closed'].append((int(m.group(1)), m.group(2)))
        elif line.startswith('special_'):
            name, rest = line.split(':', 1)
            kv = dict(p.split('=') for p in rest.split())
            d[name] = kv
        elif '=' in line:
            k, v = line.split('=', 1)
            d[k] = v
    return d

def main():
    outdir, repo = sys.argv[1], sys.argv[2]
    mech = {}
    with open(os.path.join(repo, 'data/ring_size/mechanisms.csv')) as f:
        for row in csv.DictReader(f):
            mech[(int(row['rule']), int(row['n']))] = row
    files = sorted(os.listdir(os.path.join(outdir, 'g1')))
    rows = []
    for fn in files:
        m = re.match(r'g1_(\d+)_(\d+)\.txt', fn)
        if not m:
            continue
        r, n = int(m.group(1)), int(m.group(2))
        d = parse(os.path.join(outdir, 'g1', fn))
        nc = len(d['closed'])
        size = d['closed'][0][0] if nc == 1 else None
        codes = d['closed'][0][1] if nc == 1 else None
        missing = ''.join(str(v) for v in range(8) if codes is not None and str(v) not in codes)
        if nc == 1:
            ks = '0' if missing == '' else '>=1'
        else:
            ks = 'n/a (' + str(nc) + ' closed classes)'
        zero_in = d.get('special_zero', {}).get('closed')
        rows.append((r, n, int(d['cycles']), nc, size, missing, zero_in, ks))
    rows.sort()
    agree = disagree = 0
    with open(os.path.join(outdir, 'summary_g1.md'), 'w') as f:
        f.write('| rule | n | cycles | closed classes | size of K | codes missing on K | zero state (cycle of 0) in K | k* (Theorem A) | mechanisms.csv |\n')
        f.write('|---|---|---|---|---|---|---|---|---|\n')
        for (r, n, cyc, nc, size, missing, zero_in, ks) in rows:
            cmp = '-'
            if (r, n) in mech:
                mr = mech[(r, n)]
                same = int(float(mr['cycles'])) == cyc and (nc != 1 or int(float(mr['n_selected'])) == size)
                kst = int(mr['kstar'])
                same &= (ks == '0') == (kst == 0)
                cmp = 'agrees' if same else 'DIFFERS'
                agree += same; disagree += (not same)
            f.write(f'| {r} | {n} | {cyc} | {nc} | {size if size is not None else "-"} | '
                    f'{",".join(format(int(c), "03b") for c in missing) if missing else "none"} | '
                    f'{"yes" if zero_in == "1" else "no"} | {ks} | {cmp} |\n')
    print(f'rows: {len(rows)}; compared with mechanisms.csv: {agree} agree, {disagree} differ')
    print('ALL OK' if disagree == 0 else 'FAIL')

if __name__ == '__main__':
    main()
