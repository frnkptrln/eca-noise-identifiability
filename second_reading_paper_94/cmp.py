import re,csv
rows={int(r['n']):r for r in csv.DictReader(open('/home/claude/wt/r73/data/fw_sweep.csv')) if r['rule']=='94'}
t=open('lem94.out').read();bad=0
for n in range(4,21):
    b=re.search(r'n=%d m=(\d+).*?\n(.*?)\n'%n,t,re.S);r=rows[n];cl=[(int(a),int(c,16)) for a,c in re.findall(r'cycles (\d+) states \d+ codes (\w\w)',b[2])]
    cov=0
    for a,c in cl:cov|=c
    ok=(int(b[1])==int(r['cycles']),sum(a for a,_ in cl)==int(r['n_stable']),cov==int(r['stable_cover']),(cov!=255)==(int(r['kstar'])>0));bad+=ok!=(True,)*4
print('fw_sweep n=4..20: cycles, number selected, codes on them, kstar>0; rows that differ:',bad)
k=0
for l in open('kv94.out'):
    n=int(l.split()[0][2:])
    if n>3:
        r=rows[n];k+=not(f"gmin={r['gamma_min']} " in l and f"={r['k_c']} kstar={r['kstar']} " in l)
print('gamma_min, k_v, kstar from the definitions, n=4..11: rows that differ:',k)
