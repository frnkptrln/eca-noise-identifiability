import csv,collections
f=[30>>v&1 for v in range(8)]
def sym(r):
    g=[r>>v&1 for v in range(8)]
    m=lambda h:[h[(v&1)<<2|v&2|v>>2] for v in range(8)]
    c=lambda h:[1-h[7-v] for v in range(8)]
    return {sum(b<<v for v,b in enumerate(h)) for h in (g,m(g),c(g),m(c(g)))}
K=collections.defaultdict(dict)
for r in csv.DictReader(open('/home/claude/eca-noise-identifiability/data/fw_sweep.csv')):K[int(r['rule'])][int(r['n'])]=int(r['kstar'])
sw=sorted({min(sym(r)) for r in K if len({K[r][n]==0 for n in range(8,21) if n in K[r]})>1})
print('class of 30',sorted(sym(30)),'k* of 30',K[30]);print(len(sw),'classes switch in n=8..20:',sw)
