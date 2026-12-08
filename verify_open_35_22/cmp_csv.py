"""Compare own outputs with data/ring_size/mechanisms.csv (rules 35 and 22)."""
import csv, re
rows = {(int(r['rule']), int(r['n'])): r for r in csv.DictReader(open('../data/ring_size/mechanisms.csv'))}
ok = True
for fn in ('out_v35_direct_rule35.txt', 'out_v35_direct_rule35_n17_18.txt'):
    for line in open(fn):
        m = re.match(r"rule 35 n (\d+): m=(\d+) .*\|Sel\|=(\d+) gmin=(\d+) k\*=(\d+) kv=(\{[^}]*\})", line)
        if not m: continue
        n, mm, sel, g, ks, kv = int(m[1]), int(m[2]), int(m[3]), int(m[4]), int(m[5]), eval(m[6])
        if (35, n) not in rows: continue
        r = rows[(35, n)]
        kc = '-'.join(str(kv[format(v, '03b')]) for v in range(8))
        cover = ''.join(str(v) for v in range(8) if kv[format(v, '03b')] == 0)
        same = (int(r['cycles']) == mm and int(r['n_selected']) == sel and int(r['gamma_min']) == g and int(r['kstar']) == ks and r['k_c'] == kc and r['selected_cover'] == cover)
        ok &= same
        print(f"rule 35 n={n}: own m={mm} sel={sel} gmin={g} k*={ks} k_c={kc} | csv {r['cycles']} {r['n_selected']} {r['gamma_min']} {r['kstar']} {r['k_c']} {'OK' if same else 'DIFF'}")
for line in open('out_v22_graph.txt'):
    m = re.match(r"n=(\d+) m=(\d+) .*closed_sizes=\[(\d+)\] .*codes_on_K=(\d*) kstar>=1:(\w+)", line)
    if not m: continue
    n, mm, sel, cov, kpos = int(m[1]), int(m[2]), int(m[3]), m[4], m[5] == 'True'
    if (22, n) not in rows: continue
    r = rows[(22, n)]
    cover = ''.join(str(int(cov[i:i+3], 2)) for i in range(0, len(cov), 3))
    same = int(r['cycles']) == mm and int(r['n_selected']) == sel and (int(r['kstar']) >= 1) == kpos and r['selected_cover'] == cover and int(r['gamma_min']) == mm - 1
    ok &= same
    print(f"rule 22 n={n}: own m={mm} |K|={sel} cover={cover} k*>=1:{kpos} | csv {r['cycles']} {r['n_selected']} {r['selected_cover']} {r['kstar']} gmin={r['gamma_min']} {'OK' if same else 'DIFF'}")
print('ALL OK' if ok else 'SOME DIFF')
